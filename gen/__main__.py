"""
    python -m gen                     write every language's types from schemas/
    python -m gen --check             exit 1 if one is behind its schema (CI)
    python -m gen breaks <folder>     exit 1 and a line for each change since the schemas in <folder>
                                      that an older build can't take (CI, against the pull request's base)
    python -m gen publish ...         put a service's new contract in the registry (publish.py)
"""

from __future__ import annotations

import sys
from pathlib import Path

from gen import publish
from gen.contract import ContractError
from gen.generate import generate, since

ROOT = Path(__file__).resolve().parent.parent


def main(args: list[str]) -> int:
    try:
        if args[:1] == ["publish"]:
            return publish.main(args[1:])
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
