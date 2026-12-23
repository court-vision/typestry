# typestry

Types × tapestry × registry: the shape of every message that crosses a Court Vision service, in every
language that reads it.

Nobody writes a message down here. The service that serves it has it in its own code; that service's
CI publishes the schema its code gives, and the types each reader uses are generated from it.

| Where | What |
| --- | --- |
| `schemas/<service>.json` | A service's contract, as its own code writes it: an OpenAPI 3.1 document. Its paths are the routes other services call, its webhooks the commands it sends through Restate (`Object/handler`) |
| `go/<service>` | The Go types: a struct per message, a type per kind of id, constants for the words and commands, a function per route's path |
| `ts/<service>.d.ts` | The TypeScript types: an interface per message, a type per kind of id, a union per set of words. Types only: nothing of it reaches a browser |
| `python/typestry/<service>.py` | The Python types: a `TypedDict` per message, a `Literal` per set of words, and a `Route` per route, which knows its path, what it takes and what it answers |
| `catalog/` | The same contracts for [the page that shows them](#seeing-every-message), and the table of documents |
| `gen/` | The generator, the change check, the publish step and the search for what a reader uses. Standard library only, but for the readers' own type checkers in `gen/fields/` |
| `action.yml` | What a service's CI runs to publish |
| `uses/action.yml` | What a reader's CI runs to say which messages it uses, and which of their fields |

The documents, which `gen/documents.py` lists with who reads each, in which language, and whether its messages
are kept or live ([Changing a contract](#changing-a-contract)):

| Document | Publishes from | Read by | Messages |
| --- | --- | --- | --- |
| `backend` | `api/contract.py`: the durable flows' step routes, and the commands to the Pickup object | gofer's `flows` (Go) | kept, in Restate's journal |
| `data-platform` | `api/contract.py`: the live-stats answer, and the night's sheet it carries | gofer's `clock` and `live-wire` (Go), the frontend (TypeScript), which gets the sheet from the live wire | kept: the live wire passes them on |
| `features` | `optimizer/`: the routes the other services call for a projection, a lineup or a plan, and their answers | the backend and data-platform (Python) | live |
| `backend-api` | `scripts/export_openapi.py`: the backend's whole API | the frontend (TypeScript), which pins no commit and [writes its own file](#a-page-with-a-file-of-its-own) | live |

## Reading a contract

A reader pins a commit, as it would any library. The repo is public, so no token is needed.

### Go

```bash
go get github.com/court-vision/typestry/go@<commit> && go mod tidy
```

```go
import "github.com/court-vision/typestry/go/backend"

cmd := backend.SchedulePickup{TeamID: 24, AddPlayerID: 5104157, AddName: "Victor Wembanyama"}
```

A `backend.TeamID` is not a `backend.ESPNPlayerID`, though both are integers on the wire, so passing one
for the other doesn't compile. A field that may be null is a pointer. A field whose shape is its
service's own business (`row` in the generator) is `json.RawMessage`, passed on unread: every value,
every digit of a number and the order of the keys stay as they came.

### TypeScript

```bash
bun add -d https://github.com/court-vision/typestry/archive/<commit>.tar.gz
```

```ts
import type { LiveSheet, NbaPlayerId } from "typestry/data-platform";
```

A plain number may be passed for an `NbaPlayerId`; an `EspnPlayerId` may not. The archive's address needs
neither git nor GitHub's API, which takes only 60 unsigned calls an hour from one address.

### A page with a file of its own

The API behind a page changes most days, and pull requests that each pin a commit of it would conflict on that
one line. So a page may write the types to a file in its own repo instead, from the document as the service's code
gives it that minute:

```bash
python -m gen types openapi.json --service backend-api --to src/types/generated/api.ts
```

It is the module above, with every type at the end by the name the API gives it, as openapi-typescript has them:
`components["schemas"]["DraftKeeper-Input"]`. After those is every route by its method and path, so a call can be held to
what its route takes and answers:

```ts
import type { routes } from "./generated/api";

type Trending = routes["GET /v1/ownership/trending"];

const ask: Trending["query"] = { days: 7, direction: "up" };    // what may follow the ?
let answer: Trending["answers"];                                // and "takes" is the body
```

A page whose API is served from its own repo, as the ops dashboard's is, writes the same file without `--service`. No other
service meets those messages, so the document isn't one of the registry's: it needs no line in the table, and none of it
comes here.

### Python

```
typestry @ https://github.com/court-vision/typestry/archive/<commit>.tar.gz
```

```python
from typestry import features

values = features.LEAGUE_VALUES.read(response.content)     # a route, by its operationId
if end := values["season_end"]:                            # it may be null, so a type checker makes you ask
    print(f"The season ends on {end}, after matchup {values['final_matchup']}")
```

A message is a plain dict with a type, so it is written as a literal and sent with `json=`. `read` checks an
answer against the contract's types and words, at about the cost of `json.loads`: a missing field or a word that
isn't one is a `ValidationError`, and a field from a later version of the service is dropped. A value's limits (its
least, its length) are the service's to keep: they aren't checked again. A function that takes a
`Route[Takes, Answers]` and a `Takes` lets a type checker hold every call to its route's own message:

```python
def call[Takes, Answers](route: Route[Takes, Answers], body: Takes) -> Answers:
    return route.read(client.request(route.method, route.path, json=body).content)
```

An id is a plain `int` here, whatever its kind: a `TeamId` says which number it is and stops nobody passing
another. The package's version is made from its contents, since pip keeps the copy it has when another
commit's calls itself the same version.

## Seeing every message

The ops dashboard's Messages page shows every message here: its fields, the call that carries it, who sends it, who reads it,
and how far behind a reader's pin is. It keeps nothing of its own. It reads `catalog/` as `main` has it, so a contract is on it
minutes after it is merged.

Who uses which message isn't written down by anyone either. A reader's CI looks for it in the reader's own code and puts
it on the branch `uses/<reader>` here, which holds that one file:

```yaml
- uses: court-vision/typestry/uses@<commit>
  with:
    reader: gofer
    key: ${{ secrets.TYPESTRY_DEPLOY_KEY }}
```

It writes down the contract's own names, the commit that is pinned and when the code was committed. This repo is public and
the readers aren't, so no file's name and no code of theirs is in it. Without the key, or on a pull request, it only says what
it found, and the page says that the reader hasn't reported. To see it from a clone of a reader:
`python -m gen uses gofer ../gofer --check-only`.

On the reader's main it also finds each field that the code reads or fills in, which
[holds a field in place](#taking-something-away) for as long as it is used. A search for a field's name would be no good,
since half of them share it with something else. So it asks the reader's own type checker (`gen/fields/`): Go's, pyright or
TypeScript's. That takes up to a minute or two, and what the reader's own type check needs has to be there, so the step goes after
the reader's dependencies are installed. When it can't be found, the report has the messages alone and the log says why. A
reader's CI never fails for it.

## Changing a contract

1. Change the model or the route in the service that owns it. That is the only place it is written.
2. The pull request's CI publishes the result to a branch here, `<service>/<its branch>`, and its
   summary gives the commit to pin.
3. The reader's pull request pins that commit.
4. That branch is merged into `main` here by a pull request of its own, before the service's: the summary
   links it. A merge commit, not a squash, so the pinned commit stays where it was. The service's CI
   checks this when its own pull request has merged, and fails until it is so. Merge the two right after each
   other: in between, `main` here is ahead of the service, and the service's other pull requests are refused
   for lacking what it has. A reader's pull request doesn't wait for it, since a branch's commit can be pinned.

`main` takes nothing but pull requests, from a service's CI either. Nobody pins `backend-api`, so its pull
requests are only checked, and the backend's `main` puts the newest on the branch `backend-api/main`.

**A change has to suit a build that doesn't have it yet**, since the two ends deploy at different times. The
publish step and this repo's CI refuse one that doesn't, and say which field it was (`gen/changes.py`). What that is
depends on the document:

| | Live: asked and answered at once | Kept: in a journal, or passed on |
| --- | --- | --- |
| Who may meet what | a new server reads what an older caller asks, and that caller reads its answer | either end, the older or the newer, reads what the other wrote |
| An answer's field | may be new, always there or not. One that was always there stays so, is never null if it wasn't, and keeps its type | only new ones that may be left out |
| A field that is asked for | may be new if it may be left out, and may go unless its service refuses a field it doesn't know (`additionalProperties: false`) | the same as an answer's |
| Words, and cases of a choice | what is asked only gains them. An answer may lose them, or gain them ([a new word](#a-new-word-readers-first)) | only gain them |
| Limits (a value's least, its length, its pattern) | only loosen, on what is asked | only loosen |

Anything else is a new field, message or route beside the old one. **What is going away is marked `deprecated` in
its code first.** Once that is on `main` here, it may be deleted, under either rule.

### Taking something away

Marking it is not enough: a pull request that deletes a field, a route or a command is also refused while a reader still uses it
(`gen/readers.py`), and the summary says which reader, and what:

```
This takes away what is still used of the backend-api contract:

- frontend reads `Week.score`, as of 2026-12-23 09:30 UTC.
```

So the order is:

1. Mark it `deprecated` in the service, and merge that. In Python the field may be missing from then on (`NotRequired`), so a
   reader that pins the new commit is shown each place that still reads it by its own type check.
2. Let go of it in the readers. Their checks on main then renew their reports.
3. Delete it in the service.

A Python reader checks an answer whole (`Route.read`), so there a field that the pinned types have always there counts as
used, whether or not the code reads it: step 2 is then only to pin the commit from step 1.

What the reports can't tell:

- **A reader that hasn't said which fields it uses** may use any. Nothing can be taken away until it has.
- **What a reader starts to use later.** The check goes by the reports of the moment that the service's pull request is checked.
- **A message handed on whole**, or read through types that the reader wrote for itself. When a reader calls for a message
  and reads none of its fields, the pull request passes with a warning that names it.
- **A program that isn't in the table of documents**, a page that was opened before the readers let go, a query parameter,
  and whatever a service gives no shape for.

### Passing a message on

In a kept document a Go service that passes a message on drops the fields it doesn't know, so there too the readers
deploy first. For the same reason a reader isn't rolled back past a word that has been sent: the journal still
holds it.

### A new word: readers first

Python refuses a word or a case it doesn't know (`Route.read`), and with it the whole answer. So when a word is new in
an answer that Python reads, the check refuses it until the service marks it `x-readers-first` in its own code, which
says that every reader will have the word before the service sends it:

```rust
#[schemars(extend("x-readers-first" = true))]    // on the variant, or on a choice's case
Doubtful,
```

From pydantic, the mark is a list in the set's schema, `"x-readers-first": ["doubtful"]` beside `x-enum-descriptions`,
or `true` in that of a case's own model. Then:

1. The service's pull request passes, and its summary gives the commit to pin, as for any change.
2. The readers' pull requests pin that commit, merge and deploy.
3. The service's pull request merges.

The check can't see step 2: it only makes sure that someone was told. The mark may come off any time after. Until
step 3 the readers have the new types and the service still sends the old answer, so a change that asks the service to
go first, such as a field that is always there, can't be in the same pull request: the check says so. A page
isn't asked for any of this, since nothing in it refuses a word, and Go passes one on.

## Adding a service, or a language

**A service** writes its OpenAPI document in CI and hands it to the action:

```yaml
- run: python scripts/export_contract.py > "$RUNNER_TEMP/backend.json"
- uses: court-vision/typestry@<commit>
  with:
    service: backend
    document: ${{ runner.temp }}/backend.json
    key: ${{ secrets.TYPESTRY_DEPLOY_KEY }}
```

It also gets a line in `gen/documents.py`: who reads it and in which language, whether its messages are kept, and why.
Until then the action refuses it. A service may have several documents, as the backend does.

What the generator needs from the document: a named schema per message, id and set of words; an
`operationId` per route; and nothing it would have to guess at (it names the place when there is).
A document that only TypeScript reads may be FastAPI's own, whole: query parameters, words and unions without a name, a
stream of events. Go and Python name the first of those they meet, and stop.
`x-enum-descriptions`, or a `description` beside each `const`, says what each word means. A value may also be a
map, a tuple, or a choice between messages, told apart by a field that holds a different word in each
(`"do": "add"`). What a message holds beside its choice is written into every case. In Go a choice stays
`json.RawMessage`, with a struct written for each case.

**A service in Rust** has its document from the types it already reads and writes, through
[schemars](https://docs.rs/schemars) (`tests/shapes` is a small one, whole):

- `#[derive(JsonSchema)]` beside serde's own derives. It reads serde's attributes, and the doc comments become the
  descriptions.
- What a route takes is generated `for_deserialize`, what it answers `for_serialize`: a field with a default may be
  left out of the first and is always there in the second. A type on both sides needs a name for each when the
  two differ.
- One name per type across the whole service. schemars quietly calls the second `Player` it meets `Player2`,
  which then depends on the order they are met in, so the exporter should refuse it.
- An enum with cases that hold something has a tag (`#[serde(tag = "do")]`) and a name of its own.
- schemars sorts fields by name. Its `preserve_order` feature keeps them as they were declared.

The key is this repo's deploy key, with write access, as an Actions secret. A run without it only checks,
and says what to do by hand when it fails:

- On a pull request it passes when the registry holds the contract on any branch.
- On the service's main it passes when the registry's `main` holds it, as a run with the key does.

**A language** is one file in `gen/` with `path(contract)` and `write(contract)`, added to `WRITERS` in
`gen/generate.py` and to the documents it is for in `gen/documents.py`. A document that stops being written in one has
that file removed. A writer works from `gen/contract.py`'s plain types, not from OpenAPI.

## Working on the generator

```bash
python -m gen            # write every language's types from schemas/
python -m pytest -q      # needs pytest and pydantic; the parts on Go, pyright and TypeScript need those
npx -p typescript tsc -p tests   # what TypeScript makes of them
cd go && go test ./...
```
