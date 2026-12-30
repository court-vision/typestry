"""
Which messages a reader uses, and which of their fields, from its own code. The reader's CI runs it through
uses/action.yml, which finds them, and tell/action.yml, which puts them in the registry, each from a fresh clone of that:

    python -m gen uses <reader> <its checkout> [--check-only | --to <file>]
    python -m gen uses <reader> --put <file>

It looks for the names of the package that the reader pins (Go's `billing.Invoice`, Python's
`billing.SEND_INVOICE`, TypeScript's imports), or of the files that it writes for itself (`python -m gen types`), and
puts what they stand for on the registry's branch uses/<reader>, as uses/<reader>.json. The page that shows the
messages reads it there (catalog.py), and so does the check that nothing in use is taken away (readers.py). A change to
it asks nobody for anything, so it needs no pull request.

A name may be all that code says of a message, and says nothing of its fields. Those are found by the reader's own type
checker, in a minute or so (fields/). When that can't run, because something isn't installed, the report has the names
alone: a reader's CI isn't there to test this. So a report says which documents it "searched" for, and of any other that
it may use whatever there is.

The registry is public and its readers aren't: what is written down is a contract's own names, the commit pinned and
when the code was committed, and never a file's name or a line of code. Tests don't count. A Go repo has a program per
folder of its own, so what each may read is told apart, by the packages it is built from. A Rust one has a program per crate
that wrote itself a file. Either is called by its folder. Any other repo is one program, by the reader's name.

--check-only, for a pull request, only says what it found, and looks for no fields. --to writes the report to a file, and
--put puts that in the registry. The type checker is the reader's own, and so is what it installed, which could take the
registry's key from any job that it runs in: so the two are jobs of their own, and only the second has the key.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import tempfile
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterable, Iterator, Optional

from gen import fields
from gen.contract import Contract, ContractError, Message, read
from gen.documents import DOCUMENTS, NAME, REGISTRY, about
from gen.generate import WRITERS
from gen.publish import git, say
from gen.typescript import CALLER

ELSEWHERE = {".git", ".venv", "venv", "node_modules", "vendor", "testdata", "tests", "__tests__", "e2e", "dist", ".next", "typings"}
REPO, PACKAGE = f"github.com/{REGISTRY.repo}", REGISTRY.package
GO, ARCHIVE = re.escape(f"{REPO}/go"), re.escape(f"{REPO}/archive/") + "([0-9a-f]{7,40})"
OWN = re.compile(r"// Generated from ([a-z][a-z0-9-]*)'s contract by typestry")

# A Go or TypeScript comment, and a string, which may hold what looks like one.
QUIET = re.compile(r"""//[^\n]*|/\*.*?\*/|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)""", re.S)
# What is no code in Rust: those, a string that is raw or goes on for lines, and a character, which a lifetime isn't.
SAID = re.compile(r"""//[^\n]*|/\*.*?\*/|\bb?r(#*)".*?"\1|"(?:\\.|[^"\\])*"|'(?:\\.[^'\n]*|[^\\'])'""", re.S)


@dataclass
class Program:
    """One program of the reader's: by document, the types and calls that its code names, and the fields it "read"s and
    "sent" of each message."""

    name: str
    names: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    packages: set[str] = field(default_factory=set)        # what a Go one is built from
    fields: dict[str, dict[str, dict[str, set[str]]]] = field(default_factory=lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(set))))

    def uses(self, document: str, message: str, found: dict[str, Iterable[str]]) -> None:
        for how, names in found.items():
            self.fields[document][message][how].update(names)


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
            if text and language in WRITERS and language in about(service).languages:
                contract = read(service, json.loads(text))
                self.contracts[Path(WRITERS[language].path(contract)).name.split(".")[0]] = contract, WRITERS[language].names(contract)

    def note(self, program: Program, module: str, name: str) -> None:
        """What a name in the reader's code stands for, if it is one of the module's."""
        if module in self.contracts:
            contract, names = self.contracts[module]
            program.names[contract.service].update(names.get(name, ()))

    def uses(self, program: Program, module: str, found: dict[str, dict[str, Iterable[str]]]) -> None:
        """The fields found of a module's messages, by the contract's own name for each."""
        contract, names = self.contracts[module]
        for name, hows in found.items():
            for message in (contract.types.get(one) for one in names.get(name, ())):
                if isinstance(message, Message):
                    program.uses(contract.service, message.name, {how: set(those) & message.fields.keys() for how, those in hows.items()})


