"""
A registry of somebody else's, from an empty repo to a removal that is refused: only a typestry.toml of its own, with the two
actions as a service's CI and a reader's run them. GitHub is a folder here.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from gen.documents import settings

REPO = Path(__file__).resolve().parent.parent
SETTINGS = '''
repo = "crumb/contracts"
package = "crumbs"
about = "What the bakery's services say to each other"
initialisms = ["VAT"]

[documents.orders]
readers = { kitchen = "go", books = "python" }
kept = false
why = "Asked and answered at once."
'''
ORDER = {"$ref": "#/components/schemas/Order"}
ORDERS = {
    "openapi": "3.1.0", "info": {"title": "orders service", "version": "1", "description": "What was bought."},
    "paths": {"/orders/{order_id}": {"get": {"operationId": "order", "description": "One order.",
                                             "responses": {"200": {"content": {"application/json": {"schema": ORDER}}}}}}},
    "components": {"schemas": {"Order": {"type": "object", "required": ["loaves"], "properties": {
        "loaves": {"type": "integer"}, "vat_rate": {"type": "number", "deprecated": True}, "note": {"type": "string"}}}}},
}


def run(cwd, *args, **more):
    done = subprocess.run([str(a) for a in args], cwd=cwd, capture_output=True, text=True, **more)
    assert done.returncode == 0, done.stdout + done.stderr
    return done.stdout.strip()


@pytest.fixture
def github(tmp_path, monkeypatch):
    """Where github.com's repos are, for whatever runs git here, over https or ssh."""
    folder = tmp_path / "github"
    monkeypatch.setenv("PATH", f"{Path(sys.executable).parent}:{os.environ['PATH']}")
    monkeypatch.delenv("TYPESTRY_HOME")
    for key in ("GITHUB_ACTIONS", "GITHUB_STEP_SUMMARY", *run(tmp_path, "git", "rev-parse", "--local-env-vars").split()):
        monkeypatch.delenv(key, raising=False)
    ours = [("user.name", "t"), ("user.email", "t@t"), ("init.defaultBranch", "main"),
            *((f"url.{folder}/.insteadOf", address) for address in ("https://github.com/", "git@github.com:"))]
    for key, value in {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_CONFIG_COUNT": str(len(ours)),
                       **{f"GIT_CONFIG_KEY_{i}": key for i, (key, _) in enumerate(ours)},
                       **{f"GIT_CONFIG_VALUE_{i}": value for i, (_, value) in enumerate(ours)}}.items():
        monkeypatch.setenv(key, value)
    return folder


def action(path, cwd, **inputs):
    """Run an action's steps as GitHub does, each with what its own env names and no more. Gives the exit code of the last
    one that ran, and what they all said."""
    asks = {"GITHUB_ACTION_PATH": str(REPO / path), "GITHUB_STEP_SUMMARY": "/dev/null", "GITHUB_OUTPUT": str(cwd / "output"),
            "KEY": "a key", "KEYED": "true", "REGISTRY": "crumb/contracts", **inputs}
    said = ""
    (cwd / "output").write_text("")
    for step in (REPO / path / "action.yml").read_text().split("    - name: ")[1:]:
        found = dict(line.split("=", 1) for line in (cwd / "output").read_text().splitlines())
        if (needs := re.search(r"if: steps\.uses\.outputs\.(\w+) != ''", step)) and needs[1] not in found:
            continue
        names = {"GITHUB_ACTION_PATH", "GITHUB_STEP_SUMMARY", "GITHUB_OUTPUT", *re.findall(r"^        (\w+): ", step, re.M)}
        env = {**os.environ, **{name: value for name, value in {**asks, "FOUND": found.get("found", "")}.items() if name in names}}
        done = subprocess.run(["bash", "--noprofile", "--norc", "-eo", "pipefail", "-c", textwrap.dedent(step.split("      run: |\n")[1])],
                              cwd=cwd, env=env, capture_output=True, text=True)
        said += done.stdout + done.stderr
        if done.returncode:
            return done.returncode, said
    return 0, said


def test_the_key_is_not_where_the_readers_own_code_runs():
    finds, tells = (REPO / "uses" / "action.yml").read_text().split("    - name: ")[1:]
    assert "        KEY: " not in finds and "        KEY: " in tells and "$SOURCE" not in tells


