"""
A file of Rust that a program writes for itself: what is in it, what serde makes of a service's answers with it, and what
of it a crate's code uses.
"""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest
from conftest import DOCUMENT, body, maybe, ref
from test_browser import NUMBER, TEXT, event, message, tagged

from gen import __main__ as cli
from gen import fields, rust, uses
from gen.contract import ContractError, read
from gen.documents import Document
from gen.fields.rust import quoted, unquoted

CARGO = pytest.mark.skipif(not shutil.which("cargo"), reason="needs cargo")
WHOLE = {"type": "integer"}
WORDS = {"type": "string", "enum": ["on hold", "unknown"], "x-enum-descriptions": ["Until noon", "Nobody said"]}
TILL = {
    "openapi": "3.1.0",
    "info": {"title": "Acme till", "version": "1"},
    "paths": {
        "/orders": {
            "get": {"operationId": "orders", "description": "What is open", "responses": {"200": body(ref("Orders"))}},
            "post": {"operationId": "place_order", "requestBody": body(ref("Ask")), "responses": {"200": body(ref("Placed"))}}},
        "/orders/{order_id}/a/way/that/takes/more/than/a/line/has/room/for": {
            "delete": {"operationId": "drop_order", "deprecated": True, "responses": {"204": {"description": "Gone"}}}},
        "/watch": {"post": {"operationId": "watch", "responses": {"200": {"content": {"text/event-stream": {"itemSchema": {
            "oneOf": [event(ref("Order"), "changed"), event(TEXT, "said")]}}}}}}},
        "/elsewhere": {"get": {"operationId": "elsewhere", "responses": {"200": body(ref("Elsewhere"))}}},
    },
    "components": {"schemas": {
        "Orders": message("orders", orders={"type": "array", "items": ref("Order")}, by={"type": "object", "additionalProperties": WHOLE}),
        "Order": message("id", "state", "where", "part", "nbaId", "fg%",
                         id={"type": "integer", "description": "Its number"}, state=ref("State"), where=TEXT, nbaId=maybe(WHOLE),
                         part=tagged("Table", "Chart"), before=ref("Order"), note={"anyOf": [NUMBER, TEXT]}, rounds={"type": "integer", "default": 3},
                         at={"type": "string", "format": "date-time"}, late={"type": "boolean", "default": False}, **{"fg%": NUMBER}),
        "State": WORDS,
        "Table": message("rows", "type", rows={"type": "array", "items": TEXT}, type={"const": "table", "type": "string"}),
        "Chart": message("type", type={"const": "chart", "type": "string"}, title=TEXT),
        "Ask": message("state", "what", state=ref("State"), what=tagged("Table", "Chart"), note=maybe(TEXT), many={"type": "integer", "default": 1}),
        "Placed": {**message("id", id=WHOLE), "x-message": "desk/CancelPickup", "x-without": ["quiet"], "additionalProperties": True,
                   "description": "What came of it"},
        "Elsewhere": message("nothing", nothing=TEXT),
    }},
}
ANSWER = {"type": "object", "x-message": "desk/Answer", "x-without": ["due_at"]}
TILL["components"]["schemas"]["Orders"]["properties"]["answer"] = maybe(ANSWER)
HAS = ["orders", "place_order", "drop_order", "watch"]


@pytest.fixture
def till(tmp_path, table):
    """`python -m gen types`, for the till's document, in a registry with the desk's."""
    table("till", Document({"tool": "rust"}, kept=False, why="Asked and answered at once."))
    table("desk", Document({"tool": "rust"}, kept=True, why="Restate journals it."))
    return rust.drop_in(read("till", json.loads(json.dumps(TILL))).only(HAS), {"desk": read("desk", DOCUMENT)})


