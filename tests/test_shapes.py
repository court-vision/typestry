"""
Every shape a service sends beyond the plain ones, in each language: maps, tuples, items that may be null,
words with meanings, choices between messages, fields that may be left out. shapes/shapes.json is what a
Rust service's own types come out as (shapes/src/main.rs); pydantic's way of saying the same is beside it.
"""

import json
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest
from contracts import Route

from conftest import INSTALLED, KEPT, maybe, ref

from gen import golang, python, typescript
from gen.changes import breaks
from gen.contract import ContractError, read

ROOT = Path(__file__).resolve().parent
SHAPES = json.loads((ROOT / "shapes" / "shapes.json").read_text())

PLAYER = {"playerId": 1641705, "injuryStatus": None, "kind": "one_for_one", "only": "points", "at": "2026-12-23T00:00:00"}
BOARD = {
    "players": [PLAYER], "you": 41.5, "rank": None, "chances": [0.5, None], "now": [1.5, 2.5], "attempts": [None, 1.5],
    "seats": {"-3": [1, 2]}, "status": "final", "best": {**PLAYER, "winChance": 0.61}, "best_status": None,
    "moves": {"0": {"5": [{"outcome": "open", "slot": 1}, {"outcome": "taken", "by": None, "slot": 2}]}},
    "names": ["Victor Wembanyama"], "by_kind": {"one_for_one": 1.5}, "nights": {"2026-12-23": 2.5}, "waiting": True, "ms": 3.5,
}


@pytest.fixture
def shapes():
    return json.loads(json.dumps(SHAPES))


def lines(text):
    return [" ".join(line.split()) for line in text.splitlines()]


@pytest.mark.parametrize("name, go, ts, py", [
    ("a map", "Weights map[string]float64 `json:\"weights\"`", "weights: { [key: string]: number };", "weights: dict[str, float]"),
    ("a map by whole numbers", "Periods map[int][]int `json:\"periods,omitzero\"`", "periods?: { [key: number]: number[] };",
     "periods: NotRequired[dict[str, list[int]]]"),
    ("a map by a set of words", "ByKind map[string]float64 `json:\"by_kind\"`", "by_kind: { [key: string]: number };",
     "by_kind: dict[str, float]"),
    ("a map of what may be null", "Shares map[string]*float64 `json:\"shares,omitzero\"`",
     "shares?: { [key: string]: number | null };", "shares: NotRequired[dict[str, float | None]]"),
    ("a tuple of one kind", "Attempts [2]*float64 `json:\"attempts\"`", "attempts: [number | null, number | null];",
     "attempts: tuple[float | None, float | None]"),
    ("a tuple of two", "Named []json.RawMessage `json:\"named\"`", "named: [string, number][];", "named: list[tuple[str, int]]"),
    ("items that may be null", "Chances []*float64 `json:\"chances\"`", "chances: (number | null)[];", "chances: list[float | None]"),
    ("anything", "Timeline json.RawMessage `json:\"timeline\"`", "timeline: unknown;", "timeline: Any"),
    ("a choice", "Presses []Press `json:\"presses\"`", "presses: Press[];", "presses: list[Press]"),
    ("its cases", "type Press = json.RawMessage", "export type Press = PressPlace | PressClear | PressSwap;",
     "type Press = PressPlace | PressClear | PressSwap"),
    ("the word that tells", "Do string `json:\"do\"`", 'do: "swap";', 'do: Literal["swap"]'),
    ("null or a value", "Rank *int `json:\"rank\"`", "rank: number | null;", "rank: int | None"),
    ("a number that isn't 0, left out", "Runs *int `json:\"runs,omitzero\"`", "runs?: number;", "runs: NotRequired[int]"),
    ("words, left out", "Status *Status `json:\"status,omitzero\"`", "status?: Status;", "status: NotRequired[Status]"),
    ("a list, left out", "Give []int `json:\"give,omitzero\"`", "give?: number[];", "give: NotRequired[list[int]]"),
    ("0, left out", "Seed int `json:\"seed\"`", "seed?: number;", "seed: NotRequired[int]"),
    ("left out for a reason not given", "Waiting *bool `json:\"waiting,omitzero\"`", "waiting?: boolean;", "waiting: NotRequired[bool]"),
    ("camelCase", "InjuryStatus *string `json:\"injuryStatus\"`", "injuryStatus: string | null;", "injuryStatus: str | None"),
])
def test_what_each_shape_becomes(shapes, name, go, ts, py):
    contract = read("shapes", shapes)
    for writer, line in ((golang, go), (typescript, ts), (python, py)):
        assert line in lines(writer.write(contract)), f"{name}, {writer.__name__}"


