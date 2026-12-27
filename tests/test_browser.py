"""
A page's document: the whole API as FastAPI writes it, whose readers are in TypeScript. What only TypeScript can say
is in it, Go and Python name the place, and the check holds it to the live rule.
"""

import copy
import json
import re

import pytest
from conftest import body, maybe, ref

from gen import __main__ as cli
from gen import catalog, golang, python, typescript
from gen.changes import breaks
from gen.contract import ContractError, read
from gen.documents import DOCUMENTS

NUMBER, TEXT = {"type": "number"}, {"type": "string"}


def message(*required, **properties):
    return {"type": "object", "required": list(required), "properties": properties}


def tagged(*names):
    return {"oneOf": [ref(name) for name in names], "discriminator": {
        "propertyName": "type", "mapping": {name.lower(): f"#/components/schemas/{name}" for name in names}}}


API = {
    "openapi": "3.1.0",
    "info": {"title": "Acme API", "version": "1"},
    "paths": {
        "/week/{team_id}": {
            "get": {"operationId": "read_week", "responses": {"200": body(ref("Week"))}, "parameters": [
                {"in": "path", "name": "team_id", "required": True, "schema": {"type": "integer"}},
                {"in": "query", "name": "day", "schema": {**maybe({"type": "string", "format": "date"})}},
                {"in": "query", "name": "limit", "schema": {"type": "integer", "default": 20, "maximum": 100}}]},
            "put": {"operationId": "write_week", "requestBody": {"content": body(maybe(ref("Keeper-Input")))["content"]},
                    "responses": {"200": body({})}}},
        "/turns": {"post": {"operationId": "turn", "responses": {"200": {"content": {
            "application/json": {"schema": {}}, "text/event-stream": {}}}}}},
    },
    "components": {"schemas": {
        "Week": message("part", "note", "keepers", "parts", "Id",
                        part=tagged("Table", "Chart"), parts={"type": "array", "items": tagged("Table", "Chart")},
                        note={"anyOf": [NUMBER, TEXT, {"type": "null"}]}, keepers={"type": "array", "items": ref("Keeper-Output")},
                        side={"enum": ["you", "them"], "type": "string"}, sides={"type": "array", "items": {"enum": ["you", "them"]}},
                        size={"enum": [5, 8, None]}, kind={"const": "week", "type": "string"}, Id={"type": "integer"},
                        bare={"type": "array"}, **{"fg%": NUMBER}),
        "Keeper-Input": message("name", name=TEXT, round=maybe({"type": "integer"}, default=3), cost=maybe({"type": "integer"}, default=0),
                                levels={"type": "object", "additionalProperties": TEXT, "propertyNames": {"enum": ["lanes", "daily"]}}),
        "Keeper-Output": message("name", "round", name=TEXT, round=maybe({"type": "integer"}, default=3)),
        "Table": message("rows", "type", rows={"type": "array", "items": TEXT}, type={"const": "table", "type": "string"}),
        "Chart": message("type", type={"const": "chart", "type": "string"}, title=TEXT),
    }},
}


@pytest.fixture
def api():
    return copy.deepcopy(API)


def test_what_typescript_makes_of_it(api):
    text = typescript.write(read("site-api", api))
    for line in ("part: Table | Chart;", "parts: (Table | Chart)[];", "note: number | string | null;", "keepers: KeeperOutput[];",
                 'side?: "you" | "them";', 'sides?: ("you" | "them")[];', "size?: 5 | 8 | null;", 'kind?: "week";', "Id: number;",
                 "bare?: unknown[];", '"fg%"?: number;', "round?: number | null;", "round: number | null;",
                 "levels?: { [key: string]: string };"):
        assert f"  {line}\n" in text
    # Left out isn't null here, so what it reads as is told, 0 included.
    assert "  /** Left out, it reads as 3. */\n  round?:" in text and "  /** Left out, it reads as 0. */\n  cost?:" in text
    assert text.count("Left out") == 2


def test_a_file_of_the_pages_own(api, tmp_path, capsys):
    (tmp_path / "openapi.json").write_text(json.dumps(api))
    ask = ["types", str(tmp_path / "openapi.json"), "--to", str(tmp_path / "api.ts")]
    assert cli.main(ask) == 0
    alone = (tmp_path / "api.ts").read_text()
    ask.append("--service")
    assert cli.main([*ask, "site-api"]) == 0
    text = (tmp_path / "api.ts").read_text()
    assert text.startswith("// Generated from site-api's contract by typestry") and "export interface KeeperInput {" in text
    assert alone.startswith("// Generated from this repo's own API by typestry") and alone.split("\n", 1)[1] == text.split("\n", 1)[1]
    index = text[text.index("export interface components {\n  schemas: {\n"):text.index("export interface routes {\n")]
    assert '    "Keeper-Input": KeeperInput;\n' in index and index.count(";\n") == len(api["components"]["schemas"]) + 1
    assert cli.main([*ask, "flows"]) == 1 and "flows has no readers in TypeScript" in capsys.readouterr().err
    assert cli.main([*ask, "pages"]) == 1 and "Add it to typestry.toml" in capsys.readouterr().err