def python(root: Path, reader: str, pinned: Pinned) -> list[Program]:
    program = Program(reader)
    for path in files(root, ".py"):
        source = path.read_text(encoding="utf-8")
        if PACKAGE not in source:
            continue
        tree, called = ast.parse(source), {}       # what a name of this file's is: a module of the package's
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == PACKAGE and not node.level:
                called |= {a.asname or a.name: a.name for a in node.names}
            elif isinstance(node, ast.Import):
                called |= {a.asname or a.name: a.name.removeprefix(f"{PACKAGE}.") for a in node.names if a.name.startswith(f"{PACKAGE}.")}
            elif isinstance(node, ast.ImportFrom) and (node.module or "").startswith(f"{PACKAGE}.") and not node.level:
                for a in node.names:
                    pinned.note(program, node.module.removeprefix(f"{PACKAGE}."), a.name)
        quoted = [ast.parse(n.value, mode="eval") for n in ast.walk(tree) if isinstance(n, ast.Constant) and _expression(n.value)]
        for node in (n for part in (tree, *quoted) for n in ast.walk(part)):
            if isinstance(node, ast.Attribute) and (module := called.get(ast.unparse(node.value))):
                pinned.note(program, module, node.attr)
    return [program]


def python_fields(root: Path, programs: list[Program], pinned: Pinned) -> None:
    if not pinned.contracts:
        return
    modules = {module: fields.Module(WRITERS["python"].write(contract), {m.name: set(m.fields) for m in contract.all(Message)})
               for module, (contract, _) in pinned.contracts.items()}
    for module, found in fields.python(root, list(files(root, ".py")), modules).items():
        pinned.uses(programs[0], module, found)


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
        programs.append(Program(name, packages=built))
        for package in built:
            for service, names in packages[package].names.items():
                programs[-1].names[service] |= names
    return programs


def go_fields(root: Path, programs: list[Program], pinned: Pinned) -> None:
    for package, used in fields.go(root, f"{REPO}/go").items():
        for module, found in used.items():
            for program in programs:
                if package in program.packages and module in pinned.contracts:
                    pinned.uses(program, module, found)


def typescript(root: Path, reader: str, pinned: Pinned) -> list[Program]:
    program = Program(reader)
    code = {path: bare(path.read_text(encoding="utf-8")) for path in files(root, ".ts", ".tsx")}
    own = {path: (service, _index(code[path])) for path, service in _own(code).items()}      # and what the names in each stand for
    for path, text in code.items():
        if path in own:
            continue
        for what, source in re.findall(r"""\b(?:import|export)\s+(?:type\s+)?(\{[^}]*\}|\*\s+as\s+\w+)\s+from\s+["']([^"']+)["']""", text):
            names = {re.sub(r"^type\s+", "", re.split(r"\s+as\s+", a.strip())[0]) for a in what.strip("{} \n").split(",")}
            if star := re.fullmatch(r"\*\s+as\s+(\w+)", what):
                names = set(re.findall(rf"\b{star[1]}\.(\w+)", text))
            if source.startswith(f"{PACKAGE}/"):
                for name in names:
                    pinned.note(program, source.removeprefix(f"{PACKAGE}/"), name)
            elif file := next((f for f in own if _is(f, source, path, root)), None):
                service, index = own[file]
                for name in names:
                    program.names[service].update(index.get(name, ()))
                for table, key in _looked_up(text):
                    program.names[service].update(index.get(f"{table}[{key}]", ()))
    return [program]


