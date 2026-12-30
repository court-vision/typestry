"""
Which messages a reader uses, from its code: each language's way to name one, what doesn't count, and that nothing but
the contract's own names and the commit reaches the registry.
"""

import json
import subprocess

import pytest
from conftest import body, ref

from gen import python, typescript, uses
from gen.contract import ContractError, read
from gen.documents import Document
from test_publish import branches, ci, merge, publishes, registry, run     # noqa: F401  the registry in a folder, and its CI


@pytest.fixture
def pinned(registry, publishes, document, tmp_path, monkeypatch):     # noqa: F811
    """The registry's commit that holds the desk's contract, from a fresh clone of the registry."""
    publishes(document)
    run(tmp_path, "git", "clone", "-q", registry, "reader-side")
    monkeypatch.chdir(tmp_path / "reader-side")
    return run(registry, "git", "rev-parse", "main")


@pytest.fixture
def repo(tmp_path):
    """A reader's checkout, from its files."""
    def one(**files):
        for name, text in files.items():
            path = tmp_path / "repo" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        return tmp_path / "repo"
    return one


def named(found):
    return {(p["name"], r["document"]): r["names"] for p in found["programs"] for r in p["reads"]}


def test_go_tells_its_programs_apart(pinned, repo):
    go = 'import (\n\t"fmt"\n\t{}"github.com/acme/contracts/go/desk"\n)\n'
    root = repo(**{
        "go.mod": "module runner\n\nrequire (\n\tgithub.com/acme/contracts/go v0.0.0-20261222220824-" + pinned[:12] + "\n)\n",
        "cmd/flows/main.go": 'package main\n\nimport "runner/internal/flows"\n\nfunc main() { flows.Run() }\n',
        "cmd/clock/main.go": "package main\n\n" + go.format("") + "// desk.OutcomeNotFound is a word\nvar id desk.TeamID\n",
        "internal/flows/run.go": "package flows\n\n" + go.format("api ") + "var _ = api.PickupCommands\nvar o = api.OutcomeCancelled\nvar x = api.Elsewhere\n",
        "internal/flows/run_test.go": "package flows\n\n" + go.format("") + "var _ desk.CancelPickup\n",
        "internal/nobody/n.go": "package nobody\n\n" + go.format("") + "var _ = desk.CancelPickupPath\n",
    })
    found = uses.uses("a", root, inside=False)
    assert named(found) == {("clock", "desk"): ["TeamId"], ("flows", "desk"): ["Outcome", "Pickup/cancel"]}
    assert {r["pinned"] for p in found["programs"] for r in p["reads"]} == {pinned}


def test_what_a_name_stands_for_in_python(document):
    document["paths"]["/pickups"] = {"get": {"operationId": "pickups", "responses": {"200": body(ref("Answer"))},
                                             "parameters": [{"in": "query", "name": "days", "schema": {"type": "integer"}}]}}
    names = python.names(read("desk", document))
    assert (names["PICKUPS"], names["PickupsQuery"], names["Answer"]) == (["pickups"], ["pickups"], ["Answer"])


def test_python(pinned, repo):
    archive = f"contracts @ https://github.com/acme/contracts/archive/{pinned}.tar.gz\n"
    root = repo(**{
        "requirements.txt": "fastapi\n" + archive,
        "services/a.py": '"""contracts.desk.EspnPlayerId in passing"""\nfrom contracts import Route, desk as d\n'
                         'x = d.CANCEL_PICKUP\ndef f(team: "list[d.TeamId]") -> None: ...\n',
        "services/b.py": "import contracts.desk\nfrom contracts.desk import Answer as A\ny: contracts.desk.Outcome\n",
        "services/c.py": "class desk: TeamId = 1\nz = desk.TeamId\n",
        "tests/test_a.py": "from contracts import desk\ndesk.CancelPickup\n",
    })
    assert named(uses.uses("c", root, inside=False)) == {("c", "desk"): ["Answer", "Outcome", "TeamId", "cancel_pickup"]}


