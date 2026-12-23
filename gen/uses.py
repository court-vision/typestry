"""
Which messages a reader uses, from its own code. The reader's CI runs it through uses/action.yml, from a fresh
clone of the registry:

    python -m gen uses <reader> <its checkout> [--check-only]

It looks for the names of the package that the reader pins (Go's `backend.SchedulePickup`, Python's
`features.LEAGUE_VALUES`, TypeScript's imports), or of the file that it writes for itself (`python -m gen types`), and
puts what they stand for on the registry's branch uses/<reader>, as uses/<reader>.json. The page that shows the
messages reads it there (catalog.py). A change to it asks nobody for anything, so it needs no pull request.

The registry is public and its readers aren't: what is written down is a contract's own names and the commit pinned,
and never a file's name or a line of code. Tests don't count. A Go repo has a program per folder of its own, so what
each may read is told apart, by the packages it is built from; any other repo is one program, by the reader's name.

--check-only, for a pull request or a run with no key, only says what it found.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import tempfile
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator, Optional

from gen.contract import Contract, ContractError, read
from gen.documents import DOCUMENTS, about
from gen.generate import WRITERS
from gen.publish import git, say

ELSEWHERE = {".git", ".venv", "venv", "node_modules", "vendor", "testdata", "tests", "__tests__", "dist", ".next", "typings"}
GO, ARCHIVE = r"github\.com/court-vision/typestry/go", r"github\.com/court-vision/typestry/archive/([0-9a-f]{7,40})"
OWN = re.compile(r"// Generated from ([a-z][a-z0-9-]*)'s contract by typestry")

# A Go or TypeScript comment, and a string, which may hold what looks like one.
QUIET = re.compile(r"""//[^\n]*|/\*.*?\*/|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)""", re.S)


@dataclass
class Program:
    """One program of the reader's: by document, the types and calls that its code names."""

    name: str
    names: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))


def bare(source: str) -> str:
    """The code without its comments."""
    return QUIET.sub(lambda found: found.group(1) or " ", source)


def files(root: Path, *endings: str) -> Iterator[Path]:
    """The reader's own source: no tests, and nothing it installed or built."""
    for path in sorted(root.iterdir()):
        if path.is_dir() and not path.is_symlink():
            if path.name not in ELSEWHERE:
                yield from files(path, *endings)
        elif path.name.endswith(endings) and not re.search(r"_test\.go$|^test_.*\.py$|^conftest\.py$|\.(test|spec)\.tsx?$", path.name):
            yield path


def pin(root: Path) -> Optional[str]:
    """The commit of the registry that a reader pins, in whichever file its language has that in."""
    for name in ("go.mod", "package.json", "pyproject.toml", *sorted(p.name for p in root.glob("requirements*.txt"))):
        text = (root / name).read_text(encoding="utf-8") if (root / name).exists() else ""
        if found := re.search(rf"^(?:require)?\s*{GO} v\S+-([0-9a-f]{{12}})\b", text, re.M) or re.search(ARCHIVE, text):
            return git("rev-parse", "-q", "--verify", f"{found[1]}^{{commit}}", ok=True) or found[1]
    return None


class Pinned:
    """The contracts as the reader's pinned commit has them, by the name of each one's package or module. A reader that
    pins none has none."""

    def __init__(self, sha: Optional[str], language: str) -> None:
        self.contracts: dict[str, tuple[Contract, dict[str, list[str]]]] = {}
        for service in DOCUMENTS:
            text = git("show", f"{sha}:schemas/{service}.json", ok=True) if sha else None
            if text and language in about(service).languages:
                contract = read(service, json.loads(text))
                self.contracts[Path(WRITERS[language].path(contract)).name.split(".")[0]] = contract, WRITERS[language].names(contract)

    def note(self, program: Program, module: str, name: str) -> None:
        """What a name in the reader's code stands for, if it is one of the module's."""
        if module in self.contracts:
            contract, names = self.contracts[module]
            program.names[contract.service].update(names.get(name, ()))


