"""
Go: go/<package>/<package>.go, one package per contract.

A named id becomes a type of its own (`type TeamID int`), so one can't be passed for another. A set
of words is a string type with a constant per word. A field that may be null is a pointer, left out
when nil if it may be left out (`omitzero`, which keeps an empty list, where `omitempty` drops it). So is a
field that, left out, reads as something else than Go's zero: nil leaves it out. A `row` is
json.RawMessage: passed on unread, every value as it came. So is what Go has no type for: anything at
all, a tuple of different things, and a choice between messages, whose cases are structs of their own for
whoever reads it.
"""

from __future__ import annotations

import json
import re
import textwrap
from dataclasses import replace
from typing import Iterable, Union

from gen.contract import Choice, Command, Contract, Message, Names, Route, Scalar, Shape, Words, sayable
from gen.documents import REGISTRY

INITIALISMS = {word.lower(): word for word in ("ID", "API", "URL", "HTTP", "JSON", *REGISTRY.initialisms)}
KINDS = {"text": "string", "int": "int", "number": "float64", "bool": "bool", "date": "string", "time": "time.Time",
         "row": "json.RawMessage", "any": "json.RawMessage", "words": "string"}
KEYWORDS = ("break case chan const continue default defer else fallthrough for func go goto if import interface map "
            "package range return select struct switch type var").split()


def path(contract: Contract) -> str:
    return f"go/{_package(contract)}/{_package(contract)}.go"


def _package(contract: Contract) -> str:
    return contract.service.replace("-", "")


def name(source: str) -> str:
    """snake_case or CamelCase, as Go writes it: invoice_id and InvoiceId are InvoiceID."""
    parts = re.findall(r"[A-Z]+(?![a-z])|[A-Z][a-z]*|[a-z]+|[0-9]+", source)
    return "".join(INITIALISMS.get(p.lower(), p[0].upper() + p[1:]) for p in parts)


def _param(source: str) -> str:
    go = name(source)
    first = next((up for up in INITIALISMS.values() if go.startswith(up)), go[0])
    param = first.lower() + go[len(first):]
    return f"{param}_" if param in KEYWORDS else param


def _string(text: str) -> str:
    """A string literal. JSON's escapes are Go's too."""
    return json.dumps(text, ensure_ascii=False)


def _comment(text: str, indent: str = "") -> list[str]:
    return [f"{indent}// {line}" for line in textwrap.wrap(text, 100 - len(indent), break_on_hyphens=False)]


def _says(text: str, going: bool, indent: str = "") -> list[str]:
    """What a name's comment says. That it is going away is a paragraph of its own: only then do Go's tools see it."""
    paragraphs = [text, "Deprecated: it is going away." if going else ""]
    said = [_comment(p, indent) for p in paragraphs if p]
    return [line for i, block in enumerate(said) for line in ([f"{indent}//", *block] if i else block)]


def _stop(text: str) -> str:
    return text if not text or text.endswith((".", "?", "!")) else text + "."


def _type(shape: Shape, contract: Contract) -> str:
    """The Go type of a shape; with a pointer when it is an item that may be null."""
    if shape.nullable:
        return _pointer(replace(shape, nullable=False), contract)
    if shape.kind == "list":
        return f"[]{_type(shape.of, contract)}"
    if shape.kind == "map":
        return f"map[{'int' if shape.whole else 'string'}]{_type(shape.of, contract)}"
    if shape.kind == "tuple":
        alike = all(part == shape.parts[0] for part in shape.parts)
        return f"[{len(shape.parts)}]{_type(shape.parts[0], contract)}" if alike else "json.RawMessage"
    return name(shape.name) if shape.kind == "named" else KINDS[shape.kind]


def _pointer(shape: Shape, contract: Contract) -> str:
    """The Go type of a shape that has to have a nil. Lists, maps and raw JSON have one already."""
    go = _type(shape, contract)
    nil = shape.kind in ("list", "map") or go == "json.RawMessage" or isinstance(contract.types.get(shape.name), Choice)
    return go if nil else f"*{go}"


def write(contract: Contract) -> str:
    sayable(contract, "Go")
    top, body = Names("Go"), []
    for t in contract.all(Scalar):
        body += [*_comment(f"{name(t.name)} is {_stop(t.says or 'a plain value')}"),
                 f"type {top(name(t.name), t.name)} {_type(t.shape, contract)}", ""]
    for t in contract.all(Words):
        go = top(name(t.name), t.name)
        body += [*_comment(_stop(f"{go}: {t.says}") if t.says else f"{go} is one of these words."),
                 f"type {go} string", "", "const ("]
        body += _spaced([*_comment(says, "\t"), f'\t{top(go + name(word), f"{t.name} {word}")} {go} = {_string(word)}']
                        for word, says in t.words.items())
        body += [")", ""]
    for t in contract.all(Choice):
        body += _choice(top(name(t.name), t.name), t)
    for t in contract.all(Message):
        body += _message(top(name(t.name), t.name), t, contract)
    body += _commands(contract, top) + _routes(contract, top)

    text = "\n".join(body).rstrip("\n")
    uses = [p for p, mark in (("encoding/json", "json.RawMessage"), ("time", "time.Time"))
            if re.search(rf"^(\t\w+ (map|\*|\[\w*\])*|type \w+ = ){re.escape(mark)}\b", text, re.M)]
    imports = ["import (", *(f'\t"{p}"' for p in uses), ")", ""] if uses else []
    package = _package(contract)
    about = _comment(f"Package {package} is the contract of the {contract.title}. {_stop(contract.says)}".rstrip())
    return "\n".join([f"// Code generated from schemas/{contract.service}.json by python -m gen. DO NOT EDIT.", "",
                      *about, f"package {package}", "", *imports, text, ""])