@pytest.mark.skipif(not shutil.which("pyright"), reason="needs pyright")
def test_a_registry_of_somebody_elses(github, tmp_path):
    # An empty repo, its settings, and `python -m gen` from a clone of this one
    remote, home = github / "crumb" / "contracts.git", tmp_path / "contracts"
    run(tmp_path, "git", "init", "-q", "--bare", remote)
    home.mkdir()
    (home / "typestry.toml").write_text(SETTINGS)
    run(home, sys.executable, "-m", "gen", env={**os.environ, "PYTHONPATH": str(REPO)})
    run(home, "git", "init", "-q")
    run(home, "git", "add", "-A")
    run(home, "git", "commit", "-q", "-m", "start")
    run(home, "git", "push", "-q", remote, "main")

    def published(document, branch):
        (tmp_path / "orders.json").write_text(json.dumps(document))
        return action(".", tmp_path, SERVICE="orders", DOCUMENT="orders.json", BRANCH=branch)

    # A service's pull request puts its contract there, and its main waits until that is merged
    code, first = published(ORDERS, "first")
    assert code == 0, first
    sha = run(remote, "git", "rev-parse", "orders/first")
    assert f"go get github.com/crumb/contracts/go@{sha}" in first
    assert f"crumbs @ https://github.com/crumb/contracts/archive/{sha}.tar.gz" in first
    code, out = published(ORDERS, "")
    assert code == 1 and "https://github.com/crumb/contracts/compare/main...orders/first" in out
    run(home, "git", "pull", "-q", "--no-rebase", remote, "orders/first")
    run(home, "git", "push", "-q", remote, "main")
    assert published(ORDERS, "")[0] == 0
    assert "VATRate" in (home / "go/orders/orders.go").read_text()

    # Until both readers have said what they use, nothing may go
    less = json.loads(json.dumps(ORDERS))
    del less["components"]["schemas"]["Order"]["properties"]["vat_rate"]
    code, out = published(less, "less")
    assert code == 1 and "kitchen hasn't said" in out and "books hasn't said" in out
    for reader, files in {
        "books": {"requirements.txt": f"crumbs @ https://github.com/crumb/contracts/archive/{sha}.tar.gz\n",
                  "books.py": "from crumbs import orders\n\n\ndef tax(order: orders.Order) -> float:\n    return order.get('vat_rate', 0)\n"},
        "kitchen": {"go.mod": "module kitchen\n"},
    }.items():
        (tmp_path / reader).mkdir()
        for name, text in files.items():
            (tmp_path / reader / name).write_text(text)
        run(tmp_path / reader, "git", "init", "-q")
        run(tmp_path / reader, "git", "add", "-A")
        run(tmp_path / reader, "git", "commit", "-q", "-m", "all of it")
        code, out = action("uses", tmp_path / reader, READER=reader, SOURCE=".", MAIN="true")
        assert code == 0 and f"The registry has it now, on `uses/{reader}`" in out, out
    code, refused = published(less, "less")
    assert code == 1 and "- books reads `Order.vat_rate`, as of" in refused and "kitchen" not in refused

    # And nowhere does it say whose the generator is
    files = [home / name for name in run(home, "git", "ls-files").split("\n")]
    everything = "\n".join([first, refused, *(file.read_text() for file in files)]).replace("typestry.toml", "")
    assert len(files) > 10 and not re.search("typestry|court|vision|nba|espn", everything, re.I)


def test_the_registry_that_the_action_is_from(github, tmp_path):
    """The one a workflow means when it doesn't name another. It has a generator of its own, so that is the one that runs."""
    ours = settings((REPO / "typestry.toml").read_text()).repo
    run(tmp_path, "git", "init", "-q", tmp_path / "seed")
    (tmp_path / "seed" / "gen").mkdir()
    (tmp_path / "seed" / "gen" / "__main__.py").write_text("import os, sys\nprint('its own', *sys.argv[1:], os.environ['TYPESTRY_HOME'])\n")
    run(tmp_path / "seed", "git", "add", "-A")
    run(tmp_path / "seed", "git", "commit", "-q", "-m", "start")
    run(tmp_path, "git", "clone", "-q", "--bare", tmp_path / "seed", github / f"{ours}.git")
    (tmp_path / "a.json").write_text("{}")
    code, out = action(".", tmp_path, SERVICE="a", DOCUMENT="a.json", BRANCH="b", REGISTRY="", KEY="")
    assert code == 0 and out.startswith(f"its own publish a {tmp_path / 'a.json'} --branch b --check-only /")
