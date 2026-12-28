"""
Puts a service's new contract in the registry. The service's CI runs it through action.yml, from a
fresh clone of the registry's main:

    python -m gen publish <service> <document> [--branch <name>] [--check-only]

With --branch (a pull request) the contract goes to the registry's branch <service>/<name>, with the types
generated from it, and the summary says which commit a reader pins. A change that an older build can't take is
refused, and so is one that takes away what a reader still uses (readers.py). The registry's main takes changes by pull request only, as every repo's does, so that branch is merged
there by one, before the service's own. Without --branch (the service's main) this makes sure that it was.

A document nobody pins (documents.py) needs no commit to point at: a pull request's is only checked, and the
service's main puts it on the registry's branch <service>/main, which holds the newest.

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

from gen import catalog, package
from gen.changes import breaks
from gen.contract import read
from gen.documents import REGISTRY, about
from gen.generate import WRITERS, generate, paths
from gen.readers import still_used

REPO = f"https://github.com/{REGISTRY.repo}"
ARCHIVE = REPO + "/archive/{sha}.tar.gz"      # needs neither git nor GitHub's API
MERGE = REPO + "/compare/main...{branch}?expand=1"


def git(*args: str, ok: bool = False) -> Optional[str]:
    """Run git in the clone. With `ok`, a failure is None rather than the end."""
    done = subprocess.run(("git", *args), capture_output=True, text=True)
    if done.returncode and not ok:
        raise SystemExit(f"git {' '.join(args)}: {done.stderr.strip()}")
    return None if done.returncode else done.stdout.strip()


def say(text: str, as_a: str = "") -> None:
    """In the log and the run's summary. `as_a`: "warning", to be seen on the pull request too."""
    print(f"::{as_a}::{text.strip()}" if as_a and "GITHUB_ACTIONS" in os.environ else text)
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(path, "a") as f:
            f.write(text + "\n")


