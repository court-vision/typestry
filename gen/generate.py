"""
From schemas/<service>.json to every language's files.
"""

from __future__ import annotations

import json
from pathlib import Path

from gen import golang, python, typescript
from gen.changes import breaks
from gen.contract import Contract, ContractError, read

WRITERS = (golang, typescript, python)   # one per language: path(contract) and write(contract)


def contracts(folder: Path) -> dict[str, Contract]:
    return {p.stem: read(p.stem, json.loads(p.read_text())) for p in sorted(folder.glob("*.json"))}


def generate(root: Path, *, check: bool = False) -> list[str]:
    """Write the files that are behind their schema, or with `check` only name them."""
    behind, taken = [], {}
    for contract in contracts(root / "schemas").values():
        for writer in WRITERS:
            path = writer.path(contract)
            if taken.setdefault(path, contract.service) != contract.service:
                raise ContractError(f"{contract.service} and {taken[path]} would both be written to {path}")
            file, text = root / path, writer.write(contract)
            if file.exists() and file.read_text() == text:
                continue
            behind.append(path)
            if not check:
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(text)
    return behind


def since(before: Path, root: Path) -> list[str]:
    """What the schemas under `root` break for a build on the ones in `before`."""
    old, new = contracts(before), contracts(root / "schemas")
    return [f"{service}: {line}" for service, was in old.items()
            for line in (breaks(was, new[service]) if service in new else ["its contract is gone"])]