def test_every_route_by_its_method_and_path(api):
    api["paths"]["/turns"]["post"].update(deprecated=True, requestBody=body(ref("Table")))
    api["paths"]["/turns"]["delete"] = {"operationId": "forget", "responses": {"204": {"description": "Gone"}}}
    # A route that says nothing of who may call it goes by what the whole document says.
    api["security"] = [{"Session": []}]
    api["paths"]["/week/{team_id}"]["get"]["security"] = [{"Session": []}, {"Seal": [], "Key": []}]
    api["paths"]["/turns"]["post"]["security"] = []
    api["paths"]["/turns"]["delete"]["security"] = [{"Session": []}, {}]
    text = typescript.drop_in(read("site-api", api))
    assert text[text.index("export interface routes {"):] == """\
export interface routes {
  "GET /week/{team_id}": {
    path: {
      team_id: number;
    };
    query: {
      /** (YYYY-MM-DD) */
      day?: string;
      /** Left out, it reads as 20. */
      limit?: number;
    };
    security: "Session" | "Key and Seal";
    takes: undefined;
    answers: Week;
  };
  "PUT /week/{team_id}": {
    path: {
      team_id: string;
    };
    query: undefined;
    security: "Session";
    takes?: KeeperInput | null;
    answers: unknown;
  };
  /** @deprecated It is going away. */
  "POST /turns": {
    path: undefined;
    query: undefined;
    security: undefined;
    takes: Table;
    answers: unknown;
  };
  "DELETE /turns": {
    path: undefined;
    query: undefined;
    security: "Session" | undefined;
    takes: undefined;
    answers: undefined;
  };
}
"""
    # Only here: the modules are for readers who don't call the service.
    assert "routes" not in typescript.write(read("site-api", api))


def test_a_function_for_each_route(api, tmp_path, capsys):
    api["paths"]["/turns"]["post"].update(deprecated=True, description="Starts a turn.")
    (tmp_path / "openapi.json").write_text(json.dumps(api))
    ask = ["types", str(tmp_path / "openapi.json"), "--service", "site-api", "--to", str(tmp_path / "api.ts"), "--calls", str(tmp_path / "calls.ts")]
    assert cli.main([*ask, "--caller", "@/lib/api"]) == 0
    assert (tmp_path / "calls.ts").read_text() == """\
// Generated from site-api's contract by typestry (python -m gen types). Do not edit.

import { caller } from "@/lib/api";

export const readWeek = /* @__PURE__ */ caller("GET /week/{team_id}");

export const writeWeek = /* @__PURE__ */ caller("PUT /week/{team_id}");

/** Starts a turn. @deprecated It is going away. */
export const turn = /* @__PURE__ */ caller("POST /turns");
"""
    with pytest.raises(SystemExit):
        cli.main(ask)
    assert "--calls and --caller go together" in capsys.readouterr().err


def event(data, *name):
    """One of a stream, as OpenAPI 3.2 says it. FastAPI's own say no name."""
    return {"type": "object", "properties": {"event": {"const": name[0]} if name else {"type": "string"},
                                             "data": {"type": "string", "contentMediaType": "application/json", "contentSchema": data}}}


def streams(api, item):
    api["openapi"] = "3.2.0"
    api["paths"]["/turns"]["post"]["responses"]["200"]["content"]["text/event-stream"] = {"itemSchema": item}
    return api


