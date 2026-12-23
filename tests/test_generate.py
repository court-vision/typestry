"""
From an OpenAPI document to each language: what each thing becomes, and that anything the registry can't
write faithfully is named instead of guessed. What TypeScript makes of the types is in types.ts, what a
Python type checker makes of them in reader.py, and every shape a Rust service sends in test_shapes.py.
"""

import json
import shutil
import subprocess
from pathlib import Path

import pytest
from conftest import EVERY, LIVE, MADE_UP, maybe, ref

from gen import golang, typescript
from gen.contract import ContractError, read
from gen.documents import DOCUMENTS, Document
from gen.generate import WRITERS, generate, since

ROOT = Path(__file__).resolve().parent.parent


def go(document):
    return golang.write(read("desk", document))


def ts(document):
    return typescript.write(read("desk", document))


def test_the_registrys_own_files_match_their_schemas(monkeypatch):
    for service in MADE_UP:
        monkeypatch.delitem(DOCUMENTS, service)
    assert generate(ROOT, check=True) == []


def test_an_id_is_a_type_of_its_own(document):
    text = go(document)
    assert "// TeamID is a team someone saved.\ntype TeamID int\n" in text
    assert '\tTeamID TeamID `json:"team_id"`' in text
    assert '\tAddPlayerID *ESPNPlayerID `json:"add_player_id,omitzero"`' in text


def test_words_are_constants_with_what_they_mean(document):
    text = go(document)
    assert '\t// it was pending\n\tOutcomeCancelled Outcome = "cancelled"' in text
    del document["components"]["schemas"]["Outcome"]["x-enum-descriptions"]
    assert '\tOutcomeCancelled Outcome = "cancelled"' in go(document)


def test_each_kind_of_field(document):
    text = go(document)
    for line in ('Pickup json.RawMessage `json:"pickup,omitzero"`', 'DueAt *time.Time `json:"due_at,omitzero"`',
                 'Days []string `json:"days"`', 'Why *Answer `json:"why,omitzero"`', 'Quiet bool `json:"quiet"`'):
        assert f"\t{line}\n" in text


def test_commands_and_routes(document):
    text = go(document)
    assert 'const PickupObject = "Pickup"' in text and "var PickupCommands = []string{PickupCancelCommand}" in text
    assert 'func CancelPickupPath(pickupID string) string {\n\treturn "/pickups/" + pickupID + "/cancel"\n}' in text


def test_only_what_an_operation_uses_is_written(document):
    assert "HTTPValidationError" not in go(document)


def test_what_is_going_away_says_so(document):
    document["components"]["schemas"]["CancelPickup"]["properties"]["quiet"]["deprecated"] = True
    document["paths"]["/pickups/{pickup_id}/cancel"]["post"]["deprecated"] = True
    assert go(document).count("Deprecated: it is going away.") == 2


@pytest.mark.skipif(not shutil.which("gofmt"), reason="needs Go")
def test_what_it_writes_is_gofmts_own(document, tmp_path):
    (tmp_path / "desk.go").write_text(go(document))
    got = subprocess.run(["gofmt", "-l", tmp_path], capture_output=True, text=True, check=True)
    assert got.stdout == ""


@pytest.mark.skipif(not shutil.which("gofmt"), reason="needs Go")
def test_what_a_contract_says_is_never_code(document, tmp_path):
    odd = 'a"; import "os'
    document["components"]["schemas"]["Outcome"].update(enum=[odd, "b\\n"], **{"x-enum-descriptions": ["one\nimport", "é"]})
    document["paths"]['/a"b/{type}'] = {"get": {"operationId": "odd", "responses": {}}}
    text = go(document)
    assert '= "a\\"; import \\"os"' in text and '= "b\\\\n"' in text
    assert 'func OddPath(type_ string) string {\n\treturn "/a\\"b/" + type_\n}' in text
    (tmp_path / "desk.go").write_text(text)
    assert subprocess.run(["gofmt", "-l", tmp_path], capture_output=True, text=True, check=True).stdout == ""


def test_typescript(document):
    fields = document["components"]["schemas"]["CancelPickup"]["properties"]
    fields["quiet"].update(deprecated=True, description="say nothing")
    text = ts(document)
    for piece in (
        '/** a team someone saved */\nexport type TeamId = number & { readonly __is?: "TeamId" };\n',
        '/** What happened */\nexport type Outcome =\n  /** it was pending */\n  | "cancelled"\n'
        '  /** no such pickup */\n  | "not_found";\n',
        "  /** the team the caller owns */\n  team_id: TeamId;\n  add_player_id?: EspnPlayerId | null;\n",
        "  /** say nothing @deprecated It is going away. */\n  quiet?: boolean;\n",
        "  pickup?: { [key: string]: unknown } | null;\n", "  /** (RFC 3339) */\n  due_at?: string | null;\n",
        "  days: string[];\n", "  why?: Answer | null;\n",
    ):
        assert piece in text
    assert "HTTPValidationError" not in text


