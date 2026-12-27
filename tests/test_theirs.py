"""
A page's API that hands on what another service answered. Its document says whose message that is, so the page has the
type from that contract, nothing is written twice, and what the page uses of it is known.
"""

import copy
import json
import shutil
import subprocess

import pytest
from conftest import DOCUMENT, body, maybe, ref
from test_generate import HERE, TSC, registry

from gen import __main__ as cli
from gen import catalog, fields, golang, python, typescript
from gen.changes import breaks
from gen.contract import ContractError, read
from gen.documents import DOCUMENTS
from gen.generate import generate, theirs


def handed(name="desk/Answer", **more):
    return {"type": "object", "x-message": name, **more}


SITE = {
    "openapi": "3.1.0",
    "info": {"title": "Acme site", "version": "1"},
    "paths": {
        "/plan": {"post": {"operationId": "plan", "requestBody": body(ref("Ask")), "responses": {"200": body(ref("Plan"))}}},
        "/answer": {"get": {"operationId": "answer", "responses": {"200": body(maybe(handed()))}}}},
    "components": {"schemas": {
        "Ask": {"type": "object", "required": ["by"], "properties": {"by": {"type": "string"}, "seen": {"type": "array", "items": handed("scout/Outcome")}}},
        "Plan": {"type": "object", "required": ["answer", "kept"], "description": "What a press would do.", "properties": {
            "answer": maybe(handed(), description="As the desk gave it"), "kept": ref("Kept"),
            "short": handed(**{"x-without": ["due_at"]})}},
        "Kept": {**handed("desk/CancelPickup"), "required": ["id"], "additionalProperties": True, "properties": {"id": {"type": "integer"}}},
    }},
}


@pytest.fixture
def site():
    return copy.deepcopy(SITE)


def schema(document, name):
    return document["components"]["schemas"][name]


def test_a_page_has_the_type_of_the_contract_it_is_from(site):
    contract = read("site-api", site)
    assert contract.theirs() == {"desk/Answer": {"due_at"}, "desk/CancelPickup": set(), "scout/Outcome": set()}
    beside, own = typescript.write(contract), typescript.drop_in(contract)
    for text, where in ((beside, "."), (own, "contracts")):
        assert f'import type * as desk from "{where}/desk";\nimport type * as scout from "{where}/scout";\n' in text
        assert '  short?: Omit<desk.Answer, "due_at">;\n' in text
        for line in ("  /** As the desk gave it */\n  answer: desk.Answer | null;", "  seen?: scout.Outcome[];",
                     "export interface Kept extends desk.CancelPickup {\n  id: number;\n}"):
            assert f"{line}\n" in text
    assert "    answers: desk.Answer | null;\n" in own
    assert '"type": "desk/Answer without due_at"' in catalog.write(contract)
    assert '"type": "desk/Answer"' in catalog.write(contract) and '"over": "desk/CancelPickup"' in catalog.write(contract)
    schema(site, "Kept")["x-without"] = ["quiet"]
    contract = read("site-api", site)
    assert contract.theirs()["desk/CancelPickup"] == {"quiet"} and '"over": "desk/CancelPickup without quiet"' in catalog.write(contract)
    assert '\nexport interface Kept extends Omit<desk.CancelPickup, "quiet"> {\n' in typescript.write(contract)
    site["components"]["schemas"]["Omit"] = site["components"]["schemas"].pop("Kept")
    schema(site, "Plan")["properties"]["kept"] = ref("Omit")
    with pytest.raises(ContractError, match="a message called Omit would stand for TypeScript's own"):
        typescript.write(read("site-api", site))


def test_a_message_that_only_a_path_names(site):
    site["paths"] = {"/answer/{by}": {"get": {"operationId": "answer", "responses": {}, "parameters": [
        {"name": "by", "in": "path", "required": True, "schema": handed(**{"x-without": ["due_at"]})}]}}}
    assert read("site-api", site).theirs() == {"desk/Answer": {"due_at"}}


