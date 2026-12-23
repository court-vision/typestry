"""
The registry's documents: who reads each and in which language, and what holds between the two ends of its
messages. A line here is written by hand, once per document; what the messages are comes from the service, and
which of them a reader uses from the reader's own code (uses.py). The page that shows them has all three
(catalog.py).

**Kept** messages outlive the call: Restate has them in its journal, or a service passes them on to others.
Either end may then meet what an older or a newer build wrote. **Live** ones are asked and answered at once:
a new server reads what an older caller asks, that caller reads its answer, and that is all (changes.py). A
document is one or the other, whole. Nothing in it says which, and to call a kept one live lets through what
a journal can't take, so each line says why.
"""

from __future__ import annotations

from dataclasses import dataclass

from gen.contract import ContractError


@dataclass(frozen=True)
class Document:
    readers: dict[str, str]        # the repos that read it, and what each is written in, of generate.py's WRITERS
    kept: bool
    why: str = ""                  # why that is so
    pinned: bool = True            # whether a reader pins a commit for it, so a pull request's has to be here
    service: str = ""              # whose it is, when that isn't its name

    @property
    def languages(self) -> tuple[str, ...]:
        return tuple(dict.fromkeys(self.readers.values()))

    def branch(self, name: str) -> str:
        """The registry's branch that has the newest of the document of this name."""
        return "main" if self.pinned else f"{name}/main"

    @property
    def checked(self) -> bool:
        """Whether a reader refuses a word it doesn't know. Python's does (`Route.read`); Go passes it on, and
        what TypeScript says of a word is gone once the page is built."""
        return "python" in self.languages


DOCUMENTS = {
    "backend": Document({"gofer": "go"}, kept=True, why=(
        "Steps and commands of the durable flows: Restate journals each one, and may replay it to a later build.")),
    "data-platform": Document({"gofer": "go", "frontend": "typescript"}, kept=True, why=(
        "The live-stats answer holds the night's sheet, which the live wire passes on to every open tab.")),
    "features": Document({"backend": "python", "data-platform": "python"}, kept=False, why=(
        "A projection, a lineup or a plan: the backend and data-platform ask and use the answer there and then.")),
    "backend-api": Document({"frontend": "typescript"}, kept=False, pinned=False, service="backend", why=(
        "The whole API, which only a page calls. The frontend writes its own file from it (python -m gen types).")),
}


def about(service: str) -> Document:
    if service not in DOCUMENTS:
        raise ContractError(f"{service} is not in the registry's table of documents. Add it to gen/documents.py: who "
                            "reads it and in which language, and whether its messages are kept")
    return DOCUMENTS[service]