def test_what_is_in_it(till):
    assert till.startswith("// Generated from till's contract by typestry (python -m gen types). Do not edit.\n#![allow(")
    assert "Elsewhere" not in till and "HTTPValidationError" not in till
    for part in (
        '/// What is open.\npub const ORDERS: (&str, &str) = ("GET", "/orders");\n',
        '/// Deprecated: it is going away.\npub const DROP_ORDER: (&str, &str) = (\n    "DELETE",\n    "/orders/{order_id}/a/way/',
        '    #[serde(rename = "changed")]\n    Changed(Order),\n    #[serde(rename = "said")]\n    Said(String),\n',
        "#[derive(Debug, Clone, Default, PartialEq)]\npub struct Order {\n    /// Its number.\n    pub id: i64,\n",
        "    pub nba_id: Option<i64>,\n", "    pub r#where: String,\n", "    pub before: Option<Box<Order>>,\n",
        "    pub fg_: f64,\n", "    /// Left out, it reads as 3.\n    pub rounds: Option<i64>,\n", "    pub late: bool,\n",
        "    pub part: OrderPart,\n", "    pub note: Option<serde_json::Value>,\n", "    pub answer: Option<desk::Answer>,\n",
        "    pub by: Option<std::collections::BTreeMap<String, i64>>,\n",
        '    /// Until noon.\n    #[serde(rename = "on hold")]\n    OnHold,\n    /// Nobody said.\n    #[serde(rename = "unknown")]\n    Unknown,\n'
        # The contract has an unknown of its own.
        "    /// What this build doesn't know, or nothing.\n    #[default]\n    #[serde(other)]\n    Unrecognized,\n",
        # Read by the fields' own names, where they aren't Rust's.
        "}\nreads! { Orders { orders, by, answer } }\n",
        '}\nreads! { Order {\n    id, state, r#where = "where", nba_id = "nbaId", part, before, note, rounds, at, late,\n    fg_ = "fg%"\n} }\n',
        # Sent: nothing is filled in unseen, and what may be left out is when it is None.
        "PartialEq, serde::Serialize)]\npub struct Ask {\n    pub state: State,\n    pub what: OrderPart,\n",
        '    #[serde(skip_serializing_if = "Option::is_none")]\n    pub note: Option<String>,\n',
        # One of several cases doesn't have the field that says which it is.
        "pub struct Chart {\n    #[serde(skip_serializing_if = \"Option::is_none\")]\n    pub title: Option<String>,\n}\n",
        # Another contract's: its fields beside one's own, or a type of its own.
        "/// What came of it.\n#[derive(", "pub struct Placed {\n    // desk/CancelPickup's.\n",
        "    pub add_player_id: Option<desk::EspnPlayerId>,\n    // Its own.\n    pub id: i64,\n}\n", "pub mod desk {\n",
        "        pub why: Option<Box<Answer>>,\n    }\n",
    ):
        assert part in till, part
    assert "quiet" not in till and till.count("pub due_at") == 1        # an answer in an answer has its own


def test_it_is_asked_for_with_a_file_that_ends_in_rs(tmp_path, table, capsys, monkeypatch):
    table("site-api", Document({"tool": "rust", "site": "typescript"}, kept=False, why="Asked and answered at once."))
    alone = json.loads(json.dumps(TILL))
    del alone["components"]["schemas"]["Placed"]["x-message"], alone["components"]["schemas"]["Placed"]["x-without"], alone["components"]["schemas"]["Orders"]["properties"]["answer"]
    (tmp_path / "till.json").write_text(json.dumps(alone))
    ask = ["types", str(tmp_path / "till.json"), "--service", "site-api", "--to", str(tmp_path / "api.rs")]
    assert cli.main([*ask, "--only", "orders", "Elsewhere"]) == 0
    text = (tmp_path / "api.rs").read_text()
    assert "pub const ORDERS" in text and "pub struct Elsewhere {" in text and "WATCH" not in text and "Ask" not in text
    assert cli.main([*ask, "--only", "orders", "nowhere", "Nobody"]) == 1 and "site-api has no route or type called Nobody, nowhere" in capsys.readouterr().err
    with pytest.raises(SystemExit):
        cli.main([*ask, "--calls", "calls.ts", "--caller", "x"])
    (tmp_path / "till.json").write_text(json.dumps(TILL))
    table("desk", Document({"tool": "rust"}, kept=True, why="Restate journals it."))
    monkeypatch.setattr(cli, "ROOT", tmp_path)      # a registry with no contract in it yet
    assert cli.main(ask) == 1 and "the desk contract here has no Answer" in capsys.readouterr().err
    table("site-api", Document({"site": "typescript"}, kept=False, why="Asked and answered at once."))
    assert cli.main(ask) == 1 and "site-api has no readers in Rust" in capsys.readouterr().err


