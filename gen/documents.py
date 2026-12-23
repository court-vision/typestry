"""
The registry's documents: which languages each is written in, and what holds between the two ends of its
messages. A line here is written by hand, once per document; what the messages are comes from the service.

**Kept** messages outlive the call: Restate has them in its journal, or a service passes them on to others.
Either end may then meet what an older or a newer build wrote. **Live** ones are asked and answered at once,
so only two things happen: a new server reads what an older caller asks, and that caller reads its answer.
A document is one or the other, whole; messages that need both rules are two documents.

It can't be read off the document or its readers: a message may be written in Go and still be live. To call
one live that is kept is the mistake that costs something, since the check then lets through what a journal
can't take, so whoever adds a line says why.
"""

from __future__ import annotations

from dataclasses import dataclass

from gen.contract import ContractError


@dataclass(frozen=True)
class Document:
    languages: tuple[str, ...]     # what its readers are written in, of generate.py's WRITERS
    kept: bool
    pinned: bool = True            # whether a reader pins a commit for it, so a pull request's has to be here

    @property
    def checked(self) -> bool:
        """Whether a reader refuses a word it doesn't know. Python's does (`Route.read`); Go passes it on, and
        what TypeScript says of a word is gone once the page is built."""
        return "python" in self.languages


DOCUMENTS = {
    # Steps and commands of the durable flows: Restate journals each one, and may replay it to a later build.
    "backend": Document(("go",), kept=True),
    # The live-stats answer holds the night's sheet, which the live wire passes on to every open tab.
    "data-platform": Document(("go", "typescript"), kept=True),
    # A projection, a lineup or a plan: the backend and data-platform ask and use the answer there and then.
    "features": Document(("python",), kept=False),
    # The whole API, which only a page calls. The frontend writes its own file from it (python -m gen types).
    "backend-api": Document(("typescript",), kept=False, pinned=False),
}


def about(service: str) -> Document:
    if service not in DOCUMENTS:
        raise ContractError(f"{service} is not in the registry's table of documents. Add it to gen/documents.py: which "
                            "languages its readers are in, and whether its messages are kept")
    return DOCUMENTS[service]
