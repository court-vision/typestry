"""
What makes the generated types something to install, for each language that someone reads them in: a Go module, an npm
package that has only types, and a Python package with its `Route` (route.py). A reader pins a commit of the registry, so
none of them is ever published anywhere.
"""

from __future__ import annotations

import json
import textwrap
from pathlib import Path

from gen.documents import REGISTRY, Settings

GO = '''module github.com/{repo}/go

go 1.25.0
'''

PYPROJECT = '''# Generated from typestry.toml by python -m gen. Do not edit.
# The Python reader's package: python/{package}, and nothing else of the repo.
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "{package}"
description = "{about}. Pinned by commit, never published."
requires-python = ">=3.12"
dependencies = ["pydantic>=2.11", "typing-extensions>=4.12"]
dynamic = ["version"]      # setup.py

[tool.setuptools]
package-dir = {{ "" = "python" }}
packages = ["{package}"]

[tool.setuptools.package-data]
{package} = ["py.typed"]
'''

SETUP = '''# Generated from typestry.toml by python -m gen. Do not edit.
"""
The Python package's version, made from what is in it. A reader pins a commit, and pip keeps the copy it has
when another commit's package calls itself the same version, so the version has to change with the types.
"""

import hashlib
from pathlib import Path

from setuptools import setup

files = sorted(f for f in (Path(__file__).resolve().parent / "python" / "{package}").iterdir() if f.is_file())
contents = hashlib.sha256(b"".join(f.name.encode() + b"\\0" + f.read_bytes() for f in files))

setup(version=f"0+{{contents.hexdigest()[:12]}}")
'''


def files(registry: Settings = REGISTRY) -> dict[str, str]:
    """Each file and what is in it."""
    languages = {language for document in registry.documents.values() for language in document.languages}
    said = {"repo": registry.repo, "package": registry.package, "about": registry.about}
    found = {}
    if "go" in languages:
        found["go/go.mod"] = GO.format(**said)
    if "typescript" in languages:
        found["package.json"] = json.dumps({
            "name": registry.package, "version": "0.0.0", "description": f"{registry.about}. Pinned by commit, never published.",
            "private": True, "repository": f"github:{registry.repo}", "exports": {"./*": {"types": "./ts/*.d.ts"}},
        }, indent=2, ensure_ascii=False) + "\n"
    if "python" in languages:
        found |= {"pyproject.toml": PYPROJECT.format(**said), "setup.py": SETUP.format(**said),
                  f"python/{registry.package}/__init__.py": python(registry), f"python/{registry.package}/py.typed": ""}
    return found


def python(registry: Settings) -> str:
    """The Python package's own module."""
    about = textwrap.fill(f"{registry.about}, for whoever calls them from Python. A module per document, generated from its "
                          "contract: its messages as TypedDicts, and a `Route` per call it answers.", 110, break_on_hyphens=False)
    route = (Path(__file__).parent / "route.py").read_text(encoding="utf-8").split('"""\n\n', 1)[1]
    return (f'# Generated from typestry.toml and gen/route.py by python -m gen. Do not edit.\n"""\n{about}\n\n'
            f'    from {registry.package} import a_document\n\n'
            f'    answer = a_document.A_ROUTE.read(response.content)      # a type checker knows its fields\n"""\n\n{route}')
