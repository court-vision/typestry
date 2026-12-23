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
| `gen/` | The generator, the change check and the publish step. Standard library only |
| `action.yml` | What a service's CI runs to publish |

Contracts so far:

| Service | Publishes from | Read by |
| --- | --- | --- |
| `backend` | `api/contract.py`: the durable flows' step routes, and the commands to the Pickup object | gofer's `flows` (Go) |
| `data-platform` | `api/contract.py`: the live-stats answer, and the night's sheet it carries | gofer's `clock` and `live-wire` (Go), the frontend (TypeScript), which gets the sheet from the live wire |
| `features` | `optimizer/`: the routes the other services call for a projection, a lineup or a plan, and their answers | the backend and data-platform (Python) |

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

### Python

```
typestry @ https://github.com/court-vision/typestry/archive/<commit>.tar.gz
```

```python
from typestry import data_platform

answer = data_platform.TRIGGER_LIVE_STATS.read(response.content)
if sheet := answer["data"].get("sheet"):             # it may be null, so a type checker makes you ask
    for line in sheet["lines"]:
        print(line["player_name"], line["fpts"])     # Victor Wembanyama 61
```

A message is a plain dict with a type, so it is written as a literal and sent with `json=`. `read` checks an
answer against the contract, at about the cost of `json.loads`: a missing field or a word that isn't one is a
`ValidationError`, and a field from a later version of the service is dropped. A function that takes a
`Route[Takes, Answers]` and a `Takes` lets a type checker hold every call to its route's own message:

```python
def call[Takes, Answers](route: Route[Takes, Answers], body: Takes) -> Answers:
    return route.read(client.request(route.method, route.path, json=body).content)
```

An id is a plain `int` here, whatever its kind: a `TeamId` says which number it is and stops nobody passing
another. The package's version is made from its contents, since pip keeps the copy it has when another
commit's calls itself the same version.

## Changing a contract

1. Change the model or the route in the service that owns it. That is the only place it is written.
2. The pull request's CI publishes the result to a branch here, `<service>/<its branch>`, and its
   summary gives the commit to pin.
3. The reader's pull request pins that commit.
4. When the service's pull request merges, its CI merges that branch into `main` here. The pinned
   commit stays where it was.

**A change has to suit a build that doesn't have it yet.** The two ends deploy at different times, and
Restate keeps messages in its journal across a deploy. So:

- A message only gains fields that may be left out, a set of words only gains words, a choice between
  messages only gains cases, and a limit on a value (its least, its length, its pattern) only loosens.
- Anything else is a new field, message or route beside the old one.
- **Readers deploy first.** Python refuses a word or a case it doesn't know, and a Go service that passes a
  message on drops the fields it doesn't know, so a new one arrives once every reader has it. For the
  same reason a reader isn't rolled back past a word that has been sent: the journal still holds it.
- What is going away is marked `deprecated` in its code first. Once that is on `main` here, it may be
  deleted.

The publish step and this repo's CI refuse the rest, and say which field it was (`gen/changes.py`).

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

What the generator needs from the document: a named schema per message, id and set of words; an
`operationId` per route; and nothing it would have to guess at (it names the place when there is).
`x-enum-descriptions`, or a `description` beside each `const`, says what each word means. A value may also be a
map, a tuple, or a choice between messages, told apart by a field that holds a different word in each
(`"do": "add"`). In Go a choice stays `json.RawMessage`, with a struct written for each case.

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
- On the service's main it passes when the registry's `main` holds it, so the branch has to be merged
  here first. Merge the service's pull request after that, or run its CI again.

**A language** is one file in `gen/` with `path(contract)` and `write(contract)`, added to `WRITERS` in
`gen/generate.py`. It works from `gen/contract.py`'s plain types, not from OpenAPI.

## Working on the generator

```bash
python -m gen            # write every language's types from schemas/
python -m pytest -q      # needs pytest and pydantic; the Go checks need Go
npx -p typescript tsc -p tests   # what TypeScript makes of the types
pip install . pyright && pyright # what a Python type checker makes of them
cd go && go test ./...
```
