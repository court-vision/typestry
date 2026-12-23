"""
Which fields of the registry's messages a Python repo reads, and which it fills in, as pyright sees its code.

pyright won't list them, but it can be asked what type it takes an expression to have. So this has it check a copy of
the code where each place that names a field asks: `week["games"]` becomes `reveal_type(week, …)["games"]`, and so do
`.get("games")`, `"games" in week` and a dict that is written out. The answer is passed through, so that the code
around it means what it did.
"""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Iterable, Iterator, NamedTuple, Optional

PYRIGHT = "pyright==1.1.414"
OURS = "Typestry__"          # how a message's name starts in the copy, where the repo may have one of its own by that name
PACKAGE = Path(__file__).resolve().parents[2] / "python" / "typestry" / "__init__.py"
METHODS = {"get": ("read",), "pop": ("read",), "setdefault": ("read", "sent")}
EMPTY = {"TypedDict", "BaseModel", "NamedTuple", "Protocol", "Generic", "ABC", "Enum", "object"}       # to build on, with no field


class Module(NamedTuple):
    """One of the registry's, as the repo pins it: what it says, and the fields of each message in it."""

    text: str
    messages: dict[str, set[str]]


class Place(NamedTuple):
    """An expression whose type is asked for, and why: a field that is "read" of it or "sent" in it, by name. Some
    questions are half of one, by where that is: what a variable names, "read_at" or "sent_at", and that "key"; what is
    spread "in" a dict, and what is "spread" there."""

    of: ast.expr
    why: str
    names: str


def fields(root: Path, sources: list[Path], modules: dict[str, Module]) -> dict:
    """By module, message, and "read" or "sent": the fields."""
    known = {key for module in modules.values() for keys in module.messages.values() for key in keys}
    found: dict = {name: defaultdict(lambda: defaultdict(set)) for name in modules}
    with tempfile.TemporaryDirectory() as folder:
        copy, tool = Path(folder).resolve() / "code", Path(folder).resolve() / "tool"
        for path in sources:
            _write(copy / path.relative_to(root), asking(path.read_text(encoding="utf-8"), known))
        if (root / "typings").is_dir():
            shutil.copytree(root / "typings", copy / "typings")
        shutil.copy(PACKAGE, _folder(copy / "typestry"))
        for name, module in modules.items():
            _write(copy / "typestry" / f"{name}.py", marked(name, module))
        answers = ask(copy, tool)
    own = written(ast.parse(path.read_text(encoding="utf-8")) for path in sources)
    for (why, names), types in answers.items():
        for module, message in _messages(types):
            has = modules[module].messages[message]
            if why in ("read", "sent"):
                found[module][message][why] |= has & set(names.split())
            elif why in ("read_at", "sent_at"):       # any of its fields, when the key may be any text
                found[module][message][why[:4]] |= has & set(re.findall(r"'(\w+)'", " ".join(answers.get(("key", names), ())))) or has
            elif why == "into":     # f(**week): the fields that it has, or any when it isn't a class of the repo's own
                found[module][message]["read"] |= has if (into := own.get(names)) is None else has & into
            elif why == "in":
                for other, spread in _messages(answers.get(("spread", names), set())):
                    found[other][spread]["read"] |= has & modules[other].messages[spread]
                    found[module][message]["sent"] |= has & modules[other].messages[spread]
                for name in _names(answers.get(("spread", names), set())) & own.keys():
                    found[module][message]["sent"] |= has if own[name] is None else has & own[name]
    return found


def written(trees: Iterable[ast.Module]) -> dict[str, Optional[set[str]]]:
    """The fields of each class that the repo writes, with those it has from the classes it builds on. None if one of them
    isn't the repo's, so that it may have any."""
    fields, on = defaultdict(set), defaultdict(set)
    for node in (n for tree in trees for n in ast.walk(tree) if isinstance(n, ast.ClassDef)):
        fields[node.name] |= {n.target.id for n in node.body if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)}
        on[node.name] |= {ast.unparse(base).split("[")[0].split(".")[-1] for base in node.bases} - EMPTY

    def line(name: str, met: set[str]) -> set[str]:
        """The class, and each that it builds on."""
        met.add(name)
        for base in on.get(name, set()) - met:
            line(base, met)
        return met

    lines = {name: line(name, set()) for name in fields}
    return {name: set().union(*(fields[one] for one in all_of)) if all_of <= fields.keys() else None for name, all_of in lines.items()}