def test_the_events_of_a_stream(api):
    contract = read("site-api", streams(api, {"oneOf": [event(ref("Table"), "table"), event(maybe(tagged("Table", "Chart")), "any one"),
                                                        event({"type": "object", "x-message": "desk/Answer"}, "answer")]}))
    text = typescript.drop_in(contract)
    assert """\
    answers: unknown;
    events:
      | { event: "table"; data: Table }
      | { event: "any one"; data: Table | Chart | null }
      | { event: "answer"; data: desk.Answer };
  };
""" in text
    assert 'import type * as desk from "contracts/desk";' in text
    assert '"answers": "events {table: Table, any one: Table | Chart | null, answer: desk/Answer}"' in catalog.write(contract)
    # Each of them, and which they are, may be said once and referred to.
    schemas(api).update(TableEvent=event(ref("Table"), "table"), TurnEvent={"oneOf": [ref("TableEvent"), event(NUMBER, "count")]})
    assert """\
      | { event: "table"; data: Table }
      | { event: "count"; data: number };
""" in typescript.drop_in(read("site-api", streams(api, ref("TurnEvent"))))
    # One whose events have no name, or an empty one, and one of which nothing is said, or not what its data is.
    for unnamed in (event(ref("Table")), event(ref("Table"), "")):
        assert '      | { event: "message"; data: Table };' in typescript.drop_in(read("site-api", streams(api, unnamed)))
    for nothing in (True, {}, {"type": "object", "properties": {"data": {"type": "string"}, "event": {"type": "string"}}}):
        text = typescript.drop_in(read("site-api", streams(api, nothing)))
        assert "answers: unknown;" in text and "events" not in text


@pytest.mark.parametrize("events, says", [
    ([event(TEXT, "note"), {"properties": {"event": {"const": "done"}}}], "POST /turns answers: its done event doesn't say what its data is"),
    ([event(TEXT, "note"), event(NUMBER, "note")], "POST /turns answers: has two events called note"),
])
def test_a_stream_that_leaves_something_out(api, events, says):
    with pytest.raises(ContractError) as caught:
        read("site-api", streams(api, {"oneOf": events}))
    assert says in str(caught.value)


@pytest.mark.parametrize("edit, says", [
    # An event more or less is stepped over, and so is the order they are said in.
    (lambda d: streams(d, {"oneOf": [event(ref("Chart"), "chart"), event(NUMBER, "count"), event(ref("Table"), "table")]}), []),
    (lambda d: streams(d, {"oneOf": [event(ref("Table"), "table")]}), []),
    # What is in one isn't.
    (lambda d: schemas(d)["Table"]["properties"].pop("rows"), ["Table.rows is gone: mark it deprecated first"]),
    (lambda d: streams(d, {"oneOf": [event(ref("Table"), "table"), event(TEXT, "count")]}), ["POST /turns answers, count was number, now text"]),
    (lambda d: streams(d, {"oneOf": [event(ref("Table"), "table"), event(maybe(NUMBER), "count")]}), ["POST /turns answers, count: "]),
    # Nor is a stream that no longer says what is in it.
    (lambda d: streams(d, {}), ["POST /turns answers was a stream of Table, number, now stream"]),
])
def test_what_an_open_page_can_take_of_a_stream(api, edit, says):
    old = read("site-api", streams(copy.deepcopy(api), {"oneOf": [event(ref("Table"), "table"), event(NUMBER, "count")]}))
    edit(streams(api, {"oneOf": [event(ref("Table"), "table"), event(NUMBER, "count")]}))
    lines = breaks(old, read("site-api", api), DOCUMENTS["site-api"])
    assert len(lines) == len(says) and all(s in line for s, line in zip(says, lines)), lines
    # What nothing was said of may be anything from now on.
    assert breaks(read("site-api", streams(copy.deepcopy(api), {})), read("site-api", api), DOCUMENTS["site-api"]) == []


@pytest.mark.parametrize("name, says", [
    ("delete", "POST /turns: would be called delete, and TypeScript has that word for itself"),
    ("caller", "POST /turns: would be called caller, and that is what makes them"),
    ("read__week", "POST /turns: would be called readWeek, and GET /week/{team_id} is too"),
])
def test_a_route_whose_name_is_taken(api, name, says):
    api["paths"]["/turns"]["post"]["operationId"] = name
    with pytest.raises(ContractError, match=re.escape(says)):
        typescript.calls(read("site-api", api), "@/lib/api")


def only(api, path, method="get", **schemas):
    """The document with one operation, and with the schemas given in place of its own."""
    api["paths"] = {path: {method: api["paths"][path][method]}}
    api["components"]["schemas"].update(schemas)
    return api


def test_what_a_path_takes_for_all_its_routes(api):
    week = api["paths"]["/week/{team_id}"]
    week["parameters"] = [week["get"]["parameters"].pop(0), {"in": "query", "name": "day", "schema": {"type": "integer"}}]
    read_week, write_week = read("site-api", api).routes[:2]
    assert [r.params["team_id"].shape.kind for r in (read_week, write_week)] == ["int", "int"]
    # A route's own goes before its path's.
    assert (read_week.query["day"].shape.kind, write_week.query["day"].shape.kind) == ("date", "int")
    assert list(read_week.query) == ["day", "limit"]