def typescript_fields(root: Path, programs: list[Program], pinned: Pinned) -> None:
    own = _own(files(root, ".ts", ".tsx"))
    installed = {root / "node_modules" / PACKAGE / "ts" / f"{module}.d.ts": module for module in pinned.contracts}
    for file, found in fields.typescript(root, [*own, *installed]).items():
        if file in installed:
            pinned.uses(programs[0], installed[file], found["fields"])
            continue
        programs[0].names[own[file]].update(found["calls"])       # by its address, where no code names it
        for message, hows in found["fields"].items():
            programs[0].uses(own[file], message, hows)


def _own(paths: Iterable[Path]) -> dict[Path, str]:
    """The files that the reader writes for itself (`python -m gen types`): types or calls, and the document of each."""
    found = {}
    for path in paths:
        with path.open(encoding="utf-8") as text:
            if first := OWN.match(text.readline()):
                found[path] = first[1]
    return found


def _is(file: Path, source: str, importer: Path, root: Path) -> bool:
    """Whether an import is of a file: by its path from the importer, from a root that tsconfig calls @, or from the package
    that has it, by the name in its package.json (@its/name)."""
    path = file.with_name(re.sub(r"(\.d)?\.tsx?$", "", file.name))
    if source.startswith("."):
        return (importer.parent / source).resolve() == path.resolve()
    if not (inside := re.fullmatch(r"(@(?:[\w.-]+/[\w.-]+)?)(/.+)", source)):
        return False
    package, name = _package(file, root) if inside[1] != "@" else (root, "@")
    return name == inside[1] and f"/{path.relative_to(package).as_posix()}".endswith(inside[2])


def _package(file: Path, root: Path) -> tuple[Path, Optional[str]]:
    """The package of the reader's that a file is in: its folder, and what it is called."""
    folder = next((f for f in file.parents if f == root or (f / "package.json").exists()), root)
    about = folder / "package.json"
    return folder, json.loads(about.read_text(encoding="utf-8")).get("name") if about.exists() else None


def _index(code: str) -> dict[str, list[str]]:
    """What a file written by `python -m gen types` calls things: each type and what its two indexes have, or each call."""
    types, _, indexes = code.partition("export interface components {")
    schemas, _, routes = indexes.partition("export interface routes {")
    found = {name: [name] for name in re.findall(r"^export (?:interface|type) (\w+)", types, re.M)}
    found |= {name: [at] for name, at in re.findall(rf'^export const (\w+) = .*?\b{CALLER}\("([A-Z]+ /[^"]*)"\);', types, re.M)}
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


def rust(root: Path, reader: str, pinned: Pinned) -> list[Program]:
    programs = []
    for crate, own in _crates(root).items():
        at = crate.relative_to(root).as_posix()
        programs.append(Program(reader if crate == root else f"./{at}" if at == reader else at))
        names = {file.stem: fields.marked(file.read_text(encoding="utf-8"), service)[1] for file, service in own.items()}
        for path in files(crate, ".rs"):
            if path not in own and _crate(path, root) == crate:
                for document, name in _imported(SAID.sub(" ", path.read_text(encoding="utf-8")), names):
                    programs[-1].names[document].add(name)
    return programs


def rust_fields(root: Path, programs: list[Program], pinned: Pinned) -> None:
    for program, (crate, own) in zip(programs, _crates(root).items()):
        for document, name, key, hows in fields.rust(root, crate, own):
            program.names[document].add(name)
            if key:
                program.uses(document, name, {how: [key] for how in hows})


def _crates(root: Path) -> dict[Path, dict[Path, str]]:
    """The crates that have files of generated types, and those."""
    found: dict[Path, dict[Path, str]] = defaultdict(dict)
    for file, service in _own(files(root, ".rs")).items():
        found[_crate(file, root)][file] = service
    return found


def _crate(file: Path, root: Path) -> Path:
    """The folder of the crate that a file is in."""
    return next(folder for folder in file.parents if (folder / "Cargo.toml").exists() or folder == root)


