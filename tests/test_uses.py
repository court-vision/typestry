"""
Which messages a reader uses, from its code: each language's way to name one, what doesn't count, and that nothing but
the contract's own names and the commit reaches the registry.
"""

import json
import subprocess

import pytest
from conftest import body, ref

from gen import typescript, uses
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
    go = 'import (\n\t"fmt"\n\t{}"github.com/court-vision/typestry/go/desk"\n)\n'
    root = repo(**{
        "go.mod": "module runner\n\nrequire (\n\tgithub.com/court-vision/typestry/go v0.0.0-20261222220824-" + pinned[:12] + "\n)\n",
        "cmd/flows/main.go": 'package main\n\nimport "runner/internal/flows"\n\nfunc main() { flows.Run() }\n',
        "cmd/clock/main.go": "package main\n\n" + go.format("") + "// desk.OutcomeNotFound is a word\nvar id desk.TeamID\n",
        "internal/flows/run.go": "package flows\n\n" + go.format("api ") + "var _ = api.PickupCommands\nvar o = api.OutcomeCancelled\nvar x = api.Elsewhere\n",
        "internal/flows/run_test.go": "package flows\n\n" + go.format("") + "var _ desk.CancelPickup\n",
        "internal/nobody/n.go": "package nobody\n\n" + go.format("") + "var _ = desk.CancelPickupPath\n",
    })
    found = uses.uses("a", root)
    assert named(found) == {("clock", "desk"): ["TeamId"], ("flows", "desk"): ["Outcome", "Pickup/cancel"]}
    assert {r["pinned"] for p in found["programs"] for r in p["reads"]} == {pinned}


def test_python(pinned, repo):
    archive = f"typestry @ https://github.com/court-vision/typestry/archive/{pinned}.tar.gz\n"
    root = repo(**{
        "requirements.txt": "fastapi\n" + archive,
        "services/a.py": '"""typestry.desk.EspnPlayerId in passing"""\nfrom typestry import Route, desk as d\n'
                         'x = d.CANCEL_PICKUP\ndef f(team: "list[d.TeamId]") -> None: ...\n',
        "services/b.py": "import typestry.desk\nfrom typestry.desk import Answer as A\ny: typestry.desk.Outcome\n",
        "services/c.py": "class desk: TeamId = 1\nz = desk.TeamId\n",
        "tests/test_a.py": "from typestry import desk\ndesk.CancelPickup\n",
    })
    assert named(uses.uses("c", root)) == {("c", "desk"): ["Answer", "Outcome", "TeamId", "cancel_pickup"]}


@pytest.mark.parametrize("own", ["api.ts", "api.d.ts"])
def test_typescript(pinned, repo, document, table, own):
    table("page", Document({"b": "typescript"}, kept=False, pinned=False, service="desk"))
    page = json.loads(json.dumps(document).replace("Answer", "Answer-Output"))
    page["paths"]["/week"] = {"get": {"operationId": "week", "responses": {"200": body(ref("Outcome"))}}}
    del page["webhooks"]
    root = repo(**{
        "package.json": json.dumps({"devDependencies": {"typestry": f"https://github.com/court-vision/typestry/archive/{pinned}.tar.gz"}}),
        f"src/types/generated/{own}": typescript.drop_in(read("page", page)),
        "src/types/shim.ts": 'import type { components, routes } from "./generated/api";\ntype S = components["schemas"];\n'
                             'export type A = S["Answer-Output"];\nexport type W = routes["GET /week"]["answers"];\n// S["TeamId"]\n',
        "src/lib/a.tsx": 'import type { components, TeamId } from "@/types/generated/api";\ntype P = components["schemas"]["CancelPickup"];\n',
        "src/lib/b.ts": 'import { type Outcome, type EspnPlayerId as E } from "typestry/desk";\nexport * as D from "typestry/desk";\n',
        "src/lib/other.ts": 'import { S } from "./elsewhere";\nconst t = S["Outcome"];\n',
        "src/lib/__tests__/a.test.ts": 'import type { Answer } from "typestry/desk";\n',
    })
    found = uses.uses("b", root)
    assert named(found) == {("b", "desk"): ["EspnPlayerId", "Outcome"],
                            ("b", "page"): ["AnswerOutput", "CancelPickup", "GET /week", "TeamId"]}
    assert {r["document"]: r["pinned"] for r in found["programs"][0]["reads"]} == {"desk": pinned, "page": None}


def test_a_reader_the_table_does_not_have(pinned, repo, table):
    root = repo(**{"requirements.txt": f"typestry @ https://github.com/court-vision/typestry/archive/{pinned}.tar.gz\n",
                   "a.py": "from typestry import desk, scout\nscout.TeamId\ndesk.TeamId\n"})
    with pytest.raises(ContractError, match="nobody reads nothing here, by gen/documents.py"):
        uses.uses("nobody", root)
    table("desk", Document({"a": "python"}, kept=True))
    table("scout", Document({"c": "python"}, kept=True))
    with pytest.raises(ContractError, match="c reads desk, and gen/documents.py doesn't say so"):
        uses.uses("c", root)


def test_what_reaches_the_registry(registry, pinned, repo, capsys):     # noqa: F811
    archive = f"typestry @ https://github.com/court-vision/typestry/archive/{pinned}.tar.gz\n"
    root = repo(**{"requirements.txt": archive, "secret_plans.py": "from typestry import desk\nmine = desk.TeamId\n"})
    before = branches(registry)
    assert uses.main(["c", str(root), "--check-only"]) == 0 and branches(registry) == before
    assert "c uses 1 name of the desk contract, as of" in capsys.readouterr().out

    assert uses.main(["c", str(root)]) == 0 and "has it now" in capsys.readouterr().out
    assert run(registry, "git", "ls-tree", "-r", "--name-only", "uses/c") == "uses/c.json"       # and nothing else
    text = run(registry, "git", "show", "uses/c:uses/c.json")
    assert json.loads(text) == {"reader": "c", "programs": [
        {"name": "c", "reads": [{"document": "desk", "pinned": pinned, "names": ["TeamId"]}]}]}
    assert "secret" not in text and "mine" not in text

    first = run(registry, "git", "rev-parse", "uses/c")
    subprocess.run(("git", "fetch", "-q"), check=True)
    assert uses.main(["c", str(root)]) == 0 and "had it already" in capsys.readouterr().out
    repo(**{"b.py": "from typestry.desk import CANCEL_PICKUP\n"})
    assert uses.main(["c", str(root)]) == 0
    assert run(registry, "git", "rev-parse", "uses/c~1") == first
    assert run(registry, "git", "worktree", "list").count("\n") == 0
