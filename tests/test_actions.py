"""
A registry of somebody else's, from an empty repo to a removal that is refused: only a typestry.toml of its own, with the
actions as a service's CI and a reader's run them. GitHub is a folder here, and so is each job's machine.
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
    for key in ("GITHUB_ACTIONS", "GITHUB_STEP_SUMMARY", "GITHUB_EVENT_NAME", "GITHUB_EVENT_PATH", *run(tmp_path, "git", "rev-parse", "--local-env-vars").split()):
        monkeypatch.delenv(key, raising=False)
    ours = [("user.name", "t"), ("user.email", "t@t"), ("init.defaultBranch", "main"),
            *((f"url.{folder}/.insteadOf", address) for address in ("https://github.com/", "git@github.com:"))]
    for key, value in {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_CONFIG_COUNT": str(len(ours)),
                       **{f"GIT_CONFIG_KEY_{i}": key for i, (key, _) in enumerate(ours)},
                       **{f"GIT_CONFIG_VALUE_{i}": value for i, (_, value) in enumerate(ours)}}.items():
        monkeypatch.setenv(key, value)
    return folder


def steps(path):
    return (REPO / path / "action.yml").read_text().split("    - name: ")[1:]


def action(path, cwd, main=True, event="push", **inputs):
    """Run an action's steps as GitHub does, each with what its own env names and no more. `cwd` is the job's workspace, and
    what a job leaves for another is in `cwd`'s parent. Gives the exit code of the last step that ran, and what they all said."""
    knows = {f"inputs.{name}": value for name, value in {"source": ".", "registry": "crumb/contracts", "key": "a key", **inputs}.items()}
    knows |= {"runner.temp": str(cwd / "temp"), "github.ref == format('refs/heads/{0}', github.event.repository.default_branch)": main,
              "!startsWith(github.event_name, 'pull_request')": not event.startswith("pull_request"),
              "github.head_ref || (github.ref_name != github.event.repository.default_branch && github.ref_name) || ''": inputs.get("branch", "")}
    own = {"GITHUB_ACTION_PATH": str(REPO / path), "GITHUB_STEP_SUMMARY": "/dev/null", "GITHUB_OUTPUT": str(cwd / "output"),
           "GITHUB_WORKSPACE": str(cwd)}
    (cwd / "output").write_text("")
    (cwd / "temp").mkdir(exist_ok=True)
    said = ""

    def holds(condition):
        return all(bool(knows.get(part.removesuffix(" != ''"))) if part.endswith(" != ''") else knows[part] for part in condition.split(" && "))

    def value(text):
        return re.sub(r"\$\{\{ (.*?) \}\}", lambda found: knows[found[1]] if found[1] in knows else str(holds(found[1])).lower(), text)

    for step in steps(path):
        knows |= {f"steps.uses.outputs.{name}": value for name, value in
                  (line.split("=", 1) for line in (cwd / "output").read_text().splitlines())}
        if (when := re.search(r"^      if: (.*)$", step, re.M)) and not holds(when[1]):
            continue
        given = {name: value(text) for name, text in re.findall(r"^        ([\w-]+): (.*)$", step, re.M)}
        if "uses: actions/upload-artifact@" in step:
            (cwd.parent / "artifacts" / given["name"]).mkdir(parents=True, exist_ok=True)
            shutil.copy(given["path"], cwd.parent / "artifacts" / given["name"])
        elif "uses: actions/download-artifact@" in step:
            shutil.copytree(cwd.parent / "artifacts" / given["name"], given["path"], dirs_exist_ok=True)
        else:
            script = textwrap.dedent(step.split("      run: |\n")[1])
            done = subprocess.run(["bash", "--noprofile", "--norc", "-eo", "pipefail", "-c", script], cwd=cwd,
                                  env={**os.environ, **own, **given}, capture_output=True, text=True)
            said += done.stdout + done.stderr
            if done.returncode:
                return done.returncode, said
    return 0, said


@pytest.fixture
def clean(tmp_path):
    """The workspace of a job that has checked nothing out."""
    (tmp_path / "clean").mkdir()
    return tmp_path / "clean"


def test_the_action_that_runs_a_readers_own_code_cannot_be_given_the_key():
    assert not re.search(r"\bkey:|\bKEY\b", (REPO / "uses" / "action.yml").read_text())
    assert "source" not in re.findall(r"^  ([\w-]+):$", (REPO / "tell" / "action.yml").read_text(), re.M)