def test_what_a_contract_says_stays_in_its_comment(document):
    document["components"]["schemas"]["Outcome"].update(
        enum=['a"; import "os', "b"], **{"x-enum-descriptions": ["over */ export const x = 1", ""]})
    text = ts(document)
    assert '  /** over *\\/ export const x = 1 */\n  | "a\\"; import \\"os"\n  | "b";' in text


def registry(folder, **documents):
    """A registry in a folder, with the schemas given."""
    (folder / "schemas").mkdir(parents=True)
    for service, document in documents.items():
        (folder / "schemas" / f"{service}.json").write_text(json.dumps(document))
    return folder


def test_a_document_is_written_in_its_own_languages(document, tmp_path, table):
    root = registry(tmp_path, desk=document)
    assert sorted(generate(root)) == ["catalog/desk.json", "catalog/index.json", "go/desk/desk.go", "python/typestry/desk.py",
                                      "ts/desk.d.ts"]
    table("desk", Document({"scout": "go"}, kept=True))
    assert generate(root, check=True) == ["catalog/index.json", "ts/desk.d.ts", "python/typestry/desk.py"]     # the others' are left
    generate(root)
    assert generate(root, check=True) == []
    assert (root / "go/desk/desk.go").exists() and not (root / "ts/desk.d.ts").exists()


def test_the_table(document, tmp_path, table, monkeypatch):
    assert all(set(d.languages) <= set(WRITERS) and d.languages for d in DOCUMENTS.values())
    root = registry(tmp_path, desk=document)
    table("desk", LIVE)
    with pytest.raises(ContractError, match="desk sends commands, which Restate keeps"):
        generate(root)
    monkeypatch.delitem(DOCUMENTS, "desk")
    with pytest.raises(ContractError, match="desk is not in the registry's table of documents. Add it to gen/documents.py"):
        generate(root)


def test_each_document_is_held_to_its_own_rule(document, tmp_path, table):
    """What this repo's own CI asks of a pull request (python -m gen breaks)."""
    del document["webhooks"]
    before = registry(tmp_path / "before", desk=document, scout=document)
    document["components"]["schemas"]["Answer"]["properties"]["at"] = {"type": "string"}
    document["components"]["schemas"]["Answer"]["required"].append("at")
    after = registry(tmp_path / "after", desk=document, scout=document)
    table("desk", LIVE)
    table("scout", EVERY)
    assert since(before / "schemas", after) == [
        "scout: Answer.at is new and always there: what an older build wrote doesn't have it"]


def test_two_services_that_would_share_a_package(document, tmp_path):
    registry(tmp_path, **{"desk": document, "de-sk": document})
    with pytest.raises(ContractError, match="desk and de-sk would both be written to go/desk/desk.go"):
        generate(tmp_path)


def schema(document, name):
    return document["components"]["schemas"][name]


@pytest.mark.parametrize("edit, says", [
    (lambda d: d.update(openapi="3.0.3"), "not an OpenAPI 3.1 document"),
    (lambda d: d["webhooks"].update({"cancel": d["webhooks"].pop("Pickup/cancel")}), "named Object/handler"),
    (lambda d: d["paths"]["/pickups/{pickup_id}/cancel"]["post"].pop("operationId"), "its operationId is ''"),
    (lambda d: d["paths"]["/pickups/{pickup_id}/cancel"]["post"].update(
        parameters=[{"in": "path", "name": "pickup_id"}, {"in": "query", "name": "dry_run"}]), "takes dry_run outside"),
    (lambda d: d["paths"].update({"/x/{a b}": {"get": {"operationId": "x", "responses": {}}}}), "'a b' in its path"),
    (lambda d: d["paths"].update({"/other": d["paths"]["/pickups/{pickup_id}/cancel"]}), "another route is called"),
    (lambda d: schema(d, "CancelPickup")["properties"].update(team_id=ref("Nope")), "CancelPickup.team_id: #/comp"),
    (lambda d: schema(d, "Answer")["properties"].update(why=maybe({"type": "string"}, default="none")), "takes for null"),
    (lambda d: schema(d, "Answer")["properties"].update(why={"anyOf": [{"type": "string"}, {"type": "integer"}]}),
     "is one of 2 shapes"),
    (lambda d: schema(d, "Answer")["properties"].update(why={"type": "object", "properties": {}}), "can't write a type"),
    (lambda d: schema(d, "Outcome").update({"x-enum-descriptions": ["one"]}), "doesn't say what each"),
    (lambda d: schema(d, "CancelPickup")["properties"].update(espn_id=maybe({"type": "string"}),
                                                              ESPNId=maybe({"type": "string"})), "not a lower_case or camelCase name"),
    (lambda d: (schema(d, "CancelPickup")["properties"].update(team=maybe(ref("TeamID"))),
                d["components"]["schemas"].update(TeamID={"type": "string"})), "would both be TeamID"),
])
def test_what_it_cant_write_is_named(document, edit, says):
    edit(document)
    with pytest.raises(ContractError) as caught:
        go(document)
    assert says in str(caught.value)
