"""
A registry's own settings, typestry.toml in its repo: which repo that is, what its packages are called, the documents in it
and who reads each. They are all that differs between one team's registry and another's, so nothing else in gen/ knows
whose messages these are.

    repo = "acme/contracts"                 # on GitHub, and public: a reader installs from it without a token
    package = "contracts"                   # `from contracts import billing`, "contracts/billing"
    about = "What Acme's services say to each other"
    initialisms = ["SKU"]                   # what Go has in capitals, besides ID, API, URL, HTTP and JSON

    [documents.billing]                     # schemas/billing.json, from the CI of the service that serves it
    readers = { shop = "typescript", orders = "go" }
    kept = false
    why = "An invoice is asked for and shown there and then."

A document's table is written by hand, once. What its messages are comes from the service, and which of them a reader uses
from the reader's own code (uses.py). The page that shows them has all three (catalog.py).

**Kept** messages outlive the call: they are in a journal, as a durable workflow's are, or a service passes them on to
others. Either end may then meet what an older or a newer build wrote. **Live** ones are asked and answered at once: a new
server reads what an older caller asks, that caller reads its answer, and that is all (changes.py). A document is one or
the other, whole. Nothing in it says which, and to call a kept one live lets through what a journal can't take, so each
says why.
"""

from __future__ import annotations

import os
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from gen.contract import ContractError

NAME = "typestry.toml"
# generate.py has the writer of each, but of Rust: no package of it is made, so a reader in it has a file of its own (rust.py).
LANGUAGES = {"go": "Go", "typescript": "TypeScript", "python": "Python", "rust": "Rust"}
CALLED = {str: "text", bool: "true or false", list: "a list", dict: "a table"}


@dataclass(frozen=True)
class Document:
    readers: dict[str, str]        # the repos that read it, and which of LANGUAGES each does in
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


@dataclass(frozen=True)
class Settings:
    repo: str
    package: str
    about: str
    documents: dict[str, Document]
    initialisms: tuple[str, ...] = ()


def settings(text: str) -> Settings:
    """What a typestry.toml says."""
    try:
        said = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        raise ContractError(f"{NAME}: {error}") from None
    _table("it", said, {"repo": str, "package": str, "about": str}, {"initialisms": list, "documents": dict})
    for key, pattern, says in (("repo", r"[\w.-]+/[\w.-]+", "an owner and a name on GitHub, as acme/contracts is"),
                               ("package", r"[a-z][a-z0-9_]*", "a name that Python and npm both take: small letters, digits and _"),
                               ("about", r'[^"\\\n]+', 'one line, without a " or a \\')):
        if not re.fullmatch(pattern, said[key]):
            raise ContractError(f"{NAME}: {key} is {said[key]!r}, and not {says}")
    documents = {name: _document(name, about) for name, about in said.get("documents", {}).items()}
    return Settings(said["repo"], said["package"], said["about"].rstrip("."), documents, tuple(map(str, said.get("initialisms", ()))))


def _document(name: str, said: Any) -> Document:
    if not re.fullmatch(r"[a-z][a-z0-9-]*", name):
        raise ContractError(f"{NAME}: the document {name!r} has to be called something in small letters, digits and -")
    _table(name, said, {"readers": dict, "kept": bool, "why": str}, {"pinned": bool, "service": str})
    for reader, language in said["readers"].items():
        if language not in LANGUAGES:
            raise ContractError(f"{NAME}: {reader} reads {name} in {language}, which isn't one of {', '.join(LANGUAGES)}")
    return Document(**said)


def _table(what: str, said: Any, needs: dict[str, type], may: dict[str, type]) -> None:
    """Refuse a table that lacks a key, or has one that means nothing here: a slip of the pen would go unseen."""
    if not isinstance(said, dict):
        raise ContractError(f"{NAME}: {what} is a table of {', '.join(needs)}")
    for key in needs:
        if key not in said:
            raise ContractError(f"{NAME}: {what} has to say {key}")
    for key, value in said.items():
        if (kind := (needs | may).get(key)) is None:
            raise ContractError(f"{NAME}: {what} has {key}, which isn't one of {', '.join(needs | may)}")
        if not isinstance(value, kind) or value == "":
            raise ContractError(f"{NAME}: {what} has {key} as {value!r}, and not as {CALLED[kind]}")


def _home() -> Path:
    """The registry's folder: the one TYPESTRY_HOME names, this one if it has the settings, or else the one gen/ is in, for
    a reader that has the whole registry installed and runs it from a folder of its own."""
    if named := os.environ.get("TYPESTRY_HOME"):
        return Path(named).resolve()
    return Path.cwd() if Path(NAME).exists() else Path(__file__).resolve().parent.parent


HOME = _home()
try:
    REGISTRY = settings((HOME / NAME).read_text(encoding="utf-8"))
except FileNotFoundError:
    raise SystemExit(f"There is no {NAME} in {HOME}. It says what this registry is (gen/documents.py)") from None
except ContractError as error:
    raise SystemExit(str(error)) from None
DOCUMENTS = REGISTRY.documents


def about(service: str) -> Document:
    if service not in DOCUMENTS:
        raise ContractError(f"{service} is not one of the registry's documents. Add it to {NAME}: who reads it and in "
                            "which language, whether its messages are kept, and why")
    return DOCUMENTS[service]
