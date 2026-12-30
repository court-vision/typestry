"""
Which fields a reader's code reads and fills in, for each language: a small repo with each way to name a field, and next
to them the ones that only look like it.
"""

import ast
import json
import shutil
import subprocess
from dataclasses import replace
from pathlib import Path

import pytest

from gen import golang, python, typescript
from gen.contract import Message, read
from gen.fields import Module, go
from gen.fields import python as in_python
from gen.fields.python import written
from gen.fields import typescript as in_typescript

REPO = Path(__file__).resolve().parent.parent
WEEK = {
    "openapi": "3.1.0", "info": {"title": "weeks", "version": "1"},
    "paths": {
        "/weeks/{week_id}": {
            "get": {"operationId": "week", "responses": {"200": {"content": {"application/json": {"schema": {"$ref": "#/components/schemas/Week"}}}}}},
            "put": {"operationId": "save_week", "responses": {"200": {"content": {"application/json": {"schema": {"$ref": "#/components/schemas/Week"}}}}},
                    "requestBody": {"required": True, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Ask"}}}}}},
        "/weeks/now": {"get": {"operationId": "now", "responses": {"200": {"content": {"application/json": {"schema": {"$ref": "#/components/schemas/Week"}}}}}}},
        **{f"/{what}": {how: {"operationId": f"{how}_{what}", "responses": {"200": {"content": {"application/json": {"schema": {"$ref": "#/components/schemas/Day"}}}}}}
                        for how in ("get", "post")} for what in ("days", "teams", "seats", "notes")},
    },
    "components": {"schemas": {
        "Week": {"type": "object", "required": ["days", "score", "ends", "label", "unread"], "properties": {
            "days": {"type": "array", "items": {"$ref": "#/components/schemas/Day"}},
            "score": {"$ref": "#/components/schemas/Score"},
            "ends": {"type": "string"}, "label": {"type": "string"}, "unread": {"type": "string"}, "note": {"type": "string"}}},
        "Day": {"type": "object", "required": ["date", "games", "unread"], "properties": {
            "date": {"type": "string"}, "games": {"type": "integer"}, "unread": {"type": "string"}}},
        "Score": {"type": "object", "required": ["you", "them", "unread"], "properties": {
            "you": {"type": "number"}, "them": {"type": "number"}, "unread": {"type": "string"}}},
        "Ask": {"type": "object", "required": ["team", "days"], "properties": {
            "team": {"type": "integer"}, "days": {"type": "array", "items": {"$ref": "#/components/schemas/Day"}}, "why": {"type": "string"}}},
    }},
}

APP = {"compilerOptions": {"strict": True, "target": "es2022", "module": "esnext", "moduleResolution": "bundler"}, "include": ["src"]}


@pytest.fixture
def repo(tmp_path):
    def one(files):
        for name, text in files.items():
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text(text)
        return tmp_path
    return one


def plain(found):
    return {message: {how: sorted(names) for how, names in hows.items() if names} for message, hows in found.items() if any(hows.values())}


def test_python(repo):
    contract = read("weeks", WEEK)
    root = repo({
        "app/reads.py": '''
from typing import Literal, Optional, TypedDict
from contracts import weeks


class Mine(TypedDict):
    unread: str          # a word of its own


class Asked(TypedDict):
    why: str


class Told(Asked): ...


def reads(week: weeks.Week, mine: Mine, score: Optional[weeks.Score]) -> object:
    print(mine["unread"], {"unread": 1}["unread"], "é", week["ends"])
    for day in week["days"]:
        print(day.get("games", 0))
    for side in ("you", "them"):
        print(score[side] if score else None)
    if "note" in week:
        return week
    return f"{[d['date'] for d in week['days']]}"


class Column:
    key: Literal["ask", "why"] = "why"

    def of(self, ask: weeks.Ask) -> object:
        return ask.get(self.key)


def writes(day: weeks.Day, score: weeks.Score, field: Literal["unread"]) -> None:
    day["games"] += 1
    score.setdefault("you", 0)
    score[field] = ""
''',
        "app/sends.py": '''
from contracts import weeks
from .reads import Told, reads


def ask(told: Told, day: weeks.Day) -> weeks.Ask:
    body: weeks.Ask = {**told, "team": 1, "days": [day]}
    body["days"] = []
    return body


def untyped(answer, week: weeks.Week):
    return answer["unread"], Label(**week)


class Label:
    label: str

    def __init__(self, label: str, **others: object) -> None: ...
''',
        "app/__init__.py": "",
    })
    found = in_python(root, sorted(root.rglob("*.py")), {"weeks": Module(python.write(contract), {m.name: set(m.fields) for m in contract.all(Message)})})
    assert plain(found["weeks"]) == {
        "Week": {"read": ["days", "ends", "label", "note"]}, "Day": {"read": ["date", "games"], "sent": ["games"]},
        "Score": {"read": ["them", "you"], "sent": ["unread", "you"]}, "Ask": {"read": ["why"], "sent": ["days", "team", "why"]}}


def test_a_class_and_what_it_builds_on():
    assert written([ast.parse("""
class Far(BaseModel):
    a: int

class Near(Far, Generic[T]):
    b: int

class Theirs(library.Thing):
    c: int
""")]) == {"Far": {"a"}, "Near": {"a", "b"}, "Theirs": None}


def test_python_with_something_not_installed(repo):
    root = repo({"a.py": "import nowhere_at_all\n"})
    with pytest.raises(RuntimeError, match="nowhere_at_all"):
        in_python(root, [root / "a.py"], {})


@pytest.mark.skipif(not shutil.which("go"), reason="needs Go")
def test_go(repo):
    root = repo({
        "go.mod": "module app\n\ngo 1.24\n\nrequire example.com/registry/go v0.0.0\n\nreplace example.com/registry/go => ./registry\n",
        "registry/go.mod": "module example.com/registry/go\n\ngo 1.24\n",
        "registry/weeks/weeks.go": golang.write(read("weeks", WEEK)),
        "internal/a/a.go": '''package a

import "example.com/registry/go/weeks"

type mine struct{ Unread string }

type wider struct {
	weeks.Score
	more int
}

func Reads(w *weeks.Week, m mine, all wider) any {
	for _, day := range w.Days {
		if day.Games > 0 {
			return day.Date
		}
	}
	return []any{m.Unread, w.Score.You, all.Them, all.more}
}
''',
        "internal/b/b.go": '''package b

import "example.com/registry/go/weeks"

func Sends() weeks.Ask {
	ask := weeks.Ask{Team: 1}
	ask.Days = []weeks.Day{{"2026-12-23", 3, ""}}
	return ask
}

type ours = weeks.Score

func Changes(day *weeks.Day, score *ours, scan func(any)) {
	day.Games++
	score.You += 1
	score.Them = 2
	scan(&score.Unread)
}
''',
        "internal/b/b_test.go": '''package b

import "testing"

func TestSends(t *testing.T) { _ = Sends().Why }
''',
    })
    found = go(root, "example.com/registry/go")
    assert plain(found["app/internal/a"]["weeks"]) == {
        "Week": {"read": ["days", "score"]}, "Day": {"read": ["date", "games"]}, "Score": {"read": ["them", "you"]}}
    assert plain(found["app/internal/b"]["weeks"]) == {
        "Ask": {"sent": ["days", "team"]}, "Day": {"read": ["games"], "sent": ["date", "games", "unread"]},
        "Score": {"read": ["unread", "you"], "sent": ["them", "unread", "you"]}}


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
@pytest.mark.parametrize("projects", [
    {"tsconfig.json": APP}, {"tsconfig.json": {"files": [], "references": [{"path": "./tsconfig.app.json"}]}, "tsconfig.app.json": APP}])
def test_typescript(repo, projects):
    root = repo({
        "package.json": "{}", **{name: json.dumps(said) for name, said in projects.items()},
        "src/api.ts": typescript.drop_in(read("weeks", WEEK)),
        "src/lib.ts": '''
import type { components, Week, Day, Ask, Score } from "./api";

type S = components["schemas"];
interface Mine { unread: string }
interface Card { label: string; score: { you: number } }

export const API = (process.env.API || "https://api.example.com") + "/weeks";
declare const process: { env: Record<string, string | undefined> };
declare function ask<T>(url: string, more?: { method?: string; body?: unknown }): Promise<T>;

export function reads(week: Week, mine: Mine): unknown {
  const { ends, days: [first] } = week;
  const side: "them" = "them";
  if ("note" in week) return mine.unread;
  return [ends, first?.date, week.days.map(({ games }) => games), week.score[side]];
}
export const card = (week: S["Week"]): Card => week;
export function sends(day: Day): Ask {
  const body: Ask = { team: 1, days: [day] };
  body.why = "because";
  return body;
}
export const one = (id: number) => ask<Week>(`${API}/${id}?full=1`);
export const save = (id: number, body: Ask) => ask<Week>(`${API}/${id}`, { method: "PUT", body });

const HOST = "https://api.example.com";
const making = { method: "POST" } as const;
declare function send(url: string, body: unknown): Promise<void>;
export const listed = () => ask<Day>(`${HOST}/seats`);
export const make = (body: Ask) => ask(`${HOST}/teams`, { ...making, body });
export const noted = (body: Ask) => send(`${HOST}/notes`, body);      // which doesn't say how, so either
export function changes(day: Day, score: Score) {
  day.games++;
  score.you += 1;
  score["them"] = 2;
}
export const elsewhere = () => ask(`https://example.com/days/of/our/lives`);
''',
        "src/lib.test.ts": 'import type { Week } from "./api";\nexport const f = (w: Week) => w.unread;\n',
    })
    (root / "node_modules").symlink_to(REPO / "node_modules")
    found = in_typescript(root, [root / "src" / "api.ts"])[root / "src" / "api.ts"]
    assert plain(found["fields"]) == {
        "Week": {"read": ["days", "ends", "label", "note", "score"]}, "Day": {"read": ["date", "games"], "sent": ["games"]},
        "Score": {"read": ["them", "you"], "sent": ["them", "you"]}, "Ask": {"sent": ["days", "team", "why"]}}
    assert found["calls"] == ["GET /notes", "GET /seats", "GET /weeks/{week_id}", "POST /notes", "POST /teams", "PUT /weeks/{week_id}"]


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
@pytest.mark.parametrize("workspaces", [["packages/*", "phone"], {"packages": ["packages/*", "phone"]}])
def test_typescript_in_packages_of_its_own(repo, workspaces):
    """A page's app for a phone, which its own tsconfig leaves out: what only the app reads is read too."""
    options = {**APP["compilerOptions"], "allowImportingTsExtensions": True, "noEmit": True}
    root = repo({
        "package.json": json.dumps({"workspaces": workspaces}),
        "tsconfig.json": json.dumps({"compilerOptions": options, "exclude": ["phone"]}),
        "packages/shared/src/api.ts": typescript.drop_in(read("weeks", WEEK)),
        "src/page.ts": 'import type { Week } from "../packages/shared/src/api";\nexport const page = (week: Week) => week.label;\n',
        "phone/tsconfig.json": json.dumps({"compilerOptions": {**options, "paths": {"@page/shared/*": ["../packages/shared/src/*"]}}}),
        "phone/src/app.ts": 'import type { Week } from "@page/shared/api";\nexport const app = (week: Week) => [week.ends, fetch("/weeks/now")];\n',
        "phone/e2e/server.ts": 'import type { Week } from "@page/shared/api";\nexport const said = (week: Week) => week.unread;\n',
        "phone/node_modules/other/tsconfig.json": '{ "extends": "nowhere" }',
    })
    (root / "node_modules").symlink_to(REPO / "node_modules")
    api = root / "packages" / "shared" / "src" / "api.ts"
    found = in_typescript(root, [api])[api]
    assert plain(found["fields"]) == {"Week": {"read": ["ends", "label"]}} and found["calls"] == ["GET /weeks/now"]


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
def test_typescript_in_a_package_that_is_linked(repo):
    """A package that the page has only from node_modules, as an installer links it there, is the page's own code. What was
    installed for good isn't, though it reads a field."""
    more = {"compilerOptions": {**APP["compilerOptions"], "skipLibCheck": True}, "include": ["src"]}
    root = repo({
        "package.json": "{}", "tsconfig.json": json.dumps(more),
        "packages/shared/package.json": json.dumps({"name": "@page/shared", "exports": {"./*": "./src/*.ts"}}),
        "packages/shared/src/api.ts": typescript.drop_in(read("weeks", WEEK)),
        "packages/shared/src/said.ts": 'import type { Week } from "./api";\nexport const said = (week: Week) => week.label;\n',
        "node_modules/bought/index.ts": 'import type { Week } from "@page/shared/api";\nexport const bought = (week: Week) => week.unread;\n',
        "src/page.ts": 'import { said } from "@page/shared/said";\nimport { bought } from "bought";\nexport const page = [said, bought];\n',
    })
    (root / "node_modules" / "typescript").symlink_to(REPO / "node_modules" / "typescript")
    (root / "node_modules" / "@page").mkdir()
    (root / "node_modules" / "@page" / "shared").symlink_to(root / "packages" / "shared")
    api = root / "packages" / "shared" / "src" / "api.ts"
    assert plain(in_typescript(root, [api])[api]["fields"]) == {"Week": {"read": ["label"]}}


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
def test_a_route_that_is_called_where_nothing_imports_the_types(repo):
    root = repo({
        "package.json": "{}", "tsconfig.json": json.dumps({**APP, "include": ["src/app.ts"]}),
        "src/api.ts": typescript.drop_in(read("weeks", WEEK)), "src/app.ts": 'export const now = () => fetch("/weeks/now");\n'})
    (root / "node_modules").symlink_to(REPO / "node_modules")
    assert in_typescript(root, [root / "src" / "api.ts"])[root / "src" / "api.ts"]["calls"] == ["GET /weeks/now"]


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
def test_a_route_that_is_called_by_its_key(repo):
    root = repo({
        "package.json": "{}", "tsconfig.json": json.dumps(APP), "src/api.ts": typescript.drop_in(read("weeks", WEEK)),
        "src/app.ts": '''
import type { routes } from "./api";

type Part<Name extends string, Of> = { [N in Name]?: Of };
declare function call<K extends keyof routes>(route: K, what: Part<"body", routes[K]["takes"]>): Promise<routes[K]["answers"]>;
declare function days<K extends "GET /weeks/now">(route: K): Promise<routes[K]["answers"]["days"] | null>;
const SLOW: { [K in keyof routes]?: number } = { "GET /weeks/now": 40 };

export const save = (id: number, late: boolean) => call(late ? "PUT /weeks/{week_id}" : "POST /teams", { body: { team: id, days: [] } });
export const ends = async () => [(await call("GET /weeks/{week_id}", {})).ends, SLOW];
export const either = (what: "notes" | "seats") => call(`GET /${what}`, {});
export const now = () => days("GET /weeks/now");
export const why = (given = { body: { team: 1, days: [], why: "late" } }) => call("PUT /weeks/{week_id}", given);
'''})
    (root / "node_modules").symlink_to(REPO / "node_modules")
    found = in_typescript(root, [root / "src" / "api.ts"])[root / "src" / "api.ts"]
    assert found["calls"] == ["GET /notes", "GET /seats", "GET /weeks/now", "GET /weeks/{week_id}", "POST /teams", "PUT /weeks/{week_id}"]
    assert plain(found["fields"]) == {"Ask": {"sent": ["days", "team", "why"]}, "Week": {"read": ["days", "ends"]}}


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
def test_a_route_that_is_called_by_its_function(repo):
    weeks = read("weeks", WEEK)
    root = repo({
        "package.json": "{}", "tsconfig.json": json.dumps(APP), "src/api.ts": typescript.drop_in(weeks), "src/calls.ts": typescript.calls(weeks, "./caller"),
        "src/caller.ts": '''
import type { routes } from "./api";

type Answer<K extends keyof routes> = routes[K]["answers"];
type Part<K extends keyof routes> = Answer<K> extends { days: infer Of } | { games: infer Of } ? Of : never;
interface Caller<K extends keyof routes> {
  (what?: { body?: routes[K]["takes"] }): Promise<Part<K>>;
  <Empty>(what: { body?: routes[K]["takes"] }, empty: Empty): Promise<Part<K> | Empty>;
  whole(what?: { body?: routes[K]["takes"] }): Promise<Answer<K>>;
  one<Name extends keyof Answer<K>>(name: Name): Promise<Answer<K>[Name]>;
  url(): string;
}
export declare function caller<K extends keyof routes>(route: K): Caller<K>;
''',
        "src/app.ts": '''
import * as api from "./calls";
import { getDays, getNotes, getSeats as seats, getTeams, now, saveWeek, week as aWeek } from "./calls";

export const ends = async () => (await now.whole()).ends;
export const week = () => api.week.whole();
export const save = () => saveWeek.whole({ body: { team: 1, days: [] } });
export const at = () => seats.url();
export const either = (late: boolean) => (late ? getNotes : api.postNotes).url();
export const handed = [getTeams];
export const field = () => aWeek.one("score");
export const put = { getDays };
export const looked = (what: "postDays" | "postSeats") => api[what]["url"]();
const { postTeams } = api;
''', "src/other.ts": typescript.drop_in(replace(weeks, service="other"))})
    (root / "node_modules").symlink_to(REPO / "node_modules")
    found = in_typescript(root, [root / "src" / file for file in ("api.ts", "calls.ts", "other.ts")])
    assert found[root / "src" / "calls.ts"] == found[root / "src" / "other.ts"] == {"calls": [], "fields": {}}      # the other has the same routes
    found = found[root / "src" / "api.ts"]
    assert found["calls"] == ["GET /days", "GET /notes", "GET /seats", "GET /teams", "GET /weeks/now", "GET /weeks/{week_id}",
                              "POST /days", "POST /notes", "POST /seats", "POST /teams", "PUT /weeks/{week_id}"]
    # A function may take one field out, as this page's do unless it is asked for the whole answer or an address.
    assert plain(found["fields"]) == {"Week": {"read": ["ends", "score"]}, "Day": {"read": ["games"]}, "Ask": {"sent": ["days", "team"]}}


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
@pytest.mark.parametrize("line, says", [
    ('export const all = () => field("GET /weeks/now", "days");', ["days"]),
    ('export const one = () => field("GET /weeks/now", "score");', ["score"]),
    # Which of its texts isn't seen: each may be the one.
    ('export const text = () => field("GET /weeks/now", "ends");', ["ends", "label", "note", "unread"]),
    ('export const none = () => field("GET /weeks/now", "days").then(() => null);', ["days"]),
    # They come to a text whatever the route is.
    ('export const at = () => address("GET /weeks/now");', []),
    ('export const own = async (route: "GET /weeks/now") => (await whole(route)).ends; own("GET /weeks/now");', ["ends"]),
])
def test_a_field_that_a_call_hands_on(repo, line, says):
    root = repo({
        "package.json": "{}", "tsconfig.json": json.dumps(APP), "src/api.ts": typescript.drop_in(read("weeks", WEEK)),
        "src/app.ts": '''
import type { routes } from "./api";

declare function whole<K extends keyof routes>(route: K): Promise<routes[K]["answers"]>;
declare function field<K extends keyof routes, F extends string>(route: K, name: F): Promise<F extends keyof routes[K]["answers"] ? routes[K]["answers"][F] : null>;
declare function address(route: keyof routes): string;
''' + line})
    (root / "node_modules").symlink_to(REPO / "node_modules")
    found = in_typescript(root, [root / "src" / "api.ts"])[root / "src" / "api.ts"]
    assert found["calls"] == ["GET /weeks/now"]
    assert plain(found["fields"]).get("Week", {}).get("read", []) == says


@pytest.mark.skipif(not (REPO / "node_modules" / "typescript").exists(), reason="needs npm install --no-save typescript")
@pytest.mark.parametrize("line", [
    'import type { Week } from "nowhere";', 'export type { Week } from "nowhere";', 'export * from "nowhere";',
    'export const week = () => import("nowhere");', 'export type Week = import("nowhere").Week;'])
def test_typescript_with_something_not_installed(repo, line):
    root = repo({"package.json": "{}", "tsconfig.json": json.dumps(APP), "src/app.ts": line})
    (root / "node_modules").symlink_to(REPO / "node_modules")
    with pytest.raises(RuntimeError, match="nowhere isn't installed"):
        in_typescript(root, [])