@pytest.mark.parametrize("edit, says", [
    (lambda s: s["State"]["enum"].__setitem__(0, "2 a.m."), "State's '2 a.m.' is no name for a variant"),
    (lambda s: s["State"].update({"enum": ["on hold", "on-hold"]}), "on hold would both be OnHold"),
    (lambda s: s["State"].update({"enum": ["unknown", "unrecognized"]}), "what a build doesn't know and unrecognized would both be Unrecognized"),
    (lambda s: s["Order"]["properties"].update(nba_id=WHOLE), "would both be nba_id"),
    (lambda s: s["Ask"]["properties"].update(why=ref("Table")), "Table is a case of a choice by its type, and is met by itself too"),
    (lambda s: s["Order"]["properties"].update({"$": WHOLE}), "'$' is no name for a field"),
    (lambda s: s["Order"]["properties"].update({"": WHOLE}), "'' is no name for a field"),
    (lambda s: s.update(Option=message(id=WHOLE)) or s["Order"]["properties"].update(pick=ref("Option")),
     "the till contract's Option would stand for Rust's own"),
    (lambda s: s["Ask"]["properties"].update(call={"type": "object", "x-message": "desk/CancelPickup"}, last={
        "type": "object", "x-message": "desk/CancelPickup", "x-without": ["quiet"]}), "CancelPickup is sent without quiet by one call"),
])
def test_what_it_cant_write_is_named(edit, says):
    document = json.loads(json.dumps(TILL))
    edit(document["components"]["schemas"])
    with pytest.raises(ContractError) as caught:
        rust.drop_in(read("till", document).only(HAS), {"desk": read("desk", DOCUMENT)})
    assert says in str(caught.value)


def test_a_name_that_rust_has_for_itself(table):
    document = json.loads(json.dumps(TILL))
    events = document["paths"]["/watch"]["post"]["responses"]["200"]["content"]["text/event-stream"]["itemSchema"]["oneOf"]
    events.append(event(TEXT, "self"))
    assert '    #[serde(rename = "self")]\n    Self_(String),\n' in rust.drop_in(read("till", document).only(["watch"]), {})
    events.append(event(TEXT, "2 a.m."))
    with pytest.raises(ContractError, match="WatchEvent's '2 a.m.' is no name for a variant"):
        rust.drop_in(read("till", document).only(["watch"]), {})
    table("type", Document({"tool": "rust"}, kept=False, why="Asked and answered at once."))
    document["components"]["schemas"]["Orders"]["properties"]["answer"]["anyOf"][0] = {"type": "object", "x-message": "type/Answer"}
    with pytest.raises(ContractError, match="no module may be called type"):
        rust.drop_in(read("till", document).only(["orders"]), {"type": read("type", DOCUMENT)})


def test_what_is_only_in_a_field_that_is_left_out(till):
    """Its type isn't there, until somewhere has the field after all."""
    document, desk = json.loads(json.dumps(TILL)), json.loads(json.dumps(DOCUMENT))
    desk["components"]["schemas"]["Answer"]["properties"].update(due_at=ref("Due"), why={"type": "string"})
    desk["components"]["schemas"]["Due"] = {"type": "string", "enum": ["2 a.m."]}
    one = rust.drop_in(read("till", document).only(["orders"]), {"desk": read("desk", desk)})
    assert "pub outcome: Outcome," in one and "Due" not in one
    desk["components"]["schemas"]["Due"]["enum"] = ["noon"]
    document["components"]["schemas"]["Ask"]["properties"]["seen"] = {"type": "object", "x-message": "desk/Answer"}
    with pytest.raises(ContractError, match="Answer is sent without due_at"):
        rust.drop_in(read("till", document).only(HAS), {"desk": read("desk", desk)})
    document["components"]["schemas"]["Orders"]["properties"]["whole"] = {"type": "object", "x-message": "desk/Answer"}
    both = rust.drop_in(read("till", document).only(["orders"]), {"desk": read("desk", desk)})
    assert "pub due_at: Option<Due>," in both and "pub enum Due {" in both


def test_a_type_that_only_a_path_has():
    document = json.loads(json.dumps(TILL))
    document["components"]["schemas"]["OrderId"] = WHOLE
    drop = document["paths"]["/orders/{order_id}/a/way/that/takes/more/than/a/line/has/room/for"]["delete"]
    drop["parameters"] = [{"name": "order_id", "in": "path", "required": True, "schema": ref("OrderId")}]
    assert list(read("till", document).only(["drop_order"]).types) == ["OrderId"]


@pytest.fixture(scope="session")
def built(tmp_path_factory):
    """Where cargo keeps what it built, for each of these tests."""
    return tmp_path_factory.mktemp("target")


