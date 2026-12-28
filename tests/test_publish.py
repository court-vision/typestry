"""
Publishing, against a registry in a folder whose main takes nothing but a merge: a pull request's contract goes to a
branch, the service's main waits until that is merged, and a run without a key only checks.
"""

import json
import subprocess

import pytest

from conftest import EVERY

from gen import publish
from gen.documents import Document
from gen.generate import generate


def run(cwd, *args):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def registry(tmp_path, monkeypatch):
    for key, value in {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_AUTHOR_NAME": "t",
                       "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}.items():
        monkeypatch.setenv(key, value)
    # GIT_DIR and the like (a git hook sets them) would point every command here at the caller's own repository.
    for key in ("GITHUB_STEP_SUMMARY", *run(tmp_path, "git", "rev-parse", "--local-env-vars").split()):
        monkeypatch.delenv(key, raising=False)
    remote, seed = tmp_path / "registry.git", tmp_path / "seed"
    run(tmp_path, "git", "init", "-q", "--bare", "-b", "main", remote)
    run(tmp_path, "git", "init", "-q", "-b", "main", seed)
    generate(seed)
    run(seed, "git", "add", "-A")
    run(seed, "git", "commit", "-q", "-m", "start")
    run(seed, "git", "push", "-q", remote, "main")
    # As the organization's rule has it. A pull request's merge says so (`merge`), and no push does.
    hook = remote / "hooks" / "pre-receive"
    hook.write_text('#!/bin/sh\nwhile read -r _ _ ref; do [ "$ref" != refs/heads/main ] || [ -n "$MERGING" ] || exit 1; done\n')
    hook.chmod(0o755)
    return remote


@pytest.fixture
def ci(registry, tmp_path, monkeypatch, capsys):
    """One run of a service's CI: a fresh clone, then the command. Returns its exit code and output."""
    count = iter(range(100))

    def one(document, *args, service="desk"):
        clone, file = tmp_path / f"clone{next(count)}", tmp_path / "document.json"
        run(tmp_path, "git", "clone", "-q", registry, clone)
        file.write_text(json.dumps(document))
        monkeypatch.chdir(clone)
        code = publish.main([service, str(file), *args])
        return code, capsys.readouterr().out

    return one


def held(registry, ref, service="desk"):
    return json.loads(run(registry, "git", "show", f"{ref}:schemas/{service}.json"))


def branches(registry):
    return sorted(run(registry, "git", "for-each-ref", "--format=%(refname:short)", "refs/heads").split())


@pytest.fixture
def publishes(ci, merge):
    """A contract all the way to the registry's main."""
    def one(document, service="desk"):
        assert ci(document, "--branch", "now", service=service)[0] == 0
        merge(f"{service}/now")
    return one


@pytest.fixture
def merge(registry, tmp_path, monkeypatch):
    """Merge a branch into the registry's main, as its pull request does."""
    count = iter(range(100))

    def one(branch):
        clone = tmp_path / f"merge{next(count)}"
        run(tmp_path, "git", "clone", "-q", registry, clone)
        run(clone, "git", "merge", "-q", "--no-ff", "-m", "merge", f"origin/{branch}")
        with monkeypatch.context() as during:
            during.setenv("MERGING", "1")
            run(clone, "git", "push", "-q", "origin", "main")

    return one


def test_a_pull_request_and_its_merge(registry, ci, merge, document):
    code, out = ci(document, "--branch", "claude/lanes")
    sha = run(registry, "git", "rev-parse", "desk/claude/lanes")
    assert code == 0 and f"go get github.com/acme/contracts/go@{sha}" in out
    assert f"contracts @ https://github.com/acme/contracts/archive/{sha}.tar.gz" in out
    assert held(registry, sha) == document and "type TeamID int" in run(registry, "git", "show", f"{sha}:go/desk/desk.go")
    assert "type TeamId = int" in run(registry, "git", "show", f"{sha}:python/contracts/desk.py")
    assert ci(document, "--branch", "claude/lanes")[0] == 0                       # run again, nothing moves
    assert run(registry, "git", "rev-parse", "desk/claude/lanes") == sha

    code, out = ci(document)                                                       # its service merged first
    assert code == 1 and "compare/main...desk/claude/lanes" in out and branches(registry) == ["desk/claude/lanes", "main"]
    merge("desk/claude/lanes")
    assert ci(document)[0] == 0 and held(registry, "main") == document
    run(registry, "git", "merge-base", "--is-ancestor", sha, "main")              # what a reader pinned is on main
    assert "is as the registry has it" in ci(document, "--branch", "claude/next")[1]


def test_a_second_push_keeps_the_first_commit(registry, ci, publishes, document):
    ci(document, "--branch", "b")
    first = run(registry, "git", "rev-parse", "desk/b")
    publishes(document, service="scout")                                           # main moved on meanwhile
    document["info"]["description"] = "Changed"
    assert ci(document, "--branch", "b")[0] == 0
    assert held(registry, "desk/b") == document and held(registry, "desk/b", "scout")
    run(registry, "git", "merge-base", "--is-ancestor", first, "desk/b")


def test_a_branch_from_before_a_language_was_added(registry, ci, document, table):
    """It holds the contract, but a reader in the new language would pin a commit without its types."""
    table("desk", Document({"scout": "go"}, kept=True))
    code, out = ci(document, "--branch", "b")
    assert code == 0 and "- Go: " in out and "- TypeScript: " not in out           # only what it is written in
    table("desk", EVERY)
    old = run(registry, "git", "rev-parse", "desk/b")
    assert ci(document, "--branch", "b", "--check-only")[0] == 1                   # not published for everyone yet
    code, out = ci(document, "--branch", "b")
    new = run(registry, "git", "rev-parse", "desk/b")
    assert code == 0 and f"{new}.tar.gz" in out and "TeamId" in run(registry, "git", "show", f"{new}:ts/desk.d.ts")
    run(registry, "git", "merge-base", "--is-ancestor", old, new)                  # and the old pin stays


def test_a_reader_that_pins_nothing(registry, ci, document, table):
    """One in Rust writes a file of its own, so there is none here to hold back a branch, and no commit to give it."""
    table("desk", Document({"scout": "go", "till": "rust"}, kept=True))
    code, out = ci(document, "--branch", "b")
    assert code == 0 and "- Go: " in out and "- Rust: nothing to pin. " in out
    assert ci(document, "--branch", "b")[0] == 0


def test_a_branch_from_before_a_language_was_dropped(registry, ci, publishes, document, table):
    """It changed a file that main has removed since, which git leaves to someone to settle."""
    publishes(document)
    publishes(document, service="scout")
    document["info"]["description"] = "Changed"
    ci(document, "--branch", "b")
    pinned = run(registry, "git", "rev-parse", "desk/b")
    table("desk", Document({"scout": "go"}, kept=True))
    other = json.loads(json.dumps(document))
    publishes(other, service="scout")                                              # main's next publish removes it
    document["info"]["description"] = "Changed again"
    assert ci(document, "--branch", "b")[0] == 0
    assert held(registry, "desk/b") == document and "TeamID" in run(registry, "git", "show", "desk/b:go/desk/desk.go")
    files = run(registry, "git", "ls-tree", "-r", "--name-only", "desk/b").split()
    assert "ts/desk.d.ts" not in files and "ts/scout.d.ts" in files
    run(registry, "git", "merge-base", "--is-ancestor", pinned, "desk/b")


def test_the_commit_to_pin_is_the_one_this_run_pushed(registry, ci, document, monkeypatch):
    real, pushed = publish.git, []

    def git(*args, ok=False):
        done = real(*args, ok=ok)
        if args[0] == "push":      # and someone moves the branch before this run says what to pin
            pushed.append(real("rev-parse", "HEAD"))
            run(registry, "git", "update-ref", "refs/heads/desk/b", "main")
        return done

    monkeypatch.setattr(publish, "git", git)
    code, out = ci(document, "--branch", "b")
    assert code == 0 and out.count(pushed[0]) == 4      # on its own, and in each language's line


def test_a_change_that_breaks_is_refused_and_not_pushed(registry, ci, publishes, document):
    publishes(document)
    before = branches(registry)
    document["webhooks"].clear()
    code, out = ci(document, "--branch", "b")
    assert code == 1 and "- Pickup/cancel is gone" in out and branches(registry) == before


def test_main_checks_again(registry, ci, publishes, document):
    """What a pull request was checked against may not be what the registry holds by the time it merges."""
    ci(document, "--branch", "b")
    gained = json.loads(json.dumps(document))
    gained["webhooks"]["Pickup/hold"] = gained["webhooks"]["Pickup/cancel"]
    publishes(gained)
    code, out = ci(document)
    assert code == 1 and "- Pickup/hold is gone" in out and held(registry, "main") == gained


def test_without_a_key_it_only_checks(registry, ci, merge, document):
    code, out = ci(document, "--branch", "b", "--check-only")                      # nobody has published it
    assert code == 1 and "`python -m gen publish desk <document> --branch b`" in out
    code, out = ci(document, "--check-only")
    assert code == 1 and "`python -m gen publish desk <document>`" in out and branches(registry) == ["main"]
    ci(document, "--branch", "b")
    code, out = ci(document, "--branch", "another", "--check-only")                # any branch that holds it will do
    assert code == 0 and "`desk/b`" in out
    assert "compare/main...desk/b" in ci(document, "--check-only")[1]
    merge("desk/b")
    assert ci(document, "--check-only")[0] == 0


def test_main_when_no_branch_holds_it(registry, ci, merge, document):
    """Two pull requests that merged one after the other make a contract that neither one's branch has."""
    code, out = ci(document)
    assert code == 1 and "compare/main...desk/main" in out and held(registry, "desk/main") == document
    merge("desk/main")
    assert ci(document)[0] == 0


def test_a_document_nobody_pins(registry, ci, document, table):
    """A pull request's is checked, key or no key, and the service's main puts it on a branch of its own."""
    table("desk", Document({"scout": "typescript"}, kept=True, pinned=False))
    assert ci(document)[0] == 0 and branches(registry) == ["desk/main", "main"]
    first = run(registry, "git", "rev-parse", "desk/main")
    document["components"]["schemas"]["Answer"]["properties"]["late"] = {"type": "boolean"}
    for key in ([], ["--check-only"]):
        code, out = ci(document, "--branch", "b", *key)
        assert code == 0 and "it is published when this merges" in out and branches(registry) == ["desk/main", "main"]
    code, out = ci(document, "--check-only")
    assert code == 1 and "`python -m gen publish desk <document>`" in out
    assert ci(document)[0] == 0 and held(registry, "desk/main") == document
    run(registry, "git", "merge-base", "--is-ancestor", first, "desk/main")
    assert run(registry, "git", "diff", "--name-only", "--diff-filter=A", "main", "desk/main").split() == ["catalog/desk.json", "schemas/desk.json", "ts/desk.d.ts"]
    document["webhooks"].clear()
    assert ci(document, "--branch", "b", "--check-only")[0] == 1                   # and still refused