def test_what_a_module_is_called(site):
    site["paths"]["/answer"]["get"]["responses"]["200"] = body(handed("old-desk-2/Answer"))
    text = typescript.write(read("site-api", site))
    assert 'import type * as oldDesk2 from "./old-desk-2";\n' in text


@pytest.mark.skipif(not TSC.exists(), reason="needs npm install --no-save typescript")
def test_what_a_page_uses_of_it(site, tmp_path):
    """The contract it is from is where the use of a field is noted, so nothing is taken away there while the page reads it."""
    installed = registry(tmp_path / "node_modules" / "contracts", desk=DOCUMENT, scout=DOCUMENT)
    generate(installed)
    (tmp_path / "site.json").write_text(json.dumps(site))
    (tmp_path / "package.json").write_text("{}")
    shutil.copy(HERE / "tsconfig.json", tmp_path)
    (tmp_path / "node_modules" / "typescript").symlink_to(TSC.parents[1])
    (tmp_path / "api.ts").write_text(typescript.drop_in(read("site-api", site)))
    (tmp_path / "types.ts").write_text('''
import type { components, routes } from "./api";

export const why = (plan: components["schemas"]["Plan"]) => [plan.answer?.outcome, plan.kept.id, plan.kept.team_id];
export const pick = (plan: components["schemas"]["Plan"]) => plan.short?.pickup;
// @ts-expect-error: which the site takes out
export const due = (plan: components["schemas"]["Plan"]) => plan.short?.due_at;
export const days = (answer: routes["GET /answer"]["answers"]) => answer?.days;
// @ts-expect-error: the desk's answer has no such field
export const none = (plan: components["schemas"]["Plan"]) => plan.answer?.nothing;
''')
    done = subprocess.run(["node", TSC, "-p", tmp_path], capture_output=True, text=True)
    assert done.returncode == 0, done.stdout
    desk = installed / "ts" / "desk.d.ts"
    found = fields.typescript(tmp_path, [tmp_path / "api.ts", desk])
    assert {name: sorted(hows["read"]) for name, hows in found[desk]["fields"].items()} == {
        "Answer": ["days", "outcome", "pickup"], "CancelPickup": ["team_id"]}
    assert {name: sorted(hows["read"]) for name, hows in found[tmp_path / "api.ts"]["fields"].items()} == {
        "Plan": ["answer", "kept", "short"], "Kept": ["id"]}


def test_go_and_python_pass_it_on_unread(site):
    del site["paths"]["/answer"], schema(site, "Plan")["properties"]["kept"]
    contract = read("site-api", site)
    assert "Answer json.RawMessage" in " ".join(golang.write(contract).split())
    assert "answer: dict[str, Any] | None" in python.write(contract)


@pytest.mark.parametrize("writer", [golang, python])
def test_what_is_added_to_anothers_is_typescripts_alone(site, writer):
    del site["paths"]["/answer"]
    with pytest.raises(ContractError, match="Kept has the fields of desk/CancelPickup beside its own"):
        writer.write(read("site-api", site))


@pytest.mark.parametrize("edit, says", [
    (lambda d: schema(d, "Plan")["properties"].update(answer=handed("Answer")), "its x-message is 'Answer', not a document and a message"),
    (lambda d: schema(d, "Plan")["properties"].update(answer=handed(True)), "its x-message is True"),
    (lambda d: schema(d, "Plan")["properties"].update(answer={"type": "string", "x-message": "desk/Answer"}), "Plan.answer: has x-message, and is not an object"),
    (lambda d: schema(d, "Plan")["properties"].update(answer=handed(**{"x-without": "days"})), "its x-without is 'days', not a list"),
    (lambda d: schema(d, "Plan")["properties"].update(answer=handed(**{"x-without": []})), "its x-without is []"),
    (lambda d: schema(d, "Plan")["properties"]["short"].pop("x-message"), "Plan.short: its x-without is ['due_at']"),
    (lambda d: schema(d, "Kept").update(additionalProperties=False), "Kept: refuses a field it doesn't list, and has those of desk/CancelPickup too"),
])
def test_a_mark_that_means_nothing(site, edit, says):
    edit(site)
    with pytest.raises(ContractError) as caught:
        read("site-api", site)
    assert says in str(caught.value)