def python(root: Path, reader: str, pinned: Pinned) -> list[Program]:
    program = Program(reader)
    for path in files(root, ".py"):
        source = path.read_text(encoding="utf-8")
        if "typestry" not in source:
            continue
        tree, called = ast.parse(source), {}       # what a name of this file's is: a module of typestry's
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == "typestry" and not node.level:
                called |= {a.asname or a.name: a.name for a in node.names}
            elif isinstance(node, ast.Import):
                called |= {a.asname or a.name: a.name.removeprefix("typestry.") for a in node.names if a.name.startswith("typestry.")}
            elif isinstance(node, ast.ImportFrom) and (node.module or "").startswith("typestry.") and not node.level:
                for a in node.names:
                    pinned.note(program, node.module.removeprefix("typestry."), a.name)
        quoted = [ast.parse(n.value, mode="eval") for n in ast.walk(tree) if isinstance(n, ast.Constant) and _expression(n.value)]
        for node in (n for part in (tree, *quoted) for n in ast.walk(part)):
            if isinstance(node, ast.Attribute) and (module := called.get(ast.unparse(node.value))):
                pinned.note(program, module, node.attr)
    return [program]


def _expression(text: object) -> bool:
    """Whether a string may be a type in quotes, which Python has for a name that comes later."""
    if not isinstance(text, str) or not re.fullmatch(r"[\w.\[\], |]+", text) or "." not in text:
        return False
    try:
        return bool(ast.parse(text, mode="eval"))
    except SyntaxError:
        return False


def go(root: Path, reader: str, pinned: Pinned) -> list[Program]:
    module = re.search(r"^module (\S+)", (root / "go.mod").read_text(encoding="utf-8"), re.M)[1]
    packages: dict[str, Program] = {}
    imports: dict[str, set[str]] = defaultdict(set)
    mains: dict[str, str] = {}
    for path in files(root, ".go"):
        code, folder = bare(path.read_text(encoding="utf-8")), path.parent.relative_to(root).as_posix()
        package = f"{module}/{folder}".removesuffix("/.")
        program = packages.setdefault(package, Program(package))
        if re.search(r"^package main\b", code, re.M):
            mains[package] = reader if folder == "." else path.parent.name
        for block in re.findall(r"^import\s*(\([^)]*\)|[^\n]*)", code, re.M):
            for alias, target in re.findall(r'([\w.]+[ \t]+)?"([^"\n]+)"', block):
                imports[package].add(target)
                if found := re.fullmatch(rf"{GO}/(\w+)", target):
                    for name in re.findall(rf"\b{alias.strip() or found[1]}\.([A-Z]\w*)", code):
                        pinned.note(program, found[1], name)
    programs = []
    for main, name in mains.items():
        built, todo = set(), [main]
        while todo:
            if (package := todo.pop()) not in built and package in packages:
                built.add(package)
                todo += imports[package]
        programs.append(Program(name))
        for package in built:
            for service, names in packages[package].names.items():
                programs[-1].names[service] |= names
    return programs


def typescript(root: Path, reader: str, pinned: Pinned) -> list[Program]:
    program = Program(reader)
    code = {path: bare(path.read_text(encoding="utf-8")) for path in files(root, ".ts", ".tsx")}
    own = {}       # the files it writes for itself: the document of each, and what the names in it stand for
    for path in code:
        with path.open(encoding="utf-8") as text:
            if found := OWN.match(text.readline()):
                own[path] = found[1], _index(code[path])
    for path, text in code.items():
        if path in own:
            continue
        for what, source in re.findall(r"""\b(?:import|export)\s+(?:type\s+)?(\{[^}]*\}|\*\s+as\s+\w+)\s+from\s+["']([^"']+)["']""", text):
            names = {re.sub(r"^type\s+", "", re.split(r"\s+as\s+", a.strip())[0]) for a in what.strip("{} \n").split(",")}
            if star := re.fullmatch(r"\*\s+as\s+(\w+)", what):
                names = set(re.findall(rf"\b{star[1]}\.(\w+)", text))
            if source.startswith("typestry/"):
                for name in names:
                    pinned.note(program, source.removeprefix("typestry/"), name)
            elif file := next((f for f in own if _is(f, source, path, root)), None):
                service, index = own[file]
                for name in names:
                    program.names[service].update(index.get(name, ()))
                for table, key in _looked_up(text):
                    program.names[service].update(index.get(f"{table}[{key}]", ()))
    return [program]


def _is(file: Path, source: str, importer: Path, root: Path) -> bool:
    """Whether an import is of a file: by its path from the importer, or from a root that tsconfig calls @."""
    file = file.with_name(re.sub(r"(\.d)?\.tsx?$", "", file.name))
    if source.startswith("."):
        return (importer.parent / source).resolve() == file.resolve()
    return source.startswith("@/") and file.relative_to(root).as_posix().endswith(source.removeprefix("@"))


