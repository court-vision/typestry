"""
What the page that shows every message reads: a contract's calls and types in no language's words, and the table.
"""

import json
import re
from pathlib import Path

from conftest import maybe
from test_browser import API

from gen import catalog
from gen.contract import read
from gen.documents import DOCUMENTS
from gen.generate import generate

ROOT = Path(__file__).resolve().parent.parent
THE_TABLE = tuple(DOCUMENTS)       # as it is, before conftest adds the tests' own services


def shown(service, document):
    found = json.loads(catalog.write(read(service, document)))
    return found, {t["name"]: t for t in found["types"]}, {c["name"]: c for c in found["calls"]}


def test_a_kept_document(document):
    document["components"]["schemas"]["CancelPickup"]["properties"]["quiet"].update(default=True, deprecated=True)
    found, types, calls = shown("desk", document)
    assert (found["document"], found["title"], found["says"]) == ("desk", "Court Vision desk", "What the desk serves")
    assert calls == {
        "Pickup/cancel": {"name": "Pickup/cancel", "kind": "command", "says": "Call it off.", "takes": "CancelPickup", "answers": "Answer"},
        "cancel_pickup": {"name": "cancel_pickup", "kind": "route", "at": "POST /pickups/{pickup_id}/cancel",
                          "says": "Cancel the row.", "takes": "CancelPickup", "answers": "Answer"}}
    assert types["TeamId"] == {"name": "TeamId", "kind": "id", "says": "a team someone saved", "type": "int", "limits": {"exclusiveMinimum": 0}}
    assert types["Outcome"]["words"] == {"cancelled": "it was pending", "not_found": "no such pickup"}
    assert types["CancelPickup"]["fields"] == [
        {"name": "team_id", "type": "TeamId", "says": "the team the caller owns"},
        {"name": "add_player_id", "type": "EspnPlayerId", "optional": True, "null": True},
        {"name": "quiet", "type": "bool", "deprecated": True, "optional": True, "default": True}]
    assert {f["name"]: f["type"] for f in types["Answer"]["fields"]} == {
        "outcome": "Outcome", "pickup": "object", "due_at": "time", "days": "date[]", "why": "Answer"}


def test_a_page_s_document():
    _, types, calls = shown("backend-api", API)
    assert calls["read_week"]["query"] == [{"name": "day", "type": "date", "optional": True, "null": True},
                                           {"name": "limit", "type": "int", "optional": True, "limits": {"maximum": 100}, "default": 20}]
    assert (calls["write_week"]["takes"], calls["turn"]["answers"]) == ("KeeperInput | null", "events")
    week = {f["name"]: f["type"] for f in types["Week"]["fields"]}
    assert (week["parts"], week["note"], week["size"], week["bare"]) == ("(Table | Chart)[]", "number | text", "5 | 8", "anything[]")
    assert {f["name"]: f["type"] for f in types["KeeperInput"]["fields"]}["levels"] == "{text: text}"


def test_shapes_inside_shapes(document):
    document["components"]["schemas"]["Answer"]["properties"].update(
        chances={"type": "array", "items": maybe({"type": "number"})},
        by_day={"type": "object", "patternProperties": {r"^\d+$": {"type": "array", "prefixItems": [{"type": "integer"}, {"type": "string"}],
                                                                  "minItems": 2, "maxItems": 2}}, "additionalProperties": False})
    _, types, _ = shown("desk", document)
    fields = {f["name"]: f["type"] for f in types["Answer"]["fields"]}
    assert (fields["chances"], fields["by_day"]) == ("(number | null)[]", "{int: [int, text]}")


def test_the_table():
    rows = {d["name"]: d for d in json.loads(catalog.index())["documents"]}
    assert rows.keys() == DOCUMENTS.keys() and all(rows[name]["why"] for name in THE_TABLE)
    assert rows["backend-api"] == {"name": "backend-api", "service": "backend", "readers": {"frontend": "typescript"}, "kept": False,
                                   "why": DOCUMENTS["backend-api"].why, "branch": "backend-api/main"}
    assert rows["backend"]["branch"] == "main" and rows["backend"]["service"] == "backend"


def test_the_readme_has_the_same_table():
    rows = {line.split("`")[1]: line for line in (ROOT / "README.md").read_text().splitlines() if re.match(r"\| `[a-z-]+` \| ", line)}
    for name in THE_TABLE:
        about, row = DOCUMENTS[name], rows[name]
        assert all(reader in row for reader in about.readers) and ("| kept" in row) == about.kept != ("| live |" in row), row


def test_a_line_per_type_and_none_for_a_document_that_is_gone(document, tmp_path):
    (tmp_path / "schemas").mkdir()
    (tmp_path / "schemas/desk.json").write_text(json.dumps(document))
    generate(tmp_path)
    before = (tmp_path / "catalog/desk.json").read_text().splitlines()
    document["components"]["schemas"]["TeamId"]["description"] = "a team that someone keeps"
    (tmp_path / "schemas/desk.json").write_text(json.dumps(document))
    generate(tmp_path)
    after = (tmp_path / "catalog/desk.json").read_text().splitlines()
    assert sum(a != b for a, b in zip(before, after, strict=True)) == 1
    (tmp_path / "schemas/desk.json").rename(tmp_path / "schemas/scout.json")
    assert "catalog/desk.json" in generate(tmp_path) and not (tmp_path / "catalog/desk.json").exists()