class Publish:
    def __init__(self, service: str, document: dict[str, Any], root: Path):
        self.service, self.document, self.root = service, document, root
        self.schema = f"schemas/{service}.json"
        self.about = about(service)
        self.home = f"origin/{self.about.branch(service)}"      # where its newest is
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
        """Whether an older build couldn't take the change from what the registry holds now."""
        now = self.on(self.home)
        found = breaks(read(self.service, now), self.contract, self.about) if now is not None else []
        if found:
            say(f"This changes the {self.service} contract in a way an older build can't take:\n\n"
                + "\n".join(f"- {line}" for line in found))
        return bool(found)

    def in_use(self) -> bool:
        """Whether a reader still uses something that this takes away."""
        now = self.on(self.home)
        found = still_used(read(self.service, now), self.contract, self.about, git) if now is not None else None
        if not found:
            return False
        if found.lines:
            say(f"This takes away what is still used of the {self.service} contract:\n\n" + "\n".join(f"- {line}." for line in found.lines)
                + "\n\nLet go of it there first. A reader says what it uses when its checks run on its main: run this again after that.\n")
        else:
            say(f"No reader uses what this takes away from the {self.service} contract, by their own reports: {found.taken}.")
        for note in found.notes:
            say(f"\n{note}.", as_a="warning")
        return bool(found.lines)

    def write(self, message: str) -> None:
        """Commit the contract and every type generated from it, over whatever is checked out."""
        (self.root / self.schema).parent.mkdir(exist_ok=True)
        (self.root / self.schema).write_text(json.dumps(self.document, indent=2, ensure_ascii=False) + "\n")
        generate(self.root)
        written = (catalog.INDEX, *package.files(), *(writer.path(self.contract) for writer in WRITERS.values()))
        tops = dict.fromkeys(path.split("/")[0] for path in written)
        git("add", "-A", "schemas", *(top for top in tops if (self.root / top).exists() or git("ls-files", top)))
        merging = git("rev-parse", "-q", "--verify", "MERGE_HEAD", ok=True)
        if merging or git("diff", "--cached", "--quiet", ok=True) is None:
            git("commit", "-q", "-m", message)

    def merge(self, ref: str, *how: str) -> None:
        """Merge a ref, where the two differ as it has it. A file it changed and the other side removed (the types in a
        language the document isn't written in any more) stops git; `write` settles those, as it does every other."""
        if git("merge", "-q", *how, "-X", "theirs", ref, ok=True) is None \
                and git("rev-parse", "-q", "--verify", "MERGE_HEAD", ok=True) is None:
            raise SystemExit(f"git can't merge {ref}")

    def put(self, branch: str) -> str:
        """Commit the contract to the registry's branch <service>/<branch>, and push it."""
        target = f"{self.service}/{branch}"
        there = git("rev-parse", "-q", "--verify", f"origin/{target}", ok=True)
        git("checkout", "-q", "-B", target, f"origin/{target}" if there else "origin/main")
        if there:   # keep what is pinned, and take what main has gained since
            self.merge("origin/main", "--no-edit")
        self.write(f"{self.service}: the contract on {branch}")
        git("push", "-q", "origin", f"HEAD:refs/heads/{target}")
        return target

    def by_hand(self, *branch: str) -> str:
        return ("There is no key here to push it with, so publish it by hand: in a clone of the registry, `"
                + " ".join(("python -m gen publish", self.service, "<document>", *branch)) + "`.")

    def pull_request(self, branch: str, *, push: bool) -> int:
        if self.on(self.home) == self.document:
            say(f"The {self.service} contract is as the registry has it.")
            return 0
        if any((self.refused(), self.in_use())):
            return 1
        if not self.about.pinned:
            say(f"The {self.service} contract changed, in a way an older build can take. Nobody pins it, so it is published "
                "when this merges.")
            return 0
        holders = [b for b in self.holders() if self.whole(f"origin/{b}")]
        if holders:
            return self.pinned(holders[0], git("rev-parse", f"origin/{holders[0]}"))
        if not push:
            say(f"The {self.service} contract changed, and the registry doesn't have it. {self.by_hand('--branch', branch)}")
            return 1
        target = self.put(branch)
        return self.pinned(target, git("rev-parse", "HEAD"))

    def pinned(self, branch: str, sha: str) -> int:
        """Say which commit to pin: the very one read or pushed here, since a branch may move on."""
        how = {"go": f"Go: `go get github.com/{REGISTRY.repo}/go@{sha} && go mod tidy`",
               "typescript": f"TypeScript: `bun add -d {ARCHIVE.format(sha=sha)}`",
               "python": f"Python: `{REGISTRY.package} @ {ARCHIVE.format(sha=sha)}` in its requirements",
               "rust": "Rust: nothing to pin. A reader writes its own file again, with `python -m gen types`"}
        say(f"The {self.service} contract changed. The registry has it on `{branch}`; a reader pins\n\n    {sha}\n\n"
            + "\n".join(f"- {how[language]}" for language in self.about.languages)
            + f"\n\nMerge it into the registry's main with a merge commit, before this one: {MERGE.format(branch=branch)}")
        return 0

    def main(self, *, push: bool) -> int:
        """What the service's main has is in the registry. A run that fails is run again once it is."""
        if self.on(self.home) == self.document:
            say(f"The registry has the {self.service} contract.")
            return 0
        if self.refused():      # it may have moved since the pull request's check
            return 1
        held = self.holders() if self.about.pinned else []
        if not held and not push:
            say(f"The registry is behind the {self.service} contract. {self.by_hand()}")
            return 1
        branch = held[0] if held else self.put("main")
        if not self.about.pinned:
            say(f"The registry has the new {self.service} contract, on `{branch}`.")
            return 0
        say(f"The registry's main is behind the {self.service} contract. Merge the branch that holds it with a merge "
            f"commit, so that what a reader pins stays there: {MERGE.format(branch=branch)}")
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
