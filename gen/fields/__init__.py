"""
Which fields of the registry's messages a reader's code reads, and which it fills in, as its own language's type checker
sees it: one finder per language, which says how it looks. None goes by how a field is spelled, since half of them share
their name with something else, and none has to be told anything by the reader.

Each needs what the reader's own type check does: its dependencies installed, and its language.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

from gen.fields.python import Module, fields as python
from gen.fields.rust import marked, rust

__all__ = ["Module", "go", "marked", "python", "rust", "typescript"]
HERE = Path(__file__).resolve().parent


def go(root: Path, registry: str) -> dict[str, dict[str, dict[str, Any]]]:
    """By package of the reader's, by package of the registry's, by struct: the fields "read" and "sent"."""
    found = _run(root, "go", "run", HERE / "golang.go", registry)
    return {package: {path.rsplit("/", 1)[1]: structs for path, structs in used.items()} for package, used in found.items()}


def typescript(root: Path, files: list[Path]) -> dict[Path, dict[str, Any]]:
    """By file of generated types: the "calls" to its routes, and by interface the "fields" "read" and "sent"."""
    return {Path(file): found for file, found in _run(root, "node", HERE / "typescript.mjs", root, *files).items()}


def _run(root: Path, *command: Any) -> Any:
    done = subprocess.run([str(word) for word in command], cwd=root, capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"{command[0]} said: {done.stderr.strip()[-2000:]}")
    return json.loads(done.stdout)