@pytest.mark.parametrize("path", [".", "tell"])
@pytest.mark.parametrize("where", [".", "app", "repos/of/ours"])
def test_the_key_is_refused_beside_a_checkout(github, clean, path, where):
    (clean / where / ".git").mkdir(parents=True)
    (clean.parent / "artifacts" / "uses-books").mkdir(parents=True)
    (clean / "orders.json").write_text("{}")
    code, out = action(path, clean, reader="books", service="orders", document="orders.json")
    assert code == 1 and "in a job that has a checkout" in out


@pytest.mark.skipif(not shutil.which("pyright"), reason="needs pyright")
def test_a_registry_of_somebody_elses(github, tmp_path, clean):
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
        (clean / "orders.json").write_text(json.dumps(document))
        return action(".", clean, service="orders", document="orders.json", branch=branch)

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
        # On a pull request there is nothing to tell. On main one job finds it, and another has the key
        assert action("uses", tmp_path / reader, main=False, reader=reader)[0] == 0 and not (tmp_path / "artifacts" / f"uses-{reader}").exists()
        assert action("tell", clean, main=False, reader=reader) == (0, "")
        # nor when one is merged, though GitHub says that this happens on main
        assert action("uses", tmp_path / reader, event="pull_request", reader=reader)[0] == 0 and not (tmp_path / "artifacts" / f"uses-{reader}").exists()
        assert action("tell", clean, event="pull_request", reader=reader) == (0, "")
        # Without a key it doesn't look for what was found
        code, out = action("tell", clean, reader=reader, key="")
        assert code == 0 and "There is no key here" in out, out
        code, out = action("uses", tmp_path / reader, reader=reader)
        assert code == 0 and "The registry" not in out, out
        code, out = action("tell", clean, reader=reader)
        assert code == 0 and f"The registry has it now, on `uses/{reader}`" in out, out
    code, refused = published(less, "less")
    assert code == 1 and "- books reads `Order.vat_rate`, as of" in refused and "kitchen" not in refused

    # And nowhere does it say whose the generator is
    files = [home / name for name in run(home, "git", "ls-files").split("\n")]
    everything = "\n".join([first, refused, *(file.read_text() for file in files)]).replace("typestry.toml", "")
    assert len(files) > 10 and not re.search("typestry|court|vision|nba|espn", everything, re.I)


def test_the_registry_that_the_action_is_from(github, tmp_path, clean):
    """The one a workflow means when it doesn't name another. It has a generator of its own, so that is the one that runs."""
    ours = settings((REPO / "typestry.toml").read_text()).repo
    run(tmp_path, "git", "init", "-q", tmp_path / "seed")
    (tmp_path / "seed" / "gen").mkdir()
    (tmp_path / "seed" / "gen" / "__main__.py").write_text("import os, sys\nprint('its own', *sys.argv[1:], os.environ['TYPESTRY_HOME'])\n")
    run(tmp_path / "seed", "git", "add", "-A")
    run(tmp_path / "seed", "git", "commit", "-q", "-m", "start")
    run(tmp_path, "git", "clone", "-q", "--bare", tmp_path / "seed", github / f"{ours}.git")
    (clean / "a.json").write_text("{}")
    code, out = action(".", clean, service="a", document="a.json", branch="b", registry="", key="")
    assert code == 0 and out.startswith(f"its own publish a {clean / 'a.json'} --branch b --check-only /")


@pytest.fixture
def described(tmp_path, monkeypatch):
    """Has what runs next be the check of a pull request with this description, as GitHub tells it."""
    def one(body, event="pull_request"):
        (tmp_path / "event.json").write_text(json.dumps({"pull_request": {"body": body}}))
        monkeypatch.setenv("GITHUB_EVENT_NAME", event)
        monkeypatch.setenv("GITHUB_EVENT_PATH", str(tmp_path / "event.json"))
    return one


@pytest.fixture
def registry(github, tmp_path):
    """A registry with no document yet, and pull requests there. `opens` gives the commit of one."""
    remote, home = github / "crumb" / "contracts.git", tmp_path / "contracts"
    empty = SETTINGS.split("[documents")[0]
    run(tmp_path, "git", "init", "-q", "--bare", remote)
    run(tmp_path, "git", "init", "-q", home)

    class Registry:
        def write(self, files):
            for name, text in files.items():
                (home / name).parent.mkdir(exist_ok=True)
                (home / name).write_text(text)
            # -P: by this repo's generator, where a test gives the registry one of its own
            run(home, sys.executable, "-P", "-m", "gen", env={**os.environ, "PYTHONPATH": str(REPO)})
            run(home, "git", "add", "-A")
            run(home, "git", "commit", "-q", "-m", "a change")

        def opens(self, number, files, branch="new", fork=False):
            run(home, "git", "checkout", "-q", "-B", branch, "main")
            self.write(files)
            run(home, "git", "push", "-q", remote, f"HEAD:refs/pull/{number}/head", *(() if fork else (f"HEAD:refs/heads/{branch}",)))
            run(home, "git", "checkout", "-q", "main")

        def merges(self, branch="new"):
            run(home, "git", "merge", "-q", "--no-ff", "-m", "merge", branch)
            run(home, "git", "push", "-q", remote, "main")

        def squashes(self, branch="new"):
            run(home, "git", "merge", "-q", "--squash", branch)
            run(home, "git", "commit", "-q", "-m", "squashed")
            run(home, "git", "push", "-q", remote, "main", f":refs/heads/{branch}")

        def moves_on(self, files):
            self.write(files)
            run(home, "git", "push", "-q", remote, "main")

    made = Registry()
    made.moves_on({"typestry.toml": empty})
    return made