def _imported(code: str, names: dict[str, dict[str, tuple[str, str]]]) -> Iterator[tuple[str, str]]:
    """What a file of Rust names of the generated modules, by its paths: `use crate::api::{billing::Invoice, Week as Mine};`,
    `api::Week`, and `billing::Invoice` once that module is in use."""
    trees: list[str] = []
    rest = re.sub(r"\buse\s+([^;]+);", lambda found: trees.append(" ".join(found[1].split())) or " ", code)
    paths = [one for tree in trees for one in _spread(tree)]
    paths += [(tuple(path.split("::")), "") for path in re.findall(r"\w+(?:::\w+)+", rest)]
    called = {module: (module, "") for module in names}        # what one is called here: whose names, and how those start
    for path, alias in paths:
        at = next((n for n, part in enumerate(path) if part in called), len(path))
        if left := path[at + 1:]:
            module, start = called[path[at]]
            if left[-1] == "*":
                start += "".join(f"{part}::" for part in left[:-1])
                yield from (names[module][name] for name in names[module] if name.startswith(start) and re.search(rf"\b{name[len(start):]}\b", rest))
            else:
                whole = [start + "::".join(left[:n + 1]) for n in range(len(left))]
                yield from (names[module][name] for name in whole if name in names[module])
                if alias and any(name.startswith(f"{whole[-1]}::") for name in names[module]):
                    called[alias] = module, f"{whole[-1]}::"
        elif at < len(path) and alias:
            called[alias] = called[path[at]]


def _spread(tree: str, before: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], str]]:
    """Each path of a `use`, and what it is called from there on."""
    head, inside = re.fullmatch(r"([^{]*)(?:\{(.*)\})?", tree.strip()).groups()
    said, _, alias = head.partition(" as ")
    path = (*before, *(part.strip() for part in said.split("::") if part.strip()))
    if inside is None:
        path = path[:-1] if path and path[-1] == "self" else path
        yield path, alias.strip() or (path or ("",))[-1]
        return
    deep, start = 0, 0
    for at, sign in enumerate(f"{inside},"):
        deep += (sign == "{") - (sign == "}")
        if sign == "," and not deep:
            if inside[start:at].strip():
                yield from _spread(inside[start:at], path)
            start = at + 1


READ = {"go": go, "python": python, "typescript": typescript, "rust": rust}
FIELDS: dict[str, Callable[[Path, list[Program], Pinned], None]] = {
    "go": go_fields, "python": python_fields, "typescript": typescript_fields, "rust": rust_fields}


def uses(reader: str, root: Path, *, inside: bool = True) -> dict:
    """What uses/<reader>.json says. `inside`: with the fields of each message too."""
    languages = {language for d in DOCUMENTS.values() if (language := d.readers.get(reader))}
    if not languages:
        raise ContractError(f"{reader} reads nothing here, by {NAME}. Add it to the readers of what it does")
    reads, searched = {}, []
    for language in sorted(languages):
        sha = pin(root) if language in WRITERS else None        # with no package of its own, it pins none
        pinned = Pinned(sha, language)
        programs, looked = READ[language](root, reader, pinned), inside
        try:
            if inside:
                FIELDS[language](root, programs, pinned)
        except (Exception, SystemExit) as error:      # whatever it is, a reader's own checks aren't the place to fail for it
            say(f"Which fields {reader} uses couldn't be found, so nothing may be taken out of what it reads until they are. {error}")
            looked = False
        if looked:
            searched += [service for service, d in DOCUMENTS.items() if d.readers.get(reader) == language]
        for program in programs:
            for service in program.names.keys() | program.fields.keys():
                messages = {message: {how: sorted(some) for how, some in sorted(hows.items()) if some}
                            for message, hows in sorted(program.fields[service].items()) if any(hows.values())}
                if names := program.names[service] | messages.keys():       # a message may be used without a name, inside another
                    reads.setdefault(program.name, {})[service] = {
                        "document": service, "pinned": sha if about(service).pinned else None, "names": sorted(names),
                        **({"fields": messages} if looked else {})}
    if missing := sorted({s for found in reads.values() for s in found if reader not in about(s).readers}):
        raise ContractError(f"{reader} reads {' and '.join(missing)}, and {NAME} doesn't say so")
    return {"reader": reader, "at": committed(root), "searched": sorted(searched),
            "programs": [{"name": name, "reads": [found[s] for s in sorted(found)]} for name, found in sorted(reads.items())]}