def names(contract: Contract) -> dict[str, list[str]]:
    """What each name of the package stands for: a type of the contract, or its calls (uses.py)."""
    found = {name(t.name): [t.name] for t in contract.types.values()}
    found |= {name(t.name) + name(word): [t.name] for t in contract.all(Words) for word in t.words}
    for c in contract.commands:
        found[f"{name(c.object)}{name(c.handler)}Command"] = [c.called]
        found.setdefault(f"{name(c.object)}Commands", []).append(c.called)
    return found | {f"{name(r.name)}Path": [r.name] for r in contract.routes}


def _spaced(blocks: Iterable[list[str]]) -> list[str]:
    """Blocks of lines with a blank one between (gofmt lines up neighbours, and leaves these alone)."""
    return [line for i, block in enumerate(blocks) for line in (["", *block] if i else block)]


def _choice(go: str, choice: Choice) -> list[str]:
    cases = ", ".join(f"{name(case)} ({_string(word)})" for word, case in choice.cases.items())
    return [*_comment(_stop(f"{go}: {choice.says}") if choice.says else f"{go} is one of several messages."), "//",
            *_comment(f"It is passed on unread. Its {choice.tag} says which message it is: {cases}."),
            f"type {go} = json.RawMessage", ""]


def _message(go: str, message: Message, contract: Contract) -> list[str]:
    names, blocks = Names("Go"), []
    for f in message.fields.values():
        omit = not (f.required or f.reads_empty)
        of = (_pointer if omit or f.nullable else _type)(f.shape, contract)
        says = f.says + (" (YYYY-MM-DD)" if f.shape.kind == "date" else "")
        for more in (f'Always "{f.shape.words[0]}".' if f.shape.kind == "words" else "", f.left_out):
            says = f"{_stop(says)} {more}" if more else says
        tag = f"{f.name},omitzero" if omit else f.name
        blocks.append([*_says(says.strip(), f.deprecated, "\t"), f'\t{names(name(f.name), f"{message.name}.{f.name}")} {of} `json:"{tag}"`'])
    return [*_comment(_stop(f"{go}: {message.says}") if message.says else f"{go} is a message."),
            f"type {go} struct {{", *_spaced(blocks), "}", ""]


def _ends(op: Union[Route, Command], contract: Contract) -> str:
    said = [f"{verb} {_article(shape, contract)}" for verb, shape in (("Takes", op.takes), ("answers", op.answers)) if shape]
    return _stop(", ".join(said)[:1].upper() + ", ".join(said)[1:])


def _article(shape: Shape, contract: Contract) -> str:
    if shape.kind == "list":
        return f"a list of {_type(shape.of, contract)}"
    go = _type(shape, contract)
    return f"{'an' if go[0] in 'AEIO' else 'a'} {go}"


def _commands(contract: Contract, top: Names) -> list[str]:
    lines: list[str] = []
    for obj in dict.fromkeys(c.object for c in contract.commands):
        commands = [c for c in contract.commands if c.object == obj]
        go, taken = name(obj), []
        lines += [*_comment(f"{go}Object is the Restate object that these commands go to."),
                  f'const {top(f"{go}Object", f"object {obj}")} = "{obj}"', "",
                  *_comment(f"The commands the {contract.title} sends to {obj}, by the handler that takes each."), "const ("]
        blocks = []
        for c in commands:
            taken.append(top(f"{go}{name(c.handler)}Command", f"command {obj}/{c.handler}"))
            blocks.append([*_says(f"{_stop(c.says)} {_ends(c, contract)}".strip(), c.deprecated, "\t"),
                           f'\t{taken[-1]} = "{c.handler}"'])
        lines += [*_spaced(blocks), ")", "",
                  *_comment(f"{go}Commands is every one of them, for the service that serves {obj} to check itself against."),
                  f'var {top(f"{go}Commands", f"commands of {obj}")} = []string{{{", ".join(taken)}}}', ""]
    return lines


def _routes(contract: Contract, top: Names) -> list[str]:
    lines: list[str] = []
    for r in contract.routes:
        go = top(f"{name(r.name)}Path", f"route {r.name}")
        pieces = re.split(r"\{([^}]+)\}", r.path)      # text, param, text, ...
        call = " + ".join(_param(p) if i % 2 else _string(p) for i, p in enumerate(pieces) if p)
        params = f"{', '.join(map(_param, r.params))} string" if r.params else ""
        lines += [*_says(f"{go} is where {name(r.name)} is served ({r.method}). {_stop(r.says)} {_ends(r, contract)}".strip(),
                         r.deprecated),
                  f"func {go}({params}) string {{", f"\treturn {call}", "}", ""]
    return lines