@pytest.mark.parametrize("name, says", [
    ("desk/Answers", "the desk contract here has no Answers"),
    ("scout/Answer", "the scout contract here has no Answer"),
    ("flows/Answer", "flows isn't another document that typestry.toml has read in TypeScript"),
    ("nobody/Answer", "nobody isn't another document"),
    ("site-api/Ask", "site-api isn't another document"),
])
def test_a_message_that_isnt_there(site, tmp_path, monkeypatch, capsys, name, says):
    root = registry(tmp_path, desk=DOCUMENT)
    schema(site, "Plan")["properties"]["answer"] = handed(name)
    del schema(site, "Ask")["properties"]["seen"], schema(site, "Plan")["properties"]["short"]
    with pytest.raises(ContractError) as caught:
        theirs(read("site-api", site), {"desk": read("desk", DOCUMENT)})
    assert says in str(caught.value) and f"site-api hands on {name}" in str(caught.value)
    # So neither the registry nor a page writes a file with it.
    (root / "schemas" / "site-api.json").write_text(json.dumps(site))
    with pytest.raises(ContractError):
        generate(root)
    monkeypatch.setattr(cli, "ROOT", root)
    assert cli.main(["types", str(root / "schemas" / "site-api.json"), "--service", "site-api", "--to", str(tmp_path / "api.ts")]) == 1
    assert says in capsys.readouterr().err and not (tmp_path / "api.ts").exists()


def test_a_field_that_isnt_there_to_take_out(site):
    schema(site, "Plan")["properties"]["short"]["x-without"] = ["due_at", "due_on"]
    with pytest.raises(ContractError, match="hands on desk/Answer without due_on, which it doesn't have"):
        theirs(read("site-api", site), {"desk": read("desk", DOCUMENT), "scout": read("scout", DOCUMENT)})


@pytest.mark.parametrize("edit, says", [
    # To say whose it is changes nothing that is sent, and nor does a page's reading of more of the other's.
    (lambda d, was: schema(was, "Plan")["properties"]["answer"]["anyOf"][0].pop("x-message"), []),
    (lambda d, was: schema(was, "Kept").pop("x-message"), []),
    # Another's in its place does, and so does no longer to say so.
    (lambda d, was: schema(d, "Plan")["properties"].update(answer=maybe(handed("desk/CancelPickup"))),
     ["Plan.answer was desk/Answer, now desk/CancelPickup"]),
    (lambda d, was: schema(d, "Plan")["properties"].update(answer=maybe({"type": "object"})), ["Plan.answer was desk/Answer, now row"]),
    # A field taken out is missed, and one that is back isn't.
    (lambda d, was: schema(d, "Plan")["properties"].update(answer=maybe(handed(**{"x-without": ["days", "why"]}))),
     ["Plan.answer was desk/Answer, now desk/Answer without days, why"]),
    (lambda d, was: schema(d, "Plan")["properties"].update(short=handed()), []),
    (lambda d, was: schema(d, "Kept").pop("x-message"), ["Kept had the fields of desk/CancelPickup too, now none"]),
    (lambda d, was: schema(d, "Kept").update({"x-message": "desk/Answer"}), ["Kept had the fields of desk/CancelPickup too, now desk/Answer"]),
    (lambda d, was: schema(d, "Kept").update({"x-without": ["quiet"]}),
     ["Kept had the fields of desk/CancelPickup too, now desk/CancelPickup without quiet"]),
    (lambda d, was: schema(was, "Kept").update({"x-without": ["quiet"]}), []),
    # What a page asks with is read the other way round.
    (lambda d, was: schema(d, "Ask")["properties"]["seen"].update(items={"type": "object"}), []),
    (lambda d, was: schema(d, "Ask")["properties"]["seen"].update(items=handed()), ["Ask.seen was scout/Outcome, now desk/Answer"]),
])
def test_what_an_open_page_can_take(site, edit, says):
    was = copy.deepcopy(site)
    edit(site, was)
    assert breaks(read("site-api", was), read("site-api", site), DOCUMENTS["site-api"]) == says
