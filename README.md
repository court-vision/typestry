# typestry

Types × tapestry × registry: the shape of every message that crosses your services, in every language that reads it.

Nobody writes a message down here. The service that serves it has it in its own code; that service's CI publishes the schema
its code gives, and the types each reader uses are generated from it. A change that somebody couldn't take is refused
before it merges, by name: which field, and which reader still uses it.

It is a repo and three GitHub Actions. There is nothing to host, and nothing to publish to a package index.

**This copy is Court Vision's.** Whose it is, what its packages are called and who reads what are all in
[`typestry.toml`](typestry.toml), the one file that is written by hand, and [`catalog/`](catalog/README.md) lists its
documents. `gen/`, the actions and the tests know nothing of it: [a registry of your own](#a-registry-of-your-own) is the same
code with another `typestry.toml`.

| Where | What |
| --- | --- |
| `typestry.toml` | This registry: its repo, its package's name, and its documents, with who reads each and in which language |
| `schemas/<document>.json` | A service's contract, as its own code writes it: an OpenAPI 3.1 or 3.2 document. Its paths are the routes other services call, its webhooks the commands it sends through a durable workflow engine (`Object/handler`, as Restate has them) |
| `go/<document>` | The Go types: a struct per message, a type per kind of id, constants for the words and commands, a function per route's path |
| `ts/<document>.d.ts` | The TypeScript types: an interface per message, a type per kind of id, a union per set of words. Types only: nothing of it reaches a browser |
| `python/<package>/<document>.py` | The Python types: a `TypedDict` per message, a `Literal` per set of words, and a `Route` per route, which knows its path, what it takes there and in its body, and what it answers |
| `catalog/` | The same contracts for [a page that shows them](#seeing-every-message), and the table of documents |
| `gen/` | The generator, the change check, the publish step and the search for what a reader uses. Standard library only, but for the readers' own type checkers in `gen/fields/` |
| `action.yml` | What a service's CI runs to publish |
| `uses/action.yml` | What a reader's CI runs to find which messages it uses, and which of their fields |
| `tell/action.yml` | What puts that in the registry, from [a job of its own](#the-keys-own-job) |

`package.json`, `pyproject.toml`, `setup.py` and `go/go.mod` are generated too: they are what makes the types something to
install.

The examples below are of a registry at `acme/contracts` whose package is called `contracts`.

## A registry of your own

It needs a public repo on GitHub, and a service that can write an OpenAPI 3.1 (or 3.2) document of what it serves.

1. Make the repo, with one file in it:

   ```toml
   # typestry.toml
   repo = "acme/contracts"
   package = "contracts"
   about = "What Acme's services say to each other"
   initialisms = ["SKU"]          # what Go has in capitals, besides ID, API, URL, HTTP and JSON

   [documents.billing]
   readers = { shop = "typescript", orders = "go", ledger = "python" }
   kept = false
   why = "An invoice is asked for and shown there and then."
   ```

   `gen/documents.py` says what each key means. A slip in it is named, and nothing is written.

2. Write the rest, from a clone of this repo beside it, and commit what comes out:

   ```bash
   PYTHONPATH=../typestry python3 -m gen
   ```

3. Give it a [deploy key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys) with
   write access, and put the private half in each service's and reader's repo as an Actions secret. It only ever goes in
   [a job of its own](#the-keys-own-job).

4. In [the service's CI](#adding-a-service-or-a-language) and [each reader's](#seeing-every-message), run the actions with
   `registry: acme/contracts`.

5. In the registry's own CI, hold a pull request to the same rules:

   ```yaml
   - uses: actions/checkout@v4
     with: { path: registry, fetch-depth: 0 }
   - uses: actions/checkout@v4
     with: { path: typestry, repository: court-vision/typestry, ref: <commit> }
   - working-directory: registry
     env: { PYTHONPATH: ../typestry }
     run: |
       python3 -m gen --check                 # every file is what its schema and typestry.toml give
       git worktree add ../base origin/main
       python3 -m gen breaks ../base/schemas  # and no change is one that an older build can't take
   ```

A registry may have a `gen/` of its own, as this one does, and then that is what runs, whichever commit of the actions a
workflow names. So a fork works as well: empty `schemas/`, `go/`, `ts/`, `python/` and `catalog/`, and write your own
`typestry.toml`.

## Reading a contract

A reader pins a commit, as it would any library. The repo is public, so no token is needed.

### Go

```bash
go get github.com/acme/contracts/go@<commit> && go mod tidy
```

```go
import "github.com/acme/contracts/go/billing"

ask := billing.SendInvoice{InvoiceID: 24, CustomerID: 5104157, Note: "Thank you"}
```

A `billing.InvoiceID` is not a `billing.CustomerID`, though both are integers on the wire, so passing one
for the other doesn't compile. A field that may be null is a pointer. A field whose shape is its
service's own business (`row` in the generator) is `json.RawMessage`, passed on unread: every value,
every digit of a number and the order of the keys stay as they came.

### TypeScript

```bash
bun add -d https://github.com/acme/contracts/archive/<commit>.tar.gz
```

```ts
import type { CustomerId, Invoice } from "contracts/billing";
```

A plain number may be passed for a `CustomerId`; an `InvoiceId` may not. The archive's address needs
neither git nor GitHub's API, which takes only 60 unsigned calls an hour from one address.

### A page with a file of its own

The API behind a page changes most days, and pull requests that each pin a commit of it would conflict on that
one line. So a page may write the types to a file in its own repo instead, from the document as the service's code
gives it that minute:

```bash
python -m gen types openapi.json --service shop-api --to src/types/generated/api.ts
```

It is the module above, with every type at the end by the name the API gives it, as openapi-typescript has them:
`components["schemas"]["Invoice-Input"]`. After those is every route by its method and path, with all that a call to it
needs: `path` and `query` (what goes in the path and after the ?), `takes` (the body), `security` (the document's name for
what the caller has to show) and `answers`. So a page needs one function to make its calls, and each is held to its route:

```ts
import type { routes } from "./generated/api";

declare function call<K extends keyof routes>(
  route: K, what: Pick<routes[K], "path" | "query">): Promise<routes[K]["answers"]>;

const invoice = await call("GET /v1/invoices/{invoice_id}", { path: { invoice_id: 24 }, query: { lines: true } });
```

The page may have a function for each route too, named by its `operationId`, in a second file:

```bash
python -m gen types openapi.json --service shop-api --to src/types/generated/api.ts \
  --calls src/lib/generated/calls.ts --caller @/lib/api
```

```ts
import { caller } from "@/lib/api";

/** One invoice, with its lines if asked for. */
export const readInvoice = /* @__PURE__ */ caller("GET /v1/invoices/{invoice_id}");
```

`caller` is the page's own, exported by the module that `--caller` names: it is handed a route's key and gives back the
function that calls it. So where the API is, how a person signs in, how long to wait and what an error is are written once,
in the page's own way, and the rest of its code has a name to import: `await readInvoice({ path: { invoice_id: 24 } })`. A
bundler leaves out the functions that nothing calls.

`uses` finds which routes a page calls by those functions, by their keys, and by an address that it hands to a function.

In the table such a document has `pinned = false`. The page runs `gen` from where it is installed, with `PYTHONPATH` set to
that folder. If the registry is a package of its own, `TYPESTRY_HOME` says where that is.

An API often hands a page what another service answered. Its document says whose message that is, on the object:

```json
"quote": { "type": "object", "x-message": "billing/Invoice" }
```

So the page's file has `quote: billing.Invoice`, imported from the commit of the registry that the page pins, and nobody
writes the message a second time. On a message with fields of its own, the mark says that it has the other's too
(`interface Quote extends billing.Invoice`), and `"x-without": ["paid_on"]` beside it says which of the other's fields the
API takes out. What the page uses of an invoice is then noted against the billing contract,
whose service can't take it away while the page reads it. The page has to be among that contract's `readers`. In Go and
Python such an object is passed on unread, as any other. [Rust](#rust) has its type too.

A route may answer with server-sent events. What each of them holds is said the way OpenAPI 3.2 has it, by its name (a 3.1 document may too):

```json
"text/event-stream": { "itemSchema": { "oneOf": [ { "properties": {
  "event": { "const": "line" },
  "data": { "type": "string", "contentMediaType": "application/json", "contentSchema": { "$ref": "#/components/schemas/Line" } }
} } ] } }
```

The page's file then has them as `routes["POST /v1/drafts"]["events"]`, `{ event: "line"; data: Line } | …`, so a page
that looks at the name knows the data.

A page whose API is served from its own repo writes the same file without `--service`. No other service meets those
messages, so the document isn't one of the registry's: it needs no line in the table, and none of it comes here.

### Python

```
contracts @ https://github.com/acme/contracts/archive/<commit>.tar.gz
```

```python
from contracts import billing

invoice = billing.INVOICE.read(response.content)     # a route, by its operationId
if paid := invoice["paid_on"]:                       # it may be null, so a type checker makes you ask
    print(f"Paid on {paid}, {invoice['total']} in all")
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

A route with something after the ? of its address is a `Route[Takes, Answers, Query]`, and `route.query` is the
`TypedDict` of that. So the function above can't be handed one and leave it out: one that sends them too takes a
`query: Query`, which is `None` for a route that has none.

An id is a plain `int` here, whatever its kind: an `InvoiceId` says which number it is and stops nobody passing
another. The package's version is made from its contents, since pip keeps the copy it has when another
commit's calls itself the same version.

### Rust

A program that people install, or a page's Wasm module, carries what it is built from, and calls a few of an API's routes.
So there is no package for Rust: a crate writes a file of its own, as a page does, of the routes and types that it names
and what is in them.

```bash
python -m gen types openapi.json --service shop-api --only read_invoice pay_invoice --to src/generated/api.rs
```

```rust
use generated::api::{self, Invoice, State};

let (method, path) = api::READ_INVOICE;        // ("GET", "/v1/invoices/{invoice_id}")
let invoice: Invoice = serde_json::from_str(&text)?;
if invoice.state == State::Paid { println!("Paid on {}", invoice.paid_on.unwrap_or_default()) }
```

It needs `serde`, with its derive, and `serde_json`. Such a program may be older than the service, or newer, so it reads
whatever comes: a field that isn't there is empty, one that it doesn't know is stepped over, and a word or a case that it
doesn't know is `Unknown` (`Unrecognized`, where the contract has an unknown of its own). What it sends has no defaults,
so a field that is forgotten doesn't compile. A choice between messages is an enum, by the field that tells them apart,
and so are a stream's events. What another contract's message is (`x-message`) is in a module by that contract's name, in
the same file, so the crate's repo has to be among its `readers`.

## Seeing every message

`catalog/` has every message in a form that a page can show without knowing any language here: its fields, the call that
carries it, who sends it and who reads it. It can read them from GitHub as `main` has them, and then it keeps nothing of its
own, and has a contract minutes after it is merged. Court Vision's is a page of its ops dashboard.

Who uses which message isn't written down by anyone either. A reader's CI looks for it in the reader's own code and puts
it on the branch `uses/<reader>` here, which holds that one file. One job finds it and [another](#the-keys-own-job) tells the
registry:

```yaml
jobs:
  messages:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      # whatever the reader's own type check needs installed
      - uses: court-vision/typestry/uses@<commit>
        with:
          registry: acme/contracts
          reader: orders

  registry:
    needs: messages
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: court-vision/typestry/tell@<commit>
        with:
          registry: acme/contracts
          reader: orders
          key: ${{ secrets.TYPESTRY_DEPLOY_KEY }}
```

It writes down the contract's own names, the commit that is pinned and when the code was committed. The registry is public and
the readers may not be, so no file's name and no code of theirs is in it. On a pull request it only says what it found. To see it from a clone of a reader: `python -m gen uses orders ../orders --check-only`.

On the reader's main it also finds each field that the code reads or fills in, which
[holds a field in place](#taking-something-away) for as long as it is used. A search for a field's name would be no good,
since half of them share it with something else. So it asks the reader's own type checker (`gen/fields/`): Go's, pyright,
TypeScript's or rustc. That takes up to a minute or two, and what the reader's own type check needs has to be there, so the step goes after
the reader's dependencies are installed. When it can't be found, the report has the messages alone and the log says why. A
reader's CI never fails for it.

A TypeScript repo may hold more than one program, such as a page and its app for a phone. Each package under its
`package.json`'s `workspaces` that has a `tsconfig.json` is looked through too, by that. Code in `tests`, `__tests__` and `e2e` counts nowhere.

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
   Where the service's checks do need what is still in a pull request here,
   [they can go by that one](#a-check-that-waits-for-a-pull-request-here).

`main` takes nothing but pull requests, from a service's CI either. A document that nobody pins (`pinned = false`) is only
checked on a pull request, and its service's `main` puts the newest on the branch `<document>/main`.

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

### A check that waits for a pull request here

The actions go by this repo's `main`. So the checks of a pull request that needs something this repo is only about to have, such
as a new document or reader in `typestry.toml`, would be red until that is merged, with nothing wrong. Say which pull request
here it needs, in the description of the one in the other repo, on a line of its own:

```
Needs acme/contracts#32
```

Its checks then go by the registry as that one leaves it: `main` with it merged in, its settings, contracts and generator
(`gen/needed.py`). They are green when the two fit together, and red when they don't. The one here is still merged first, and the
summary says so.

- Write the line as you open the pull request. A run goes by the description it began with, and so does a run of it again: a line
  that is added later counts from the next push.
- The branch has to be one of this repo's own, since what is on it runs. A fork's is left out, and the summary says so.
- Once it is merged the line does nothing. A service's run on its own `main` never goes by it.

### Taking something away

Marking it is not enough: a pull request that deletes a field, a route or a command is also refused while a reader still uses it
(`gen/readers.py`), and the summary says which reader, and what:

```
This takes away what is still used of the billing contract:

- shop reads `Invoice.total`, as of 2026-12-23 09:30 UTC.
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
- **A program that isn't in `typestry.toml`**, a page that was opened before the readers let go, a query parameter,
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
Disputed,
```

From pydantic, the mark is a list in the set's schema, `"x-readers-first": ["disputed"]` beside `x-enum-descriptions`,
or `true` in that of a case's own model. Then:

1. The service's pull request passes, and its summary gives the commit to pin, as for any change.
2. The readers' pull requests pin that commit, merge and deploy.
3. The service's pull request merges.

The check can't see step 2: it only makes sure that someone was told. The mark may come off any time after. Until
step 3 the readers have the new types and the service still sends the old answer, so a change that asks the service to
go first, such as a field that is always there, can't be in the same pull request: the check says so. A page
isn't asked for any of this, since nothing in it refuses a word, and Go passes one on.

## Adding a service, or a language

**A service** writes its OpenAPI document in one job of its CI, and hands it to [another](#the-keys-own-job) that publishes it:

```yaml
jobs:
  contract:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt
      - run: python scripts/export_contract.py > "$RUNNER_TEMP/billing.json"
      - uses: actions/upload-artifact@v7
        with:
          name: contract
          path: ${{ runner.temp }}/billing.json
          overwrite: true

  registry:
    needs: contract
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v8
        with:
          name: contract
      - uses: court-vision/typestry@<commit>
        with:
          registry: acme/contracts
          service: billing
          document: billing.json
          key: ${{ secrets.TYPESTRY_DEPLOY_KEY }}
```

A service that reads others' messages too runs `uses` in the first job and `tell` in the second.

It also gets a table in `typestry.toml`: who reads it and in which language, whether its messages are kept, and why.
Until then the action refuses it, unless its pull request [names the one here](#a-check-that-waits-for-a-pull-request-here)
that adds the table. A service may have several documents: each is published under a name of its own, and
`service` says whose it is when that isn't its name. Without `registry` an action means the one it comes from.

What the generator needs from the document: a named schema per message, id and set of words; an
`operationId` per route; and nothing it would have to guess at (it names the place when there is).
A document that only TypeScript reads may be FastAPI's own, whole: query parameters, words and unions without a name, a
stream of events. Python takes query parameters and a value of several kinds (`float | str`, as pydantic's `Decimal` is). Go
and Python name the first of the rest that they meet, and stop.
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

The key is the registry's deploy key, with write access, as an Actions secret. A run without it only checks,
and says what to do by hand when it fails:

- On a pull request it passes when the registry holds the contract on any branch.
- On the service's main it passes when the registry's `main` holds it, as a run with the key does.

**A language** is one file in `gen/` with `path(contract)` and `write(contract)`, added to `WRITERS` in
`gen/generate.py`, to `LANGUAGES` in `gen/documents.py`, and to the documents it is for in `typestry.toml`. A document that stops being written in one has
that file removed. A writer works from `gen/contract.py`'s plain types, not from OpenAPI. One that only writes a reader a file
of its own, as `gen/rust.py` does, isn't in `WRITERS`: it has a `drop_in`, which `gen/__main__.py` calls.

### The key's own job

Whoever has the key can write to any branch here but `main`, and the services install commits of those branches. So the key
never goes where a repo's own code has run, or what that installed: a bad package could take it from there, since whatever a
job has run can change its later steps.

That is why there are two jobs above. The first runs the repo's code and has no key. The second has the key, on a machine of
its own: it checks nothing out, installs nothing, and is handed files that it only reads. The actions refuse a key in a job
that has a checkout, `uses` takes no key at all, and nothing that a document says can come out as code
(`tests/test_doctored.py`). The generator that runs beside the key is the one on `main` here, or on a branch here that the pull
request's description [names](#a-check-that-waits-for-a-pull-request-here).

What is left to a bad package is to lie: a document with something false in it, which shows in the registry's pull request, or
a report that holds up a removal or lets one through.

## Working on the generator

```bash
python -m gen            # write every language's types from schemas/, and the packages from typestry.toml
npm install --no-save typescript@5.9.3
python -m pytest -q      # needs pytest and pydantic; the parts on Go, pyright, TypeScript and cargo need those
```

The tests have a registry of their own, `tests/typestry.toml`, and `tests/test_actions.py` sets up somebody else's from
nothing. So a name of this copy's that finds its way into `gen/` fails there.