@pytest.mark.parametrize("own", ["api.ts", "api.d.ts"])
def test_typescript(pinned, repo, document, table, own):
    table("page", Document({"b": "typescript"}, kept=False, pinned=False, service="desk"))
    page = json.loads(json.dumps(document).replace("Answer", "Answer-Output"))
    for name in ("week", "days"):
        page["paths"][f"/{name}"] = {"get": {"operationId": name, "responses": {"200": body(ref("Outcome"))}}}
    del page["webhooks"]
    root = repo(**{
        "package.json": json.dumps({"devDependencies": {"contracts": f"https://github.com/acme/contracts/archive/{pinned}.tar.gz"}}),
        f"src/types/generated/{own}": typescript.drop_in(read("page", page)),
        "src/types/shim.ts": 'import type { components, routes } from "./generated/api";\ntype S = components["schemas"];\n'
                             'export type A = S["Answer-Output"];\nexport type W = routes["GET /week"]["answers"];\n// S["TeamId"]\n',
        "src/lib/a.tsx": 'import type { components, TeamId } from "@/types/generated/api";\ntype P = components["schemas"]["CancelPickup"];\n',
        "src/lib/b.ts": 'import { type Outcome, type EspnPlayerId as E } from "contracts/desk";\nexport * as D from "contracts/desk";\n',
        "src/lib/calls.ts": typescript.calls(read("page", page), "./sender"),
        "src/lib/c.ts": 'import { cancelPickup, type EspnPlayerId } from "./calls";\nexport const a = cancelPickup;\n',
        "src/lib/d.ts": 'import * as calls from "@/lib/calls";\nexport const b = () => calls.days({});\n',
        "src/lib/other.ts": 'import { S } from "./elsewhere";\nconst t = S["Outcome"];\n',
        "src/lib/__tests__/a.test.ts": 'import type { Answer } from "contracts/desk";\n',
    })
    found = uses.uses("b", root, inside=False)
    assert named(found) == {("b", "desk"): ["EspnPlayerId", "Outcome"],
                            ("b", "page"): ["AnswerOutput", "CancelPickup", "GET /days", "GET /week", "POST /pickups/{pickup_id}/cancel", "TeamId"]}
    assert {r["document"]: r["pinned"] for r in found["programs"][0]["reads"]} == {"desk": pinned, "page": None}


@pytest.mark.parametrize("source, read_there", [
    ("@page/shared/api", "page"), ("@page/other/api", "other"), ("@page/shared/other/api", None), ("@else/where/api", None), ("page/api", None), ("@page", None)])
def test_typescript_in_packages_of_its_own(repo, document, table, source, read_there):
    """Two packages may each have an api.ts, and so may a library: an import is of the one that it names."""
    for name in ("page", "other"):
        table(name, Document({"b": "typescript"}, kept=False, pinned=False, service="desk"))
    found = uses.uses("b", repo(**{
        "package.json": json.dumps({"workspaces": ["packages/*"]}),
        "packages/other/package.json": json.dumps({"name": "@page/other"}),
        "packages/other/src/api.ts": typescript.drop_in(read("other", document)),
        "packages/shared/package.json": json.dumps({"name": "@page/shared"}),
        "packages/shared/src/api.ts": typescript.drop_in(read("page", document)),
        "packages/phone/src/a.ts": f'import type {{ TeamId }} from "{source}";\n',
        "packages/phone/e2e/server.ts": 'import type { Outcome } from "@page/shared/api";\n',
    }), inside=False)
    assert named(found) == ({("b", read_there): ["TeamId"]} if read_there else {})


def test_a_reader_the_table_does_not_have(pinned, repo, table):
    root = repo(**{"requirements.txt": f"contracts @ https://github.com/acme/contracts/archive/{pinned}.tar.gz\n",
                   "a.py": "from contracts import desk, scout\nscout.TeamId\ndesk.TeamId\n"})
    with pytest.raises(ContractError, match="nobody reads nothing here, by typestry.toml"):
        uses.uses("nobody", root, inside=False)
    table("desk", Document({"a": "python"}, kept=True))
    table("scout", Document({"c": "python"}, kept=True))
    with pytest.raises(ContractError, match="c reads desk, and typestry.toml doesn't say so"):
        uses.uses("c", root, inside=False)