def crate(root: Path, **sources: str) -> Path:
    for name, text in {"Cargo.toml": '[package]\nname = "till-tool"\nversion = "0.1.0"\nedition = "2021"\n\n[dependencies]\n'
                                     'serde = { version = "1", features = ["derive"] }\nserde_json = "1"\n', **sources}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text)
    return root


@CARGO
def test_what_serde_makes_of_it(till, tmp_path, built):
    order = {"id": 5, "state": "on hold", "where": "here", "nbaId": 7, "fg%": 0.5, "part": {"type": "table", "rows": ["a"]}, "new": [1]}
    root = crate(tmp_path / "tool", **{"src/api.rs": till, "src/main.rs": '''
mod api;
use api::{desk, Ask, Chart, Order, OrderPart, Orders, Placed, State, WatchEvent};
use serde_json::{from_str, json, to_string};

fn main() {
    let told: Orders = from_str(r##"''' + json.dumps({"orders": [order, {}, {**order, "state": "sold", "part": {"type": "map"}, "before": order}],
                                                       "answer": {"outcome": "cancelled", "why": {"days": ["2026-12-25"]}}}) + '''"##).unwrap();
    let first = &told.orders[0];
    assert_eq!((first.id, first.state, first.nba_id, first.fg_), (5, State::OnHold, Some(7), 0.5));
    let OrderPart::Table(table) = &first.part else { panic!() };
    assert_eq!(table.rows, ["a"]);
    assert_eq!(told.orders[1], Order::default());
    assert_eq!((told.orders[2].state, &told.orders[2].part), (State::Unrecognized, &OrderPart::Unknown));
    assert_eq!(told.orders[2].before.as_deref(), Some(first));
    let answer = told.answer.unwrap();
    assert_eq!((answer.outcome, answer.why.unwrap().days.len()), (desk::Outcome::Cancelled, 1));
    let placed: Placed = from_str(r#"{"id": 1, "team_id": 2}"#).unwrap();
    assert_eq!((placed.id, placed.team_id, placed.add_player_id), (1, 2, None));

    let event = |what: serde_json::Value| from_str::<WatchEvent>(&what.to_string()).unwrap();
    assert!(matches!(event(json!({"event": "changed", "data": {"id": 9}})), WatchEvent::Changed(Order { id: 9, .. })));
    assert_eq!(event(json!({"event": "said", "data": "so"})), WatchEvent::Said("so".into()));
    let new = json!({"event": "new", "data": {"x": 1}});
    assert_eq!(event(new.clone()), WatchEvent::Unknown(new));

    let ask = Ask { state: State::OnHold, what: OrderPart::Chart(Chart { title: Some("t".into()) }), note: None, many: Some(2) };
    assert_eq!(to_string(&ask).unwrap(), r#"{"state":"on hold","what":{"type":"chart","title":"t"},"many":2}"#);
    assert_eq!((to_string(&State::Unknown).unwrap(), from_str::<State>(r#""unknown""#).unwrap()), (r#""unknown""#.into(), State::Unknown));
    assert_eq!(api::PLACE_ORDER, ("POST", "/orders"));
}
'''})
    done = subprocess.run(["cargo", "run", "-q"], cwd=root, env={**os.environ, "CARGO_TARGET_DIR": str(built)}, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    if shutil.which("rustfmt"):
        done = subprocess.run(["rustfmt", "--check", "--edition", "2021", "src/api.rs"], cwd=root, capture_output=True, text=True)
        assert done.returncode == 0, done.stdout


USED = {
    "till/Cargo.toml": """[package]
name = "till-tool"
version = "0.1.0"
edition = "2021"

[features]
more = []

[dependencies]
serde = { version = "1", features = ["derive"] }
serde_json = "1"
""",
    "till/src/lib.rs": """
#![deny(warnings)]
#![allow(dead_code)]
pub mod api;
mod mine;
#[cfg(feature = "more")]
mod more;
mod shown;
""",
    "till/src/mine.rs": """
// api::Placed is a word here
pub struct Mine { pub rounds: i64 }
pub use crate::api::{desk::Answer as Told, Order, State};
pub fn rounds(mine: Mine) -> i64 { mine.rounds }
""",
    "till/src/more.rs": """
use crate::api::{self, desk};
pub fn why(placed: &api::Placed) -> (i64, i64) { (placed.id, placed.team_id) }
pub fn outcome(told: &desk::Outcome) -> bool { matches!(told, desk::Outcome::Cancelled) }
""",
    "till/src/shown.rs": """
use super::{api::{Orders, OrderPart, ORDERS}, mine::*};
pub fn shown(all: &Orders) -> Option<String> {
    let Orders { orders, .. } = all;
    let first: &Order = orders.first()?;
    if let OrderPart::Table(table) = &first.part { return table.rows.first().cloned(); }
    Some(format!("{} {} {:?}", ORDERS.1, first.nba_id?, all.answer.as_ref().map(|told: &Told| told.days.len())))
}
pub fn asks() -> crate::api::Ask {
    let note = None;
    crate::api::Ask { state: State::OnHold, what: OrderPart::Chart(Default::default()), note, many: None }
}
#[cfg(test)]
mod tests {
    #[test]
    fn late() { assert!(!super::Order::default().late); }
}
""",
    "other/Cargo.toml": '[package]\nname = "other"\nversion = "0.1.0"\n',
    "other/src/lib.rs": "pub mod api { pub struct Order; }\npub use api::Order;\n",
}


@pytest.fixture
def report(till, tmp_path, monkeypatch):
    """What a repo's CI says it uses, from its files."""
    monkeypatch.chdir(tmp_path)

    def one(files, **how):
        root = crate(tmp_path / "repo", **{"till/src/api.rs": till, "Cargo.toml": '[workspace]\nmembers = ["till", "other"]\n', **files})
        subprocess.run(["git", "init", "-q", root], check=True)
        return uses.uses("tool", root, **how)
    return one


NAMED = {"till": ["Ask", "GET /orders", "Order", "Orders", "Placed", "State"], "desk": ["Answer", "Outcome"]}


def test_which_names_a_crate_uses(report):
    found = report(USED, inside=False)
    assert [p["name"] for p in found["programs"]] == ["till"] and found["searched"] == []
    assert {r["document"]: r["names"] for r in found["programs"][0]["reads"]} == NAMED
    assert {r["pinned"] for r in found["programs"][0]["reads"]} == {None}


@CARGO
def test_which_fields_a_crate_uses(report):
    found = report(USED)
    assert found["searched"] == ["desk", "till"]
    assert {r["document"]: (r["names"], r["fields"]) for r in found["programs"][0]["reads"]} == {
        "till": ([*NAMED["till"], "Table"], {
            "Ask": {"sent": ["many", "note", "state", "what"]}, "Order": {"read": ["nbaId", "part"]}, "Orders": {"read": ["answer", "orders"]},
            "Placed": {"read": ["id"]}, "Table": {"read": ["rows"], "sent": ["rows"]}}),
        "desk": (["Answer", "CancelPickup", "Outcome"], {"Answer": {"read": ["days"]}, "CancelPickup": {"read": ["team_id"]}})}


def test_two_crates_whose_folders_have_one_name(report, till):
    """One here and one a folder further in: each says what it uses itself."""
    main = {"Cargo.toml": '[workspace]\nmembers = ["till", "old/till"]\n', "till/src/lib.rs": "pub mod api;\npub use api::ORDERS;\n"}
    found = report({**main, **{f"old/{name}": text for name, text in USED.items() if name.startswith("till/")}, "old/till/src/api.rs": till,
                    "till/Cargo.toml": USED["till/Cargo.toml"]}, inside=False)
    assert {p["name"]: {r["document"]: r["names"] for r in p["reads"]} for p in found["programs"]} == {
        "old/till": NAMED, "till": {"till": ["GET /orders"]}}


def test_two_crates_that_would_have_the_readers_name(report, till):
    main = {"Cargo.toml": USED["till/Cargo.toml"], "src/api.rs": till, "src/lib.rs": "pub mod api;\npub use api::ORDERS;\n",
            "tool/Cargo.toml": USED["till/Cargo.toml"], "tool/src/api.rs": till, "tool/src/lib.rs": "pub mod api;\npub use api::Order;\n"}
    # A crate with an api of its own, which is none of the one's around it.
    other = {name: text for name, text in USED.items() if name.startswith("other/")}
    found = report({**main, **other}, inside=False)
    assert {p["name"]: [r["names"] for r in p["reads"]] for p in found["programs"] if p["name"] != "till"} == {
        "./tool": [["Order"]], "tool": [["GET /orders"]]}


def test_what_only_looks_like_code(report):
    odd = '''
use crate::api::Order;
pub fn odd<'a>(order: &'a Order, by: &'a char) -> &'static str {
    let _ = ("please use {order} instead;", '"', '\\'', r#"use "api::Placed";"#, "and
        use {api::State};");
    /* use crate::api::Ask; */ crate::api::ORDERS.1
}
'''
    found = report({**USED, "till/src/mine.rs": odd, "till/src/more.rs": "", "till/src/shown.rs": ""}, inside=False)
    assert [r["names"] for r in found["programs"][0]["reads"]] == [["GET /orders", "Order"]]


def test_a_file_of_its_own_is_from_no_commit(report):
    """Another language's package in the same repo pins one, which says nothing of this."""
    found = report({**USED, "package.json": f'{{"dependencies": {{"contracts": "https://{uses.REPO}/archive/{"a" * 40}.tar.gz"}}}}'}, inside=False)
    assert uses.pin(Path("repo")) == "a" * 40 and {r["pinned"] for r in found["programs"][0]["reads"]} == {None}


@CARGO
def test_it_is_built_with_the_flags_of_the_reader(report, till, tmp_path, monkeypatch):
    """Those of its repo, and of whoever runs it. And a file that is a link stays as it is."""
    elsewhere = tmp_path / "api.rs"
    elsewhere.write_text(till)
    files = {**USED, "till/src/lib.rs": USED["till/src/lib.rs"].replace("allow(", "allow(unexpected_cfgs, "),
             ".cargo/config.toml": '[build]\nrustflags = ["--cfg", "till"]\n',
             "till/src/mine.rs": USED["till/src/mine.rs"] + "#[cfg(till)]\npub fn at(order: &Order) -> bool { order.at.is_some() }\n"
                                                            "#[cfg(ours)]\npub fn late(order: &Order) -> bool { order.late }\n"}
    root = crate(tmp_path / "repo", **{"till/src/api.rs": ""})
    (root / "till/src/api.rs").unlink()
    (root / "till/src/api.rs").symlink_to(elsewhere)

    def read_of_an_order():
        found = report(files)
        return next(r["fields"]["Order"]["read"] for r in found["programs"][0]["reads"] if r["document"] == "till")
    assert read_of_an_order() == ["at", "nbaId", "part"]
    monkeypatch.setenv("CARGO_ENCODED_RUSTFLAGS", "\x1f".join(("--cfg", "ours", "-Adeprecated")))
    assert read_of_an_order() == ["late", "nbaId", "part"]
    assert (root / "till/src/api.rs").is_symlink() and elsewhere.read_text() == till


@CARGO
def test_a_crate_that_does_not_build(report, capsys):
    found = report({**USED, "till/src/mine.rs": "pub use crate::api::{Order, State, Nothing};\n"})
    assert found["searched"] == [] and "cargo said: " in (out := capsys.readouterr().out) and "Nothing" in out


def test_a_mark_says_what_it_is_on(till):
    text, names = fields.marked(till, "till")
    assert names["ORDERS"] == ("till", "GET /orders") and names["DROP_ORDER"][1].startswith("DELETE /orders/{order_id}/a/way")
    assert names["desk::Answer"] == ("desk", "Answer") and "OrderPart" not in names and "WatchEvent" not in names
    assert 'sent till/Ask.note")]\n    pub note: ' in text and 'read till/Order.fg%")]\n    pub fg_: ' in text
    assert 'read desk/CancelPickup.team_id")]\n    pub team_id: ' in text and 'read till/Placed.id")]\n    pub id: ' in text


def test_a_name_with_what_a_literal_has_to_say_otherwise():
    for name in ("plain", 'a "word"', "back\\slash", "line\nbreak", "é", "u{41}", "\\u{41}"):
        assert unquoted(quoted(name)) == name
    document = json.loads(json.dumps(TILL))
    document["components"]["schemas"]["Elsewhere"] = message(**{"line\nbreak": TEXT, 'a "word"': TEXT})
    text = rust.drop_in(read("till", document).only(["elsewhere"]), {})
    assert 'Elsewhere { line_break = "line\\u{a}break", a__word_ = "a \\"word\\"" }' in text
    marked = fields.marked(text, "till")[0]
    assert 'read till/Elsewhere.line\\u{a}break")]' in marked and 'read till/Elsewhere.a \\"word\\"")]' in marked
