"""
Puts a service's new contract in the registry. The service's CI runs it through action.yml, from a
fresh clone of the registry's main:

    python -m gen publish <service> <document> [--branch <name>] [--check-only]

With --branch (a pull request) the contract goes to the registry's branch <service>/<name>, with the
types generated from it, and the summary says which commit a reader pins. A change that an older
build can't take is refused. Without --branch (the service's main) the contract goes to the registry's
main, checked again: by merging the branch that holds it, so a pinned commit stays there for good.

A document nobody pins (documents.py) has no branch: a pull request's is only checked, and main publishes it.

--check-only is for a run with no key to push with. It passes when the registry already holds the
contract, on any branch, and otherwise says how to publish it by hand.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path
from typing import Any, Optional

from gen.changes import breaks
from gen.contract import read
from gen.documents import about
from gen.generate import WRITERS, generate, paths

ARCHIVE = "https://github.com/court-vision/typestry/archive/{sha}.tar.gz"   # needs neither git nor GitHub's API
TRIES = 5   # pushes to main: another service may have published in between


def git(*args: str, ok: bool = False) -> Optional[str]:
    """Run git in the clone. With `ok`, a failure is None rather than the end."""
    done = subprocess.run(("git", *args), capture_output=True, text=True)
    if done.returncode and not ok:
        raise SystemExit(f"git {' '.join(args)}: {done.stderr.strip()}")
    return None if done.returncode else done.stdout.strip()


def say(text: str) -> None:
    print(text)
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(path, "a") as f:
            f.write(text + "\n")


class Publish:
    def __init__(self, service: str, document: dict[str, Any], root: Path):
        self.service, self.document, self.root = service, document, root
        self.schema = f"schemas/{service}.json"
        self.about = about(service)
        self.contract = read(service, document)     # refuses what can't be written, before anything moves

    def on(self, ref: str) -> Optional[dict[str, Any]]:
        """The contract a ref holds."""
        text = git("show", f"{ref}:{self.schema}", ok=True)
        return json.loads(text) if text else None

    def holders(self) -> list[str]:
        """The registry's branches, apart from main, that hold this very contract."""
        refs = (git("for-each-ref", "--format=%(refname:lstrip=3)", "refs/remotes/origin") or "").split()
        return [r for r in refs if r not in ("HEAD", "main") and self.on(f"origin/{r}") == self.document]

    def whole(self, ref: str) -> bool:
        """Whether a ref has the types in each of its languages: a commit from before one was added lacks that file."""
        return all(git("cat-file", "-e", f"{ref}:{path}", ok=True) is not None for path in paths(self.contract))

    def refused(self) -> bool:
        """Whether an older build couldn't take the change from what the registry's main holds now."""
        main = self.on("origin/main")
        found = breaks(read(self.service, main), self.contract, self.about) if main is not None else []
        if found:
            say(f"This changes the {self.service} contract in a way an older build can't take:\n\n"
                + "\n".join(f"- {line}" for line in found))
        return bool(found)

    def write(self, message: str) -> None:
        """Commit the contract and every type generated from it, over whatever is checked out."""
        (self.root / self.schema).parent.mkdir(exist_ok=True)
        (self.root / self.schema).write_text(json.dumps(self.document, indent=2, ensure_ascii=False) + "\n")
        generate(self.root)
        folders = [writer.path(self.contract).split("/")[0] for writer in WRITERS.values()]
        git("add", "-A", "schemas", *(f for f in folders if (self.root / f).exists() or git("ls-files", f)))
        merging = git("rev-parse", "-q", "--verify", "MERGE_HEAD", ok=True)
        if merging or git("diff", "--cached", "--quiet", ok=True) is None:
            git("commit", "-q", "-m", message)

    def merge(self, ref: str, *how: str) -> None:
        """Merge a ref, where the two differ as it has it. A file it changed and the other side removed (the types in a
        language the document isn't written in any more) stops git; `write` settles those, as it does every other."""
        if git("merge", "-q", *how, "-X", "theirs", ref, ok=True) is None \
                and git("rev-parse", "-q", "--verify", "MERGE_HEAD", ok=True) is None:
            raise SystemExit(f"git can't merge {ref}")

    def pull_request(self, branch: str, *, push: bool) -> int:
        if self.on("origin/main") == self.document:
            say(f"The {self.service} contract is as it is on the registry's main.")
            return 0
        if self.refused():
            return 1
        if not self.about.pinned:
            say(f"The {self.service} contract changed, in a way an older build can take. Nobody pins it, so it is published "
                "when this merges.")
            return 0
        target = f"{self.service}/{branch}"
        holders = [b for b in self.holders() if self.whole(f"origin/{b}")]
        if holders:
            return self.pinned(holders[0], git("rev-parse", f"origin/{holders[0]}"))
        if not push:
            say(f"The {self.service} contract changed, and the registry doesn't have it. There is no key here to push it "
                f"with, so publish it by hand: in a clone of the registry, `python -m gen publish {self.service} "
                f"<document> --branch {branch}`.")
            return 1
        there = git("rev-parse", "-q", "--verify", f"origin/{target}", ok=True)
        git("checkout", "-q", "-B", target, f"origin/{target}" if there else "origin/main")
        if there:   # keep what is pinned, and take what main has gained since
            self.merge("origin/main", "--no-edit")
        self.write(f"{self.service}: the contract on {branch}")
        git("push", "-q", "origin", f"HEAD:refs/heads/{target}")
        return self.pinned(target, git("rev-parse", "HEAD"))

    def pinned(self, branch: str, sha: str) -> int:
        """Say which commit to pin: the very one read or pushed here, since a branch may move on."""
        how = {"go": f"Go: `go get {(git('show', f'{sha}:go/go.mod') or '').split()[1]}@{sha} && go mod tidy`",
               "typescript": f"TypeScript: `bun add -d {ARCHIVE.format(sha=sha)}`",
               "python": f"Python: `typestry @ {ARCHIVE.format(sha=sha)}` in its requirements"}
        say(f"The {self.service} contract changed. The registry has it on `{branch}`; a reader pins\n\n    {sha}\n\n"
            + "\n".join(f"- {how[language]}" for language in self.about.languages))
        return 0

    def main(self, *, push: bool) -> int:
        began = git("rev-parse", "origin/main")
        for _ in range(TRIES):
            if self.on("origin/main") == self.document:
                say(f"The registry's main has the {self.service} contract.")
                return 0
            if self.refused():      # main may have moved since the pull request's check
                return 1
            if not push:
                say(f"The registry's main is behind the {self.service} contract, and there is no key here to push it with. "
                    + (f"Merge the branch that holds it ({', '.join(self.holders()) or 'none does yet'})." if self.about.pinned
                       else f"Publish it by hand: in a clone of the registry, `python -m gen publish {self.service} <document>`."))
                return 1
            git("checkout", "-q", "-B", "main", "origin/main")
            held = [b for b in self.holders() if b.startswith(f"{self.service}/")]
            if held:
                self.merge(f"origin/{held[0]}", "--no-ff", "--no-commit")
            self.write(f"{self.service}: the contract on main")
            if git("push", "-q", "origin", "HEAD:refs/heads/main", ok=True) is not None:
                for branch in held[:1]:   # its commits are on main now, unless it gained one since: then it stays
                    git("push", "-q", f"--force-with-lease={branch}:{git('rev-parse', f'origin/{branch}')}", "origin",
                        f":refs/heads/{branch}", ok=True)
                say(f"The registry's main has the new {self.service} contract.")
                return 0
            git("fetch", "-q", "--prune", "origin")
            if git("diff", "--quiet", began, "origin/main", "--", "gen", ok=True) is None:
                say("The registry's generator changed while this ran, and this run would write the old one's types. Run it again.")
                return 1
        say(f"The registry's main kept moving: {TRIES} pushes were refused. Run this again.")
        return 1


def main(argv: list[str]) -> int:
    args = argparse.ArgumentParser(prog="python -m gen publish", description=__doc__,
                                   formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("service")
    args.add_argument("document", type=Path)
    args.add_argument("--branch")
    args.add_argument("--check-only", action="store_true")
    got = args.parse_args(argv)
    root = Path(git("rev-parse", "--show-toplevel") or ".")
    run = Publish(got.service, json.loads(got.document.read_text()), root)
    return run.pull_request(got.branch, push=not got.check_only) if got.branch else run.main(push=not got.check_only)