NEW = {"typestry.toml": SETTINGS, "schemas/orders.json": json.dumps(ORDERS)}
ORDERED = {"service": "orders", "document": "orders.json", "branch": "first"}


def test_a_new_service_whose_document_is_still_in_a_pull_request_of_the_registry(registry, described, clean):
    (clean / "orders.json").write_text(json.dumps(ORDERS))
    registry.opens(7, NEW)

    # It says what to write where nothing is said, and only the registry's own counts
    for body in (None, "Merge crumb/contracts#7 first.", "Needs crumb/bread#7"):
        described(body)
        code, out = action(".", clean, **ORDERED, key="")
        assert code == 1 and "orders is not one of the registry's documents" in out and "Needs crumb/contracts#<number>" in out

    for body in ("Takes orders.\r\n\r\nNeeds crumb/contracts#7\r\n", "- needs: https://github.com/crumb/contracts/pull/7"):
        described(body)
        code, out = action(".", clean, **ORDERED, key="")
        assert code == 0 and "The orders contract is as the registry has it." in out, out
        assert "needs https://github.com/crumb/contracts/pull/7" in out and "Merge that first" in out

    # Another contract than the one there is still refused, by what an older build can take
    (clean / "orders.json").write_text(json.dumps(ORDERS).replace('"integer"', '"string"'))
    code, out = action(".", clean, **ORDERED, key="")
    assert code == 1 and "in a way an older build can't take" in out and "Needs crumb" not in out
    (clean / "orders.json").write_text(json.dumps(ORDERS))

    # The service's main doesn't go by it. Once it is merged, neither has anything to wait for
    described("Needs crumb/contracts#7", event="push")
    assert action(".", clean, **{**ORDERED, "branch": ""}, key="")[0] == 1
    registry.merges()
    assert action(".", clean, **{**ORDERED, "branch": ""}, key="")[0] == 0
    described("Needs crumb/contracts#7")
    code, out = action(".", clean, **ORDERED, key="")
    assert code == 0 and "Merge that first" not in out


def test_what_a_needed_pull_request_changes_stands_on_the_registrys_newest(registry, described, clean, tmp_path):
    """Its generator runs too, and what main has gained since it began is there."""
    registry.opens(7, {**NEW, "gen/__init__.py": "", "gen/__main__.py": "import sys\nprint('that one', *sys.argv[1:3], open('since').read())\n"})
    registry.moves_on({"since": "and main's"})
    (clean / "orders.json").write_text(json.dumps(ORDERS))
    described("Needs crumb/contracts#7")
    code, out = action(".", clean, **ORDERED)
    assert code == 0 and "that one publish orders and main's" in out, out
    (tmp_path / "books").mkdir()
    code, out = action("uses", tmp_path / "books", main=False, reader="books")
    assert code == 0 and "that one uses books and main's" in out, out


def test_a_needed_pull_request_that_cannot_be_had(registry, described, clean):
    (clean / "orders.json").write_text(json.dumps(ORDERS))
    registry.opens(7, {**NEW, "gen/__init__.py": "", "gen/__main__.py": "print('what they like')\n"}, fork=True)
    registry.opens(8, {**NEW, "note": "one"}, branch="note")
    registry.moves_on({"note": "two"})
    for number, why in ((7, "or it is a fork's"), (8, "conflicts with the registry's main"), (9, "there is no such pull request")):
        described(f"Needs crumb/contracts#{number}")
        code, out = action(".", clean, **ORDERED, key="")
        assert code == 1 and why in out and "what they like" not in out, out


def test_a_needed_pull_request_that_was_squashed_into_main(registry, described, clean):
    """What it brought is there, under another commit, and its branch is gone."""
    (clean / "orders.json").write_text(json.dumps(ORDERS))
    registry.opens(7, NEW)
    registry.squashes()
    described("Needs crumb/contracts#7")
    code, out = action(".", clean, **ORDERED, key="")
    assert code == 0 and "The orders contract is as the registry has it." in out and "Merge that first" not in out, out
