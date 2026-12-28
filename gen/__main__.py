"""
    python -m gen                     write every language's types from schemas/, for the registry that typestry.toml
                                      says this is (documents.py)
    python -m gen --check             exit 1 if one is behind its schema (CI)
    python -m gen breaks <folder>     exit 1 and a line for each change since the schemas in <folder>
                                      that an older build can't take (CI, against the pull request's base)
    python -m gen publish ...         put a service's new contract in the registry (publish.py)
    python -m gen uses ...            say which messages a reader's code uses (uses.py)
    python -m gen types <document> [--service <service>] [--only <name>...] --to <file>
                                      write one document's types to a file of the reader's own: TypeScript, with
                                      every type by its name in the API at the end (typescript.py's drop_in), or
                                      Rust, for a file.rs (rust.py's). --only: these routes and types, and what is
                                      in them. No --service: the reader and the API it calls are one repo's, so
                                      nobody else's
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from gen import publish, rust, typescript, uses
from gen.contract import ContractError, read
from gen.documents import HOME as ROOT, LANGUAGES, NAME, about
from gen.generate import contracts, generate, since, theirs
from gen.needed import hint, run as on_what_is_needed


def types(argv: list[str]) -> int:
    args = argparse.ArgumentParser(prog="python -m gen types")
    args.add_argument("document", type=Path)
    args.add_argument("--service", help=f"which of {NAME}'s documents it is, if it is one")
    args.add_argument("--only", nargs="+", metavar="NAME", help="the routes and types to have there, and what is in them")
    args.add_argument("--to", type=Path, required=True, help="the file for its types: Rust when it is a .rs, or else TypeScript")
    args.add_argument("--calls", type=Path, help="and one for a function per route")
    args.add_argument("--caller", metavar="MODULE", help=f"which those are made by: the module that exports `{typescript.CALLER}`")
    got = args.parse_args(argv)
    if bool(got.calls) != bool(got.caller):
        args.error("--calls and --caller go together")
    language = "rust" if got.to.suffix == ".rs" else "typescript"
    if language == "rust" and got.calls:
        args.error("--calls is TypeScript's: a file of Rust has its routes in it")
    if got.service and language not in about(got.service).languages:
        raise ContractError(f"{got.service} has no readers in {LANGUAGES[language]}, by {NAME}")
    contract = read(got.service or "api", json.loads(got.document.read_text(encoding="utf-8")))
    if got.only:
        contract = contract.only(got.only)
    others = contracts(ROOT / "schemas") if contract.theirs() else {}
    theirs(contract, others, language)
    drop_in = rust.drop_in(contract, others, bool(got.service)) if language == "rust" else typescript.drop_in(contract, bool(got.service))
    written = {got.to: drop_in}
    if got.calls:
        written[got.calls] = typescript.calls(contract, got.caller, shared=bool(got.service))
    for file, text in written.items():
        file.write_text(text, encoding="utf-8")
    return 0


def main(args: list[str]) -> int:
    try:
        if args[:1] in (["publish"], ["uses"]) and (code := on_what_is_needed(args)) is not None:
            return code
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
        print(f"{exc}{hint() if args[:1] in (['publish'], ['uses']) else ''}", file=sys.stderr)
        return 1
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