@pytest.mark.parametrize("edit, says", [
    (lambda d: only(d, "/week/{team_id}", "put"), "PUT /week/{team_id} takes what may be null or left out; say it is required, or put it in a message"),
    (lambda d: only(d, "/turns", "post"), "POST /turns answers with a stream of events"),
    (lambda d: week(d, note={"enum": ["a", "b"]}), "Week.note is one of 2 values; a set of words gets a name of its own"),
    (lambda d: week(d, note={"const": 5}), "Week.note is one of 1 values"),
    (lambda d: week(d, note=maybe(TEXT, default="none")), "Week.note defaults to 'none', which a reader takes for null"),
    (lambda d: week(d, Note=TEXT), "Week.Note is not a lower_case or camelCase name"),
])
@pytest.mark.parametrize("writer", [golang, python])
def test_what_go_and_python_cant_say_is_named(api, writer, edit, says):
    contract = read("site-api", edit(api))
    typescript.write(contract)
    with pytest.raises(ContractError) as caught:
        writer.write(contract)
    assert says in str(caught.value) and str(caught.value).startswith(("Go: ", "Python: "))


@pytest.mark.parametrize("edit, says, line", [
    (lambda d: only(d, "/week/{team_id}", Week=message()), "GET /week/{team_id} takes day, limit outside its path and body; put it in the body",
     "    limit: NotRequired[int]"),
    (lambda d: week(d, note={"anyOf": [NUMBER, TEXT]}), "Week.note is one of 2 shapes", "    note: NotRequired[float | str]"),
    (lambda d: week(d, note={"type": "array", "items": tagged("Table", "Chart")}), "Week.note is one of 2 shapes",
     "    note: NotRequired[list[Table | Chart]]"),
])
def test_what_only_go_cant_say(api, edit, says, line):
    contract = read("site-api", edit(api))
    assert line in python.write(contract).splitlines()
    with pytest.raises(ContractError) as caught:
        golang.write(contract)
    assert says in str(caught.value)


@pytest.mark.parametrize("name, schema, says", [
    ("Day", TEXT, "GET /week/{team_id} ?Day is not a lower_case or camelCase name"),
    ("side", {"enum": ["you", "them"]}, "GET /week/{team_id} ?side is one of 2 values; a set of words gets a name of its own"),
])
def test_a_query_python_cant_say_is_named(api, name, schema, says):
    api = only(api, "/week/{team_id}", Week=message())
    api["paths"]["/week/{team_id}"]["get"]["parameters"].append({"in": "query", "name": name, "schema": schema})
    with pytest.raises(ContractError) as caught:
        python.write(read("site-api", api))
    assert says in str(caught.value)


def week(d, **fields):
    """One route, whose answer has these fields and no more."""
    del d["paths"]["/week/{team_id}"]["get"]["parameters"][1:]
    return only(d, "/week/{team_id}", Week=message(**fields))


@pytest.mark.parametrize("edit, says", [
    (lambda d: d["paths"]["/week/{team_id}"]["get"]["parameters"].append({"in": "header", "name": "x-team"}), "takes x-team in its header"),
    (lambda d: d["paths"]["/turns"]["post"]["responses"]["200"].update(content={"text/csv": {}}), "POST /turns answers: text/csv, which isn't JSON"),
    (lambda d: d["components"]["schemas"].update(KeeperInput=message(), Week=message(a=ref("KeeperInput"))),
     "Keeper-Input: would be KeeperInput, which is another type's name"),
    (lambda d: week(d, note={"enum": [{"a": 1}]}), "Week.note: can't write a type for"),
    (lambda d: d["paths"]["/week/{team_id}"]["put"]["requestBody"].update(required=True),
     "PUT /week/{team_id} takes: has to be there and may be null"),
    (lambda d: week(d, note={"anyOf": [{"type": "null"}]}), "Week.note: is always null"),
])
def test_what_no_language_can_say(api, edit, says):
    edit(api)
    with pytest.raises(ContractError) as caught:
        read("site-api", api)
    assert says in str(caught.value)


# The live rule, with a reader that checks nothing: a page.

def schemas(d):
    return d["components"]["schemas"]


def query(d):
    return d["paths"]["/week/{team_id}"]["get"]["parameters"]


