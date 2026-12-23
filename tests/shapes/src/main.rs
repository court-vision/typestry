//! One type of each shape a Rust service sends, as schemars writes it. Its output is a fixture:
//!
//!     cd tests/shapes && cargo run > shapes.json
//!
//! What a service takes is read off `Deserialize` and what it answers off `Serialize`, since a field with a
//! default may be left out of the one and is always there in the other.
use std::collections::{BTreeMap, BTreeSet, HashMap};

use chrono::{NaiveDate, NaiveDateTime};
use schemars::generate::SchemaSettings;
use schemars::{JsonSchema, SchemaGenerator};
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};

fn runs() -> usize {
    10_000
}
fn yes() -> bool {
    true
}
fn snake() -> String {
    "snake".into()
}

/// What a board is asked for.
#[derive(Serialize, Deserialize, JsonSchema)]
pub struct Ask {
    pub today: NaiveDate,
    /// The day it counts from; tomorrow when not given.
    #[serde(default)]
    pub from_day: Option<NaiveDate>,
    pub mine: Option<i64>,
    /// Points per stat.
    pub weights: BTreeMap<String, f64>,
    /// A matchup's calendar weeks.
    #[serde(default)]
    pub periods: BTreeMap<i64, Vec<i64>>,
    #[serde(default)]
    pub shares: HashMap<String, Option<f64>>,
    #[serde(default)]
    pub give: Vec<i64>,
    #[serde(default = "runs")]
    pub runs: usize,
    #[serde(default = "yes")]
    pub reseed: bool,
    #[serde(default = "snake")]
    pub order: String,
    #[serde(default)]
    pub seed: u64,
    #[serde(default)]
    pub status: Status,
    /// Slots and how many of each.
    pub slot_counts: Vec<(i64, i64)>,
    pub room: Option<Vec<(i64, Vec<i64>)>>,
    pub named: Vec<(String, i64)>,
    pub base: Option<[Base; 2]>,
    pub teams: BTreeSet<String>,
    /// As ESPN sent it.
    pub periods_raw: Option<Value>,
    pub timeline: Value,
    #[serde(default)]
    pub window: Window,
    pub presses: Vec<Press>,
    #[serde(rename = "move")]
    pub mv: Option<Move>,
}

#[derive(Serialize, Deserialize, JsonSchema)]
pub struct Base {
    pub total: f64,
}

/// A window of matchups.
#[derive(Default, Serialize, Deserialize, JsonSchema)]
pub struct Window {
    #[serde(default)]
    pub key: Option<String>,
}

/// A move named by ESPN ids.
#[derive(Serialize, Deserialize, JsonSchema)]
pub struct Move {
    pub add: i64,
}

/// Where a matchup stands.
#[derive(Default, Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "lowercase")]
pub enum Status {
    #[default]
    Current,
    /// Played out.
    Final,
    Upcoming,
}

/// Words with nothing said about them.
#[derive(PartialEq, Eq, PartialOrd, Ord, Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "snake_case")]
pub enum Kind {
    OneForOne,
    TwoForOne,
}

/// One word.
#[derive(Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "snake_case")]
pub enum Only {
    Points,
}

/// Something pressed on the desk.
#[derive(Serialize, Deserialize, JsonSchema)]
#[serde(tag = "do", rename_all = "snake_case")]
pub enum Press {
    /// Put a player in a slot.
    Place {
        player_id: i64,
        #[serde(default)]
        slot: Option<i64>,
    },
    Clear,
    /// A move made.
    Swap(Move),
}

/// A player, camelCase.
#[derive(Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "camelCase")]
pub struct Player {
    pub player_id: i64,
    pub injury_status: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub win_chance: Option<f64>,
    pub kind: Kind,
    pub only: Only,
    pub at: NaiveDateTime,
}

#[derive(Serialize, Deserialize, JsonSchema)]
pub struct Measure {
    pub you: Option<f64>,
    pub rank: Option<usize>,
}

/// What the board says.
#[derive(Serialize, JsonSchema)]
pub struct Board {
    pub players: Vec<Player>,
    #[serde(flatten)]
    pub measure: Measure,
    pub chances: Vec<Option<f64>>,
    pub now: (f64, f64),
    pub attempts: (Option<f64>, Option<f64>),
    pub seats: BTreeMap<i64, Vec<i64>>,
    pub status: Status,
    pub best: Option<Player>,
    pub best_status: Option<Status>,
    pub moves: BTreeMap<usize, BTreeMap<i64, Vec<Target>>>,
    pub names: Vec<&'static str>,
    /// Said only when it is so.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub waiting: bool,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    pub notes: Vec<String>,
    pub by_kind: BTreeMap<Kind, f64>,
    pub nights: BTreeMap<NaiveDate, f64>,
}

#[derive(Serialize, JsonSchema)]
#[serde(tag = "outcome", rename_all = "snake_case")]
pub enum Target {
    Open { slot: i64 },
    Taken { slot: i64, by: Option<i64> },
}

/// An answer with how long it took.
#[derive(Serialize, JsonSchema)]
#[schemars(rename = "{A}Answer")]
pub struct Timed<A> {
    #[serde(flatten)]
    pub answer: A,
    pub ms: f64,
}

fn generator(settings: SchemaSettings) -> SchemaGenerator {
    settings
        .with(|s| s.definitions_path = "/components/schemas".into())
        .into_generator()
}

fn main() {
    let mut takes = generator(SchemaSettings::draft2020_12().for_deserialize());
    let mut answers = generator(SchemaSettings::draft2020_12().for_serialize());
    let takes_ref = takes.subschema_for::<Ask>();
    let answers_ref = answers.subschema_for::<Timed<Board>>();
    let mut schemas = takes.take_definitions(true);
    for (name, schema) in answers.take_definitions(true) {
        if let Some(there) = schemas.get(&name) {
            assert_eq!(there, &schema, "{name} is two types");
        }
        schemas.insert(name, schema);
    }
    let body = |schema| json!({"content": {"application/json": {"schema": schema}}});
    let mut request = body(takes_ref);
    request["required"] = json!(true);
    let mut response = body(answers_ref);
    response["description"] = json!("OK");
    let document = json!({
        "openapi": "3.1.0",
        "info": {"title": "shapes service", "version": "1", "description": "One of every shape a Rust service sends."},
        "paths": {"/v1/board": {"post": {
            "operationId": "board",
            "description": "A board of players.",
            "requestBody": request,
            "responses": {"200": response},
        }}},
        "components": {"schemas": schemas},
    });
    println!("{}", serde_json::to_string_pretty(&document).unwrap());
}