def test_what_a_field_left_out_reads_as(shapes):
    contract = read("shapes", shapes)
    for writer, mark in ((golang, "//"), (python, "#")):
        text = lines(writer.write(contract))
        assert f"{mark} Left out, it reads as 10000." in text and f'{mark} Left out, it reads as "snake".' in text
        assert not [line for line in text if "null." in line or "reads as 0" in line]    # every language's own reading
    assert "/** Left out, it reads as 10000. */" in lines(typescript.write(contract))
    assert "# A matchup's calendar weeks. Its keys are whole numbers, as text. Left out, it reads as {}." in lines(python.write(contract))


def test_words_with_and_without_a_meaning(shapes):
    status = read("shapes", shapes).types["Status"]
    assert status.words == {"current": "", "upcoming": "", "final": "Played out."}


def load(shapes):
    """The Python module of a contract, imported."""
    module = types.ModuleType("shapes_as_read")
    sys.modules[module.__name__] = module       # where a TypedDict looks up the names its fields use
    exec(python.write(read("shapes", shapes)), module.__dict__)
    return module


def test_an_answer_is_read_as_it_was_sent(shapes):
    got = load(shapes).BOARD.read(json.dumps({**BOARD, "new": "a field from a later version"}))
    assert json.loads(json.dumps(got)) == BOARD


@pytest.mark.parametrize("edit, where", [
    ({"status": "over"}, "status"), ({"ms": "3.5"}, "ms"), ({"names": None}, "names"), ({"now": [1.5]}, "now.1"),
    ({"seats": {"1": [None]}}, "seats.1.0"), ({"moves": {"0": {"5": [{"outcome": "lost", "slot": 1}]}}}, "moves.0.5.0"),
])
def test_an_answer_that_isnt_one_is_refused(shapes, edit, where):
    with pytest.raises(ValueError) as caught:
        load(shapes).BOARD.read(json.dumps({**BOARD, **edit}).encode())
    assert f"\n{where}" in str(caught.value)


def test_an_answer_with_nothing_in_it(shapes):
    module = load(shapes)
    assert Route("CLEAR", "DELETE", "/board", None, None).read(b"") is None
    with pytest.raises(ValueError):
        module.BOARD.read(b"")


@pytest.mark.parametrize("name", ["from", "int"])
def test_a_field_a_class_cant_have(shapes, name):
    move = shapes["components"]["schemas"]["Move"]
    move["properties"][name] = {"type": ["integer", "null"], "description": "the slot he leaves"}
    move["required"].append(name)
    text = python.write(read("shapes", shapes))
    assert f'Move = TypedDict("Move", {{\n    "add": "int",\n    # the slot he leaves\n    "{name}": "int | None",\n}})' in text
    assert load(shapes).Move.__required_keys__ == {"add", name}


def test_a_docstring_cant_end_early(shapes):
    shapes["components"]["schemas"]["Move"]["description"] = 'A """move""" with a \\ and a "'
    assert load(shapes).Move.__doc__ == 'A """move""" with a \\ and a "'


PAST = [{"in": "query", "name": "night", "required": True, "schema": {"type": "string", "format": "date"}},
        {"in": "query", "name": "status", "schema": maybe(ref("Status"))},
        {"in": "query", "name": "days", "description": "How many back", "schema": {"type": "integer", "default": 30}}]


