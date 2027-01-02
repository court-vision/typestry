<!-- Generated from typestry.toml and schemas/ by python -m gen. Do not edit. -->
# Who reads what

The shape of every message that crosses a Court Vision service. Kept messages outlive the call, in a journal or passed on to others, so either end may meet
what an older or a newer build wrote. Live ones are asked and answered at once.

| Document | What it is | Served by | Read by | Its messages |
| --- | --- | --- | --- | --- |
| [`backend`](backend.json) | What the backend serves other services, and the commands it sends the durable flows. | backend | gofer (Go) | kept. Steps and commands of the durable flows: Restate journals each one, and may replay it to a later build. |
| [`backend-jobs`](backend-jobs.json) | What the data platform asks the backend: a team's lineup and daily actions, an analyst's read, and what AI has spent and may. | backend | data-platform (Python) | live. A lineup, an analyst's read or the AI spend: the data platform asks, and uses the answer there and then. |
| [`data-platform`](data-platform.json) | What the data platform answers the services that call it, and what the live wire sends the browser. | data-platform | gofer (Go), frontend (TypeScript), features (Rust) | kept. The live-stats answer holds the night's sheet, which the live wire passes on to every open tab. |
| [`features`](features.json) | The league math, the optimizers and the pricing engine. | features | backend (Python), data-platform (Python), gofer (Go), frontend (TypeScript), features (Rust) | live. A projection, a lineup or a plan, or new prices: who asks uses the answer there and then. |
| [`backend-api`](backend-api.json) | Fantasy basketball analytics and insights | backend | frontend (TypeScript), features (Rust) | live. The whole API, which the website and the terminal call. Each writes its own file from it (python -m gen types). |
| [`notifier`](notifier.json) | Sends a push or an email to a user, for any service that asks. | gofer | moxie (Go), data-platform (Python), backend (Python) | live. A notification is asked for and sent there and then; a caller that gets no answer asks again itself. |
| [`metrics`](metrics.json) | Takes what every service measures, keeps it, answers what it holds, and says when something is wrong. | moxie | moxie (Python), gofer (Go), data-platform (TypeScript) | live. A service says what it measured and is told how to send the next ones. One that gets no answer sends the same again. |
| [`sqlmate`](sqlmate.json) | Visual queries over a database, and the results that a user saves | sqlmate | backend (Python), frontend (TypeScript) | live. A visual query or a saved table: the page asks, the backend passes it on, and the answer is used there and then. |
| [`fantasy-writer`](fantasy-writer.json) | Writes a team's lineup moves, adds, drops and waiver claims to ESPN | fantasy-writer | backend (Python) | live. A write to ESPN: the backend sends one, once, and uses the answer there and then. |
