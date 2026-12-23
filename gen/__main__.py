"""
    python -m gen                     write every language's types from schemas/, for the registry that typestry.toml
                                      says this is (documents.py)
    python -m gen --check             exit 1 if one is behind its schema (CI)
    python -m gen breaks <folder>     exit 1 and a line for each change since the schemas in <folder>
                                      that an older build can't take (CI, against the pull request's base)
    python -m gen publish ...         put a service's new contract in the registry (publish.py)
    python -m gen uses ...            say which messages a reader's code uses (uses.py)
    python -m gen types <document> [--service <service>] --to <file>
                                      write one document's TypeScript to a file of the reader's own, with every
                                      type by its name in the API at the end (typescript.py's drop_in). No
                                      --service: the page and the API it calls are one repo's, so nobody else's
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from gen import publish, typescript, uses
from gen.contract import ContractError, read
from gen.documents import HOME as ROOT, NAME, about
from gen.generate import generate, since


def types(argv: list[str]) -> int:
    args = argparse.ArgumentParser(prog="python -m gen types")
    args.add_argument("document", type=Path)
    args.add_argument("--service", help=f"which of {NAME}'s documents it is, if it is one")
    args.add_argument("--to", type=Path, required=True)
    got = args.parse_args(argv)
    if got.service and "typescript" not in about(got.service).languages:
        raise ContractError(f"{got.service} has no readers in TypeScript, by {NAME}")
    document = json.loads(got.document.read_text(encoding="utf-8"))
    got.to.write_text(typescript.drop_in(read(got.service or "api", document), shared=bool(got.service)), encoding="utf-8")
    return 0


def main(args: list[str]) -> int:
    try:
        if args[:1] == ["publish"]:
            return publish.main(args[1:])
        if args[:1] == ["uses"]:
            return uses.main(args[1:])
        if args[:1] == ["types"]:
            return types(args[1:])
        if args == []:
            for file in generate(ROOT):
                print(f"{'wrote' if (ROOT / file).exists() else 'removed'} {file}")
            return 0
        if args == ["--check"]:
            behind = generate(ROOT, check=True)
            for file in behind:
                print(f"{file} is behind its schema: run python -m gen")
            return 1 if behind else 0
        if len(args) == 2 and args[0] == "breaks":
            found = since(Path(args[1]), ROOT)
            print(*found, sep="\n")
            return 1 if found else 0
    except ContractError as exc:
        print(exc, file=sys.stderr)
        return 1
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