def committed(root: Path) -> Optional[str]:
    """When the reader's code was committed, which is what a report is as of."""
    at = git("-C", str(root), "log", "-1", "--format=%ct", ok=True)
    return datetime.fromtimestamp(int(at), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if at else None


def put(found: dict) -> str:
    """Commit the report to the registry's branch uses/<reader>, which holds nothing else, and say what came of it."""
    branch, path = f"uses/{found['reader']}", f"uses/{found['reader']}.json"
    for last in (False, False, True):
        there = git("rev-parse", "-q", "--verify", f"origin/{branch}", ok=True)
        old = json.loads((there and git("show", f"{there}:{path}", ok=True)) or "{}")
        if old == found:
            return "had it already"
        if (old.get("at") or "") > (found["at"] or ""):      # two runs, and the later code's was the quicker
            return "has it from later code already"
        with tempfile.TemporaryDirectory() as folder:
            git("worktree", "add", "-q", *(("--detach", folder, there) if there else ("--orphan", "-b", branch, folder)))
            (Path(folder) / path).parent.mkdir(exist_ok=True)
            (Path(folder) / path).write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
            git("-C", folder, "add", path)
            git("-C", folder, "commit", "-q", "-m", f"What {found['reader']} uses")
            pushed = git("-C", folder, "push", "-q", "origin", f"HEAD:refs/heads/{branch}", ok=not last)
            git("worktree", "remove", "--force", folder)
            git("branch", "-q", "-D", branch, ok=True)
        if pushed is not None:
            return "has it now"
        git("fetch", "-q", "origin")        # another run got there first
    raise AssertionError("the last push either worked or stopped the run")


def main(argv: list[str]) -> int:
    args = argparse.ArgumentParser(prog="python -m gen uses", description=__doc__,
                                   formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("reader")
    args.add_argument("source", type=Path, nargs="?")
    what = args.add_mutually_exclusive_group()
    what.add_argument("--check-only", action="store_true")
    what.add_argument("--to", type=Path)
    what.add_argument("--put", type=Path)
    got = args.parse_args(argv)
    if bool(got.source) == bool(got.put):
        args.error("it is either a checkout to look through, or a report to put")
    if got.put:
        say(f"The registry {put({**json.loads(got.put.read_text(encoding='utf-8')), 'reader': got.reader})}, on `uses/{got.reader}`.")
        return 0
    found = uses(got.reader, got.source.resolve(), inside=not got.check_only)
    for program in found["programs"]:
        for reads in program["reads"]:
            say(f"{program['name']} uses {len(reads['names'])} name{'' if len(reads['names']) == 1 else 's'} of the {reads['document']} contract"
                + (f", as of {reads['pinned'][:7]}" if reads["pinned"] else ", from a file of its own")
                + (f", and {sum(len(some) for hows in reads['fields'].values() for some in hows.values())} fields." if "fields" in reads else "."))
    read_here = {reads["document"] for program in found["programs"] for reads in program["reads"]}
    if unused := [name for name, about in DOCUMENTS.items() if got.reader in about.readers and name not in read_here]:
        say(f"It uses nothing of {' or '.join(unused)}, which {NAME} has it read.")
    if got.to:
        got.to.write_text(json.dumps(found), encoding="utf-8")
    elif not got.check_only:
        say(f"The registry {put(found)}, on `uses/{got.reader}`.")
    return 0