def _folder(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def _write(path: Path, text: str) -> None:
    (_folder(path.parent) / path.name).write_text(text, encoding="utf-8")


def marked(name: str, module: Module) -> str:
    """The module, with names for its messages that nothing else has."""
    text = module.text
    for message in module.messages:
        ours = f"{OURS}{name}__{message}"
        text = text.replace(f"\nclass {message}(", f"\nclass {ours}(", 1).replace(
            f'\n{message} = TypedDict("{message}", ', f'\n{ours} = TypedDict("{ours}", ', 1)
    return text + "".join(f"\n{message} = {OURS}{name}__{message}" for message in module.messages) + "\n"


def _names(types: set[str]) -> set[str]:
    """The name of each type that an expression may be, and not of those inside what it may be."""
    names = set()
    for text in types:
        while (less := re.sub(r"\[[^\[\]]*\]", "", text)) != text:
            text = less
        names |= set(text.split(" | "))
    return names


def _messages(types: set[str]) -> list[tuple[str, str]]:
    """The module and the name of each message of the registry's that an expression may be."""
    return [(found[1], found[2]) for name in sorted(_names(types)) if (found := re.fullmatch(rf"{OURS}(\w+?)__(\w+)", name))]


def asking(source: str, known: set[str]) -> str:
    """The code, with a question at each place that names one of these fields."""
    lines, starts = source.encode().splitlines(keepends=True), [0]
    for line in lines:
        starts.append(starts[-1] + len(line))
    put = []
    for place in places(ast.parse(source), known):
        put.append((starts[place.of.lineno - 1] + place.of.col_offset, 1, "reveal_type("))
        put.append((starts[place.of.end_lineno - 1] + place.of.end_col_offset, 0, f", expected_text='{place.why} {place.names}')"))
    text = source.encode()
    for at, _, words in sorted(put, key=lambda one: one[:2], reverse=True):     # from the end, so that what is before stays put
        text = text[:at] + words.encode() + text[at:]
    return text.decode()


def places(tree: ast.Module, known: set[str]) -> Iterator[Place]:
    nodes = list(ast.walk(tree))
    held = {n.id for n in nodes if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)} | {n.arg for n in nodes if isinstance(n, ast.arg)}
    types = {id(part) for n in nodes for one in (getattr(n, "annotation", None), getattr(n, "returns", None), *getattr(n, "bases", ()))
             if one for part in ast.walk(one)}

    done = {ast.Load: ("read",), ast.Store: ("sent",), ast.Del: ("read",)}
    both = {id(n.target): ("read", "sent") for n in nodes if isinstance(n, ast.AugAssign)}      # week["score"] += 1

    def at(of: ast.expr, key: ast.expr, whys: Iterable[str] = ("read",)) -> Iterator[Place]:
        """What is asked of `of[key]`, and of each other way to say it."""
        if _text(key) in known:
            yield from (Place(of, why, _text(key)) for why in whys)
        elif _worked_out(key, held):
            where = f"{key.lineno}:{key.col_offset}"
            yield from (Place(of, f"{why}_at", where) for why in whys)
            yield Place(key, "key", where)

    for node in nodes:
        if isinstance(node, ast.Call):
            for one in node.keywords:
                if one.arg is None:
                    yield Place(one.value, "into", ast.unparse(node.func).split(".")[-1])
        if isinstance(node, ast.Subscript):
            if id(node) not in types and ast.unparse(node.value).split(".")[-1] != "Literal":
                yield from at(node.value, node.slice, both.get(id(node), done[type(node.ctx)]))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in METHODS and node.args:
            yield from at(node.func.value, node.args[0], METHODS[node.func.attr])
        elif isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], (ast.In, ast.NotIn)):
            yield from at(node.comparators[0], node.left)
        elif isinstance(node, ast.Dict):
            for key, value in zip(node.keys, node.values):
                if key is None:
                    yield Place(node, "in", f"{value.lineno}:{value.col_offset}")
                    yield Place(value, "spread", f"{value.lineno}:{value.col_offset}")
            if names := [_text(key) for key in node.keys if _text(key) in known]:
                yield Place(node, "sent", " ".join(names))


def _worked_out(key: ast.expr, held: set[str]) -> bool:
    """Whether a key is a value that the code has, and not a type, which is in brackets too (`list[Week]`)."""
    if isinstance(key, (ast.IfExp, ast.Call, ast.JoinedStr)):
        return True
    while isinstance(key, (ast.Attribute, ast.Subscript)):
        key = key.value
    return isinstance(key, ast.Name) and key.id in held


def _text(node: Optional[ast.expr]) -> str:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else ""


def ask(copy: Path, tool: Path) -> dict[tuple[str, str], set[str]]:
    """What pyright says to each question: by why and the names, the types."""
    _write(copy / "pyrightconfig.json", json.dumps(
        {"typeCheckingMode": "off", "reportGeneralTypeIssues": "error", "reportMissingImports": "error",
         "pythonVersion": "%d.%d" % sys.version_info[:2]}))
    if not importlib.util.find_spec("pyright"):
        got = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check", "--target", tool, PYRIGHT],
                             capture_output=True, text=True)
        if got.returncode:
            raise RuntimeError(f"pip said: {got.stderr.strip()[-2000:]}")
    run = subprocess.run([sys.executable, "-m", "pyright", "--outputjson", "--pythonpath", sys.executable, "-p", copy],
                         env={**os.environ, "PYTHONPATH": str(tool)}, capture_output=True, text=True)
    if not run.stdout.startswith("{"):
        raise RuntimeError(f"pyright said: {(run.stdout + run.stderr).strip()[-2000:]}")
    said = defaultdict(set)
    for one in json.loads(run.stdout)["generalDiagnostics"]:
        if one.get("rule") == "reportMissingImports":       # and whatever comes from there would be lost sight of
            raise RuntimeError(one["message"])
        if found := re.fullmatch(r'Type text mismatch; expected "(\w+) ([^"]*)" but received "(.*)"', one["message"], re.S):
            why, names, types = found.groups()
            said[why, f"{one['file']}:{names}" if ":" in names else names].add(types)
    return said