def _index(code: str) -> dict[str, list[str]]:
    """What a file written by `python -m gen types` calls things: each type, and what its two indexes have."""
    types, _, indexes = code.partition("export interface components {")
    schemas, _, routes = indexes.partition("export interface routes {")
    found = {name: [name] for name in re.findall(r"^export (?:interface|type) (\w+)", types, re.M)}
    found |= {f"schemas[{source}]": [name] for source, name in re.findall(r'^    "([^"]+)": (\w+);', schemas, re.M)}
    return found | {f"routes[{at}]": [at] for at in re.findall(r'^  "([A-Z]+ /[^"]*)": \{', routes, re.M)}


def _looked_up(code: str) -> Iterator[tuple[str, str]]:
    """Each use of the two indexes: components["schemas"]["Week"], through a name for its first half too, and
    routes["GET /week"]."""
    short = re.findall(r"""\btype\s+(\w+)\s*=\s*components\[["']schemas["']\]\s*;?\s*$""", code, re.M)
    tables = "|".join([r"""components\[["']schemas["']\]""", *short])
    for key in re.findall(rf"""(?<![\w.])(?:{tables})\[["']([^"']+)["']\]""", code):
        yield "schemas", key
    for key in re.findall(r"""(?<![\w.])routes\[["']([^"']+)["']\]""", code):
        yield "routes", key


READ = {"go": go, "python": python, "typescript": typescript}


def uses(reader: str, root: Path) -> dict:
    """What uses/<reader>.json says."""
    languages = {language for d in DOCUMENTS.values() if (language := d.readers.get(reader))}
    if not languages:
        raise ContractError(f"{reader} reads nothing here, by gen/documents.py. Add it to the readers of what it does")
    sha, programs = pin(root), {}
    for language in sorted(languages):
        for program in READ[language](root, reader, Pinned(sha, language)):
            for service, names in program.names.items():
                programs.setdefault(program.name, {}).setdefault(service, set()).update(names)
    if missing := sorted({s for found in programs.values() for s, names in found.items() if names and reader not in about(s).readers}):
        raise ContractError(f"{reader} reads {' and '.join(missing)}, and gen/documents.py doesn't say so")
    return {"reader": reader, "programs": [
        {"name": name, "reads": [{"document": service, "pinned": sha if about(service).pinned else None, "names": sorted(names)}
                                 for service, names in sorted(found.items()) if names]}
        for name, found in sorted(programs.items()) if any(found.values())]}


def put(reader: str, text: str) -> bool:
    """Commit the file to the registry's branch uses/<reader>, which holds nothing else. Whether it had to."""
    branch, path = f"uses/{reader}", f"uses/{reader}.json"
    there = git("rev-parse", "-q", "--verify", f"origin/{branch}", ok=True)
    if there and git("show", f"{there}:{path}", ok=True) == text.strip():
        return False
    with tempfile.TemporaryDirectory() as folder:
        git("worktree", "add", "-q", *(("--detach", folder, there) if there else ("--orphan", "-b", branch, folder)))
        (Path(folder) / path).parent.mkdir(exist_ok=True)
        (Path(folder) / path).write_text(text, encoding="utf-8")
        git("-C", folder, "add", path)
        git("-C", folder, "commit", "-q", "-m", f"What {reader} uses")
        git("-C", folder, "push", "-q", "origin", f"HEAD:refs/heads/{branch}")
        git("worktree", "remove", "--force", folder)
    return True


def main(argv: list[str]) -> int:
    args = argparse.ArgumentParser(prog="python -m gen uses", description=__doc__,
                                   formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("reader")
    args.add_argument("source", type=Path)
    args.add_argument("--check-only", action="store_true")
    got = args.parse_args(argv)
    found = uses(got.reader, got.source.resolve())
    for program in found["programs"]:
        for reads in program["reads"]:
            say(f"{program['name']} uses {len(reads['names'])} name{'' if len(reads['names']) == 1 else 's'} of the {reads['document']} contract"
                + (f", as of {reads['pinned'][:7]}." if reads["pinned"] else ", from a file of its own."))
    read_here = {reads["document"] for program in found["programs"] for reads in program["reads"]}
    if unused := [name for name, about in DOCUMENTS.items() if got.reader in about.readers and name not in read_here]:
        say(f"It uses nothing of {' or '.join(unused)}, which gen/documents.py has it read.")
    if got.check_only:
        return 0
    text = json.dumps(found, indent=1) + "\n"
    say(f"The registry {'has it now' if put(got.reader, text) else 'had it already'}, on `uses/{got.reader}`.")
    return 0