def test_what_reaches_the_registry(registry, pinned, repo, tmp_path, capsys):     # noqa: F811
    archive = f"contracts @ https://github.com/acme/contracts/archive/{pinned}.tar.gz\n"
    root = repo(**{"requirements.txt": archive, "secret_plans.py": "from contracts import desk\nmine = desk.TeamId\n"})
    before = branches(registry)
    assert uses.main(["c", str(root), "--check-only"]) == 0 and branches(registry) == before
    assert "c uses 1 name of the desk contract, as of" in capsys.readouterr().out

    assert uses.main(["c", str(root)]) == 0 and "has it now" in capsys.readouterr().out
    assert run(registry, "git", "ls-tree", "-r", "--name-only", "uses/c") == "uses/c.json"       # and nothing else
    text = run(registry, "git", "show", "uses/c:uses/c.json")
    assert json.loads(text) == {"reader": "c", "at": None, "searched": ["de-sk", "desk", "scout"], "programs": [
        {"name": "c", "reads": [{"document": "desk", "pinned": pinned, "names": ["TeamId"], "fields": {}}]}]}
    assert "secret" not in text and "mine" not in text

    first = run(registry, "git", "rev-parse", "uses/c")
    subprocess.run(("git", "fetch", "-q"), check=True)
    assert uses.main(["c", str(root)]) == 0 and "had it already" in capsys.readouterr().out
    repo(**{"b.py": "from contracts.desk import CANCEL_PICKUP\n"})
    file = tmp_path / "found.json"
    assert uses.main(["c", str(root), "--to", str(file)]) == 0 and run(registry, "git", "rev-parse", "uses/c") == first
    assert uses.main(["c", "--put", str(file)]) == 0 and "has it now" in capsys.readouterr().out
    assert run(registry, "git", "rev-parse", "uses/c~1") == first
    assert run(registry, "git", "worktree", "list").count("\n") == 0


def test_the_later_code_wins(registry, pinned):     # noqa: F811
    """Two runs of a reader's CI may end in either order, and push at the same moment."""
    one = {"reader": "c", "at": "2026-12-23T09:00:00Z", "programs": []}
    assert uses.put(one) == "has it now"
    subprocess.run(("git", "update-ref", "-d", "refs/remotes/origin/uses/c"), check=True)      # as another clone, from before that
    assert uses.put({**one, "at": "2026-12-23T10:00:00Z"}) == "has it now"
    subprocess.run(("git", "fetch", "-q"), check=True)
    assert uses.put({**one, "at": "2026-12-23T09:30:00Z"}) == "has it from later code already"
    assert json.loads(run(registry, "git", "show", "uses/c:uses/c.json"))["at"] == "2026-12-23T10:00:00Z"
    assert run(registry, "git", "rev-list", "--count", "uses/c") == "2"


def test_a_message_that_no_code_names(pinned, repo, monkeypatch):
    """It is reached through another, or by types that a file passes on whole (`export *`)."""
    root = repo(**{"requirements.txt": f"contracts @ https://github.com/acme/contracts/archive/{pinned}.tar.gz\n"})
    monkeypatch.setitem(uses.FIELDS, "python", lambda _, programs, __: programs[0].uses("desk", "Answer", {"read": ["days"], "sent": []}))
    assert uses.uses("c", root)["programs"] == [{"name": "c", "reads": [
        {"document": "desk", "pinned": pinned, "names": ["Answer"], "fields": {"Answer": {"read": ["days"]}}}]}]


def test_a_search_that_fails_is_said_and_no_more(registry, pinned, repo, capsys, monkeypatch):     # noqa: F811
    root = repo(**{"requirements.txt": f"contracts @ https://github.com/acme/contracts/archive/{pinned}.tar.gz\n",
                   "a.py": "from contracts import desk\nmine = desk.TeamId\n"})
    monkeypatch.setitem(uses.FIELDS, "python", lambda *_: (_ for _ in ()).throw(RuntimeError("no pyright here")))
    assert uses.main(["c", str(root)]) == 0
    assert "Which fields c uses couldn't be found" in (out := capsys.readouterr().out) and "no pyright here" in out
    found = json.loads(run(registry, "git", "show", "uses/c:uses/c.json"))
    assert found["searched"] == [] and found["programs"][0]["reads"] == [{"document": "desk", "pinned": pinned, "names": ["TeamId"]}]
