"""
A pull request whose checks need one of the registry's own.

The actions go by the registry's main (registry.sh). It hasn't got what a pull request there is still to bring: a new
document or reader in typestry.toml, or something that the generator learns. So the other repo's pull request would stay red
until that one is merged, though nothing is wrong with it. It says which one it needs in its description, on a line of its own:

    Needs acme/contracts#32

and its checks then go by the registry as that one leaves it: main, with it merged in, in this clone alone. They run that one's
generator too, in a job that may have the key, so it has to be on a branch of the registry's own. A fork's is left out.

Once that one is merged, whichever way, the line changes nothing. A service's main never goes by it.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Optional

from gen.contract import ContractError
from gen.documents import REGISTRY
from gen.publish import REPO, git, say

LINE = re.compile(r"^[ \t]*(?:[-*][ \t]+)?needs:?[ \t]+(?:https://github\.com/)?([\w.-]+/[\w.-]+)(?:#|/pull/)(\d+)\b", re.I | re.M)
TAKEN = "TYPESTRY_NEEDED"       # set for the run that has them


def named() -> list[str]:
    """The registry's pull requests that the one being checked says it needs, by its description as this run was given it."""
    if os.environ.get("GITHUB_EVENT_NAME") != "pull_request":
        return []
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    found = LINE.findall(event["pull_request"]["body"] or "")
    return list(dict.fromkeys(number for repo, number in found if repo.lower() == REGISTRY.repo.lower()))


def take(number: str) -> bool:
    """Merge a pull request of the registry into this clone's main. False if it is there already, or has no branch there."""
    name = f"{REGISTRY.repo}#{number}"
    if git("fetch", "-q", "origin", f"refs/pull/{number}/head", ok=True) is None:
        raise ContractError(f"This pull request says it needs {name}, and there is no such pull request")
    head = git("rev-parse", "FETCH_HEAD") or ""
    if git("merge-base", "--is-ancestor", head, "origin/main", ok=True) is not None:
        return False
    if head not in (git("for-each-ref", "--format=%(objectname)", "refs/remotes/origin") or "").split():
        # Squashed into main, it isn't an ancestor either. What it brought is there then, so main alone decides.
        say(f"This pull request says that it needs {name}, which isn't on a branch of the registry: it is merged, it was closed, or it "
            "is a fork's. So this is checked against the registry's main as it is.\n")
        return False
    git("checkout", "-q", "--detach", "origin/main")
    if git("merge", "-q", "--no-edit", head, ok=True) is None:
        raise ContractError(f"This pull request needs {name}, which conflicts with the registry's main. Bring that one up to date, or "
                            "take the line out if it is merged")
    git("update-ref", "refs/remotes/origin/main", "HEAD")
    return True


def run(argv: list[str]) -> Optional[int]:
    """Run a command on the registry as the pull requests that this one needs leave it. None if it needs none that is open."""
    if TAKEN in os.environ:
        return None
    taken = [number for number in named() if take(number)]
    if not taken:
        return None
    names = " and ".join(f"{REPO}/pull/{number}" for number in taken)
    say(f"This pull request says that it needs {names}, so it is checked against the registry as it is with that merged. Merge that "
        "first.\n")
    # Anew, since the settings and the generator may be others now
    return subprocess.run([sys.executable, "-m", "gen", *argv], env={**os.environ, TAKEN: " ".join(taken)}).returncode


def hint() -> str:
    """What to do about a check that fails for what the registry hasn't got."""
    if os.environ.get("GITHUB_EVENT_NAME") != "pull_request" or TAKEN in os.environ:
        return ""
    return (f"\nIf a pull request of the registry brings that, name it in this one's description, on a line of its own, and push: "
            f"Needs {REGISTRY.repo}#<number>")