def test_what_follows_the_question_mark(shapes):
    shapes["paths"]["/v1/board"]["post"]["parameters"] = PAST
    text = python.write(read("shapes", shapes))
    assert text[text.index("class BoardQuery"):] == '''\
class BoardQuery(TypedDict):
    """What may follow the ? of POST /v1/board"""

    # (YYYY-MM-DD)
    night: str
    status: NotRequired[Status]
    # How many back. Left out, it reads as 30.
    days: NotRequired[int]


# A board of players.
BOARD: Route[Ask, BoardAnswer, BoardQuery] = Route(
    "board", "POST", "/v1/board", Ask, BoardAnswer, BoardQuery)
'''
    module = load(shapes)
    assert module.BOARD.query is module.BoardQuery and module.BOARD.answers is module.BoardAnswer
    assert Route[None, int] and Route("LAST", "GET", "/last", None, int).query is None      # a route need not say it has none


def test_a_query_named_as_a_message_is(shapes):
    shapes["paths"]["/v1/board"]["post"].update(parameters=PAST, operationId="best")
    shapes["components"]["schemas"]["BestQuery"] = shapes["components"]["schemas"].pop("Move")
    with pytest.raises(ContractError, match="the query of route best and type BestQuery would both be BestQuery"):
        python.write(read("shapes", json.loads(json.dumps(shapes).replace("schemas/Move", "schemas/BestQuery"))))


GO = """package shapes

import ("encoding/json"; "testing")

func TestItComesThroughUnchanged(t *testing.T) {
	var sent BoardAnswer
	if err := json.Unmarshal([]byte(`%s`), &sent); err != nil { t.Fatal(err) }
	back, _ := json.Marshal(sent)
	var a, b any
	json.Unmarshal([]byte(`%s`), &a); json.Unmarshal(back, &b)
	x, _ := json.Marshal(a); y, _ := json.Marshal(b)
	if string(x) != string(y) { t.Fatalf("sent %%s\\npassed on %%s", x, y) }

	left := map[string]any{}
	some, _ := json.Marshal(Ask{Timeline: json.RawMessage(`1`)})
	json.Unmarshal(some, &left)
	for _, key := range []string{"runs", "reseed", "order", "status", "window", "give", "periods", "mine", "periods_raw"} {
		if _, there := left[key]; there { t.Errorf("%%s was sent, and what it reads as left out is lost", key) }
	}
}
"""