@pytest.mark.parametrize("edit, says", [
    (lambda d: query(d).append({"in": "query", "name": "slot", "schema": TEXT}), []),
    (lambda d: query(d).pop(), []),
    (lambda d: query(d).append({"in": "query", "name": "slot", "required": True, "schema": TEXT}),
     ["GET /week/{team_id} ?slot is new and always there: what an older build wrote doesn't have it"]),
    (lambda d: query(d)[1].update(required=True), ["GET /week/{team_id} ?day: may be left out before, now always there"]),
    (lambda d: query(d)[2]["schema"].update(maximum=50), ["GET /week/{team_id} ?limit: its maximum was 100, now 50"]),
    (lambda d: query(d)[2]["schema"].update(maximum=500), []),
    # Words, in an answer and in what is asked.
    (lambda d: schemas(d)["Week"]["properties"]["side"]["enum"].append("nobody"), []),
    (lambda d: schemas(d)["Week"]["properties"].update(side=TEXT), []),
    (lambda d: schemas(d)["Week"]["properties"].update(side=NUMBER), ["Week.side was words, now number"]),
    (lambda d: schemas(d)["Week"]["properties"].update(note=maybe({"enum": ["a", "b"]})), []),
    (lambda d: schemas(d)["Keeper-Input"]["properties"].update(name={"enum": ["Wemby", "Vassell"]}), ["KeeperInput.name was text, now words"]),
    (lambda d: schemas(d)["Keeper-Input"]["properties"]["levels"]["propertyNames"]["enum"].append("lineup"), []),
    (lambda d: schemas(d)["Keeper-Input"]["properties"]["levels"]["propertyNames"]["enum"].remove("daily"),
     ["KeeperInput.levels: its keys was ['daily', 'lanes'], now ['lanes']"]),
    # One of several shapes: another message is one more case, which a page steps over; another plain one isn't.
    (lambda d: schemas(d).update(Map=message("type", type={"const": "map"})) or schemas(d)["Week"]["properties"].update(
        part=tagged("Table", "Chart", "Map")), []),
    (lambda d: schemas(d)["Week"]["properties"].update(part=tagged("Chart", "Table")), []),
    (lambda d: schemas(d)["Week"]["properties"].update(part=ref("Chart")), []),
    (lambda d: schemas(d)["Table"]["properties"].pop("rows"), ["Table.rows is gone: mark it deprecated first"]),
    (lambda d: schemas(d)["Week"]["properties"].update(note={"anyOf": [TEXT, NUMBER, {"type": "null"}]}), []),
    (lambda d: schemas(d)["Week"]["properties"].update(note=maybe({"type": "integer"})), []),
    (lambda d: schemas(d)["Week"]["properties"].update(note=maybe({"anyOf": [NUMBER, TEXT, {"type": "boolean"}]})),
     ["Week.note was number or text, now number or text or bool"]),
    # An answer without a type, a stream, and a body that may be left out.
    (lambda d: d["paths"]["/week/{team_id}"]["put"]["responses"].update({"200": body(maybe(ref("Table")))}), []),
    (lambda d: schemas(d)["Week"]["properties"]["bare"].update(items=maybe(TEXT)), []),
    (lambda d: d["paths"]["/week/{team_id}"]["get"]["responses"].update({"200": body({})}),
     ["GET /week/{team_id} answers was Week (a message), now any"]),
    (lambda d: d["paths"]["/turns"]["post"]["responses"].update({"200": body(ref("Table"))}),
     ["POST /turns answers was stream, now Table (a message)"]),
    (lambda d: d["paths"]["/week/{team_id}"]["put"].update(requestBody=body(ref("Keeper-Input"))),
     ["PUT /week/{team_id} takes: may be null or left out before, now never null"]),
    (lambda d: d["paths"]["/turns"]["post"].update(requestBody={"content": body(ref("Table"))["content"]}), []),
    (lambda d: d["paths"]["/turns"]["post"].update(requestBody=body(ref("Table"))), ["takes was nothing, now Table (a message)"]),
])
def test_what_an_open_page_can_take(api, edit, says):
    old = read("site-api", copy.deepcopy(api))
    edit(api)
    lines = breaks(old, read("site-api", api), DOCUMENTS["site-api"])
    assert len(lines) == len(says) and all(s in line for s, line in zip(says, lines)), lines


def test_a_message_that_becomes_one_of_several(api):
    """A page reads it without asking which it is, so another one there isn't stepped over."""
    schemas(api)["Week"]["properties"]["part"] = ref("Table")
    old = read("site-api", copy.deepcopy(api))
    schemas(api)["Week"]["properties"]["part"] = tagged("Table", "Chart")
    line, = breaks(old, read("site-api", api), DOCUMENTS["site-api"])
    assert line == "Week.part was Table (a message), now Table or Chart"
