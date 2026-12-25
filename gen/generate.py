"""
From schemas/<service>.json to the files of every language its readers use (documents.py), to what makes each language's
a package (package.py), and to what the page that shows them reads (catalog.py).
"""

from __future__ import annotations

import json
from pathlib import Path

from gen import catalog, golang, package, python, typescript
from gen.changes import breaks
from gen.contract import Contract, ContractError, Message, read
from gen.documents import DOCUMENTS, LANGUAGES, NAME, about

WRITERS = {"go": golang, "typescript": typescript, "python": python}     # of a package, each with path, write and names


def contracts(folder: Path) -> dict[str, Contract]:
    return {p.stem: read(p.stem, json.loads(p.read_text())) for p in sorted(folder.glob("*.json"))}


def paths(contract: Contract) -> list[str]:
    """The files a contract is written to."""
    return [WRITERS[language].path(contract) for language in about(contract.service).languages if language in WRITERS]


def theirs(contract: Contract, others: dict[str, Contract], language: str = "typescript") -> None:
    """Refuse a contract that hands on another's message which isn't there for its reader."""
    for name, without in contract.theirs().items():
        document, message = name.split("/")
        if document not in DOCUMENTS or language not in about(document).languages or document == contract.service:
            raise ContractError(f"{contract.service} hands on {name}, and {document} isn't another document that {NAME} has read in {LANGUAGES[language]}")
        if document not in others or message not in others[document].types:
            raise ContractError(f"{contract.service} hands on {name}, and the {document} contract here has no {message}")
        has = others[document].types[message]
        if odd := sorted(without - (has.fields.keys() if isinstance(has, Message) else set())):
            raise ContractError(f"{contract.service} hands on {name} without {', '.join(odd)}, which it doesn't have")


def generate(root: Path, *, check: bool = False) -> list[str]:
    """Write the files that are behind their schema or the registry's settings, and remove those of a language the
    document isn't written in, and the catalog of a document that is gone.
    With `check`, only name them."""
    want, owner = package.files(), {}
    every = contracts(root / "schemas")
    everything = list(every.values())
    for contract in everything:
        if contract.commands and not about(contract.service).kept:
            raise ContractError(f"{contract.service} sends commands, which Restate keeps: {NAME} has it as live")
        for language in about(contract.service).languages:
            if language not in WRITERS:
                continue
            if language == "typescript":        # the only one here that has another contract's type for what is handed on
                theirs(contract, every)
            path = WRITERS[language].path(contract)
            if owner.setdefault(path, contract.service) != contract.service:
                raise ContractError(f"{contract.service} and {owner[path]} would both be written to {path}")
            want[path] = WRITERS[language].write(contract)
        want[catalog.path(contract.service)] = catalog.write(contract)
    want |= {catalog.INDEX: catalog.index(), catalog.README: catalog.readme(everything)}
    behind = [path for path, text in want.items() if not (root / path).exists() or (root / path).read_text() != text]
    others = dict.fromkeys(writer.path(contract) for contract in everything for writer in WRITERS.values())
    shown = [f"catalog/{file.name}" for file in sorted((root / "catalog").glob("*.json"))]
    left = [path for path in (*others, *shown) if path not in want and (root / path).exists()]
    if not check:
        for path in behind:
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(want[path])
        for path in left:
            (root / path).unlink()
    return behind + left


def since(before: Path, root: Path) -> list[str]:
    """What the schemas under `root` break for a build on the ones in `before`, each by its own document's rule."""
    old, new = contracts(before), contracts(root / "schemas")
    return [f"{service}: {line}" for service, was in old.items()
            for line in (breaks(was, new[service], about(service)) if service in new else ["its contract is gone"])]