@pytest.mark.skipif(not shutil.which("go"), reason="needs Go")
def test_go_passes_it_on_and_leaves_out_what_isnt_set(shapes, tmp_path):
    (tmp_path / "go.mod").write_text((INSTALLED / "go" / "go.mod").read_text())
    (tmp_path / "shapes.go").write_text(golang.write(read("shapes", shapes)))
    (tmp_path / "shapes_test.go").write_text(GO % (json.dumps(BOARD), json.dumps(BOARD)))
    assert subprocess.run(["gofmt", "-l", "shapes.go"], cwd=tmp_path, capture_output=True, text=True, check=True).stdout == ""
    done = subprocess.run(["go", "test", "./..."], cwd=tmp_path, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr


@pytest.mark.skipif(not shutil.which("pyright"), reason="needs pyright")
def test_a_type_checker_holds_a_reader_to_it(shapes, tmp_path):
    last = {k: v for k, v in shapes["paths"]["/v1/board"]["post"].items() if k != "requestBody"}
    shapes["paths"]["/v1/last"] = {"get": {**last, "operationId": "last"}}       # a route that takes nothing
    shapes["paths"]["/v1/past"] = {"get": {**last, "operationId": "past", "parameters": PAST}}       # and one with a query
    (tmp_path / "shapes.py").write_text(python.write(read("shapes", shapes)))
    for file in ("reader.py", "pyrightconfig.json"):
        shutil.copy(ROOT / file, tmp_path)
    (tmp_path / "contracts").symlink_to(INSTALLED / "python" / "contracts")
    done = subprocess.run(["pyright", "--pythonpath", sys.executable], cwd=tmp_path, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr


# pydantic says some of it in other words.

def fields(document, **properties):
    """The contract with one message, and what each of its fields becomes in Python."""
    document["components"]["schemas"]["CancelPickup"] = {"type": "object", "properties": properties}
    contract = read("desk", document)
    return {f.name: python._type(f.shape) for f in contract.types["CancelPickup"].fields.values()}


def test_pydantics_words_for_them(document):
    number = {"type": "number"}
    assert fields(
        document,
        by_word={"type": "object", "additionalProperties": number, "propertyNames": {"enum": ["pts", "reb"]}},
        pair={"type": "array", "minItems": 2, "maxItems": 2, "prefixItems": [{"type": "integer"}, {"type": "string"}]},
        some={"type": "array", "items": {"anyOf": [number, {"type": "null"}]}},
        thing={"title": "Thing"},
        price={"type": "array", "items": {"anyOf": [number, {"type": "string"}, {"type": "null"}]}},
    ) == {"by_word": "dict[str, float]", "pair": "tuple[int, str]", "some": "list[float | None]", "thing": "Any",
          "price": "list[float | str | None]"}


def test_a_choice_between_messages_with_names_of_their_own(document):
    schemas = document["components"]["schemas"]
    for word in ("add", "drop"):
        schemas[word.title()] = {"type": "object", "required": ["do"], "properties": {"do": {"type": "string", "const": word}}}
    schemas["Press"] = {"oneOf": [ref("Add"), ref("Drop")], "discriminator": {"propertyName": "do", "mapping": {
        "add": "#/components/schemas/Add", "drop": "#/components/schemas/Drop"}}}
    fields(document, press=ref("Press"))
    assert "type Press = Add | Drop\n" in python.write(read("desk", document))


def test_a_choice_with_a_field_beside_it_has_it_in_every_case(shapes):
    """An answer that is one of several shapes, with how long it took (serde's flatten)."""
    schemas = shapes["components"]["schemas"]
    timed = schemas["BoardAnswer"]
    schemas["BoardAnswer"] = {"type": "object", "required": ["ms"], "properties": {"ms": timed["properties"]["ms"]}, "oneOf": [
        {"$ref": "#/components/schemas/Move", "type": "object", "required": ["what"],
         "properties": {"what": {"type": "string", "const": "move"}}},
        {"type": "object", "required": ["what"], "properties": {"what": {"type": "string", "const": "none"}}}]}
    contract = read("shapes", shapes)
    assert contract.types["BoardAnswer"].cases == {"move": "BoardAnswerMove", "none": "BoardAnswerNone"}
    assert [list(contract.types[f"BoardAnswer{word}"].fields) for word in ("Move", "None")] == [
        ["what", "add", "ms"], ["what", "ms"]]
    assert "type BoardAnswer = BoardAnswerMove | BoardAnswerNone\n" in python.write(contract)
    assert "Move" in contract.types                              # the message itself is still the ask's


# What it can't write, and what an older build can't take.

@pytest.mark.parametrize("edit, says", [
    (lambda s: s["Press"]["oneOf"][1]["properties"].pop("do"), "Press: is one of 3 shapes; they need a field"),
    (lambda s: s["Press"]["oneOf"][1]["required"].remove("do"), "Press: is one of 3 shapes; they need a field"),
    (lambda s: s["Press"]["oneOf"][1]["properties"]["do"].update(const="place"), "Press: two of its cases have place as their do"),
    (lambda s: s.update(PressClear=s["Move"]), "Press's clear case would be PressClear, which is another type's name"),
    (lambda s: s["Move"].update(additionalProperties={"type": "integer"}), "Move: holds a map beside its own fields"),
    (lambda s: s["BoardAnswer"]["properties"]["now"].pop("minItems"), "BoardAnswer.now: is a list whose first 2 items differ"),
    (lambda s: s["BoardAnswer"]["properties"]["now"].pop("maxItems"), "a tuple has all of them, and no more"),
    (lambda s: s["BoardAnswer"]["properties"].update(ms={"type": "object", "properties": {"a": {}}}), "BoardAnswer.ms: can't write"),
    (lambda s: s["BoardAnswer"]["properties"].update(ms=False), "BoardAnswer.ms: can't write a type for False"),
    (lambda s: s.update(Any=s["Move"]) or s["Ask"]["properties"].update(mine=ref("Any"), base=True) or s["Ask"]["required"].append("mine"),
     "Python: type Any and typing's Any would both be Any"),
])
def test_what_it_cant_write_is_named(shapes, edit, says):
    edit(shapes["components"]["schemas"])
    with pytest.raises(ContractError) as caught:
        python.write(read("shapes", shapes))
    assert says in str(caught.value)


def case(word, **more):
    return {"type": "object", "required": ["do"], "properties": {"do": {"type": "string", "const": word}, **more}}


@pytest.mark.parametrize("edit, says", [
    (lambda s: s["Press"]["oneOf"].append(case("lock")), []),
    (lambda s: s["Ask"]["properties"]["runs"].update(default=5000), []),
    (lambda s: s["Kind"]["enum"].append("two_for_two"), []),
    (lambda s: s["BoardAnswer"]["properties"]["by_kind"]["properties"].update(two_for_two={"type": "number", "format": "double"}), []),
    (lambda s: s["Press"]["oneOf"].pop(1), ["Press no longer has clear"]),
    (lambda s: s["Press"]["oneOf"][0]["properties"].pop("slot"), ["PressPlace.slot is gone"]),
    (lambda s: s["Ask"]["properties"]["weights"].update(additionalProperties={"type": "string"}), ["Ask.weights was number, now text"]),
    (lambda s: s["Ask"]["properties"].update(weights={"type": "object"}), ["Ask.weights was a map of number, now row"]),
    (lambda s: s["Ask"]["properties"]["shares"]["additionalProperties"].update(type="number"),
     ["Ask.shares: an item may be null before, now an item is never null"]),
    (lambda s: s["BoardAnswer"]["properties"]["now"]["prefixItems"][1].update(type="string"),
     ["BoardAnswer.now, part 2 was number, now text"]),
    (lambda s: s["BoardAnswer"]["properties"]["now"].update(prefixItems=[{"type": "number"}] * 3, minItems=3, maxItems=3),
     ["BoardAnswer.now was a tuple of number, number, now a tuple of number, number, number"]),
    (lambda s: s["BoardAnswer"]["properties"]["now"].update(uniqueItems=True), ["BoardAnswer.now: its uniqueItems was not set, now True"]),
    (lambda s: s["BoardAnswer"]["properties"]["now"].update(items=False) or s["BoardAnswer"]["properties"]["now"].pop("maxItems"), []),
    (lambda s: s["BoardAnswer"]["properties"]["seats"].update(
        patternProperties={}, additionalProperties={"type": "array", "items": {"type": "integer"}}) or
        s["BoardAnswer"]["properties"]["seats"].pop("patternProperties"),
     ["BoardAnswer.seats was a map of a list of int by whole numbers, now a map of a list of int"]),
    (lambda s: s["BoardAnswer"]["properties"]["by_kind"]["properties"].pop("one_for_one"), ["BoardAnswer.by_kind: its keys was"]),
    (lambda s: s["BoardAnswer"]["properties"]["by_kind"].update(maxProperties=1), ["BoardAnswer.by_kind: its maxProperties was not set"]),
])
def test_what_an_older_build_can_take(shapes, edit, says):
    old = read("shapes", shapes)
    edit(shapes["components"]["schemas"])
    found = breaks(old, read("shapes", shapes), KEPT)
    assert len(found) == len(says) and all(s in line for s, line in zip(says, found)), found
