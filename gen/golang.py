"""
Go: go/<package>/<package>.go, one package per contract.

A named id becomes a type of its own (`type TeamID int`), so one can't be passed for another. A set
of words is a string type with a constant per word. A field that may be null is a pointer, left out
when nil if it may be left out (`omitzero`, which keeps an empty list, where `omitempty` drops it). A
`row` is json.RawMessage: passed on unread, every value as it came.
"""

from __future__ import annotations

import json
import re
import textwrap
from typing import Iterable, Union

from gen.contract import Command, Contract, ContractError, Message, Route, Scalar, Shape, Words

INITIALISMS = {"id": "ID", "nba": "NBA", "espn": "ESPN", "api": "API", "url": "URL", "http": "HTTP", "json": "JSON"}
KINDS = {"text": "string", "int": "int", "number": "float64", "bool": "bool", "date": "string", "time": "time.Time",
         "row": "json.RawMessage"}
KEYWORDS = ("break case chan const continue default defer else fallthrough for func go goto if import interface map "
            "package range return select struct switch type var").split()


def path(contract: Contract) -> str:
    return f"go/{_package(contract)}/{_package(contract)}.go"


def _package(contract: Contract) -> str:
    return contract.service.replace("-", "")


def name(source: str) -> str:
    """snake_case or CamelCase, as Go writes it: espn_player_id and EspnPlayerId are ESPNPlayerID."""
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


def _stop(text: str) -> str:
    return text if not text or text.endswith((".", "?", "!")) else text + "."


def _type(shape: Shape) -> str:
    if shape.kind == "list":
        return f"[]{_type(shape.of)}"
    return name(shape.name) if shape.kind == "named" else KINDS[shape.kind]


class _Names:
    """Two names in a contract may come out as one in Go (team_id and TeamId): say so, don't write it."""

    def __init__(self) -> None:
        self.taken: dict[str, str] = {}

    def __call__(self, go: str, what: str) -> str:
        if self.taken.setdefault(go, what) != what:
            raise ContractError(f"Go: {what} and {self.taken[go]} would both be {go}")
        return go


def write(contract: Contract) -> str:
    top, body = _Names(), []
    for t in contract.all(Scalar):
        body += [*_comment(f"{name(t.name)} is {_stop(t.says or 'a plain value')}"),
                 f"type {top(name(t.name), t.name)} {_type(t.shape)}", ""]
    for t in contract.all(Words):
        go = top(name(t.name), t.name)
        body += [*_comment(_stop(f"{go}: {t.says}") if t.says else f"{go} is one of these words."),
                 f"type {go} string", "", "const ("]
        body += _spaced([*_comment(says, "\t"), f'\t{top(go + name(word), f"{t.name} {word}")} {go} = {_string(word)}']
                        for word, says in t.words.items())
        body += [")", ""]
    for t in contract.all(Message):
        body += _message(top(name(t.name), t.name), t)
    body += _commands(contract, top) + _routes(contract, top)

    text = "\n".join(body).rstrip("\n")
    uses = [p for p, mark in (("encoding/json", "json.RawMessage"), ("time", "time.Time"))
            if re.search(rf"^\t\w+ (\[\]|\*)*{re.escape(mark)}\b", text, re.M)]
    imports = ["import (", *(f'\t"{p}"' for p in uses), ")", ""] if uses else []
    package = _package(contract)
    about = _comment(f"Package {package} is the contract of the {contract.title}. {_stop(contract.says)}".rstrip())
    return "\n".join([f"// Code generated from schemas/{contract.service}.json by python -m gen. DO NOT EDIT.", "",
                      *about, f"package {package}", "", *imports, text, ""])


def _spaced(blocks: Iterable[list[str]]) -> list[str]:
    """Blocks of lines with a blank one between (gofmt lines up neighbours, and leaves these alone)."""
    return [line for i, block in enumerate(blocks) for line in (["", *block] if i else block)]


def _message(go: str, message: Message) -> list[str]:
    names, blocks = _Names(), []
    for f in message.fields.values():
        of = _type(f.shape)
        if f.nullable and f.shape.kind not in ("list", "row"):   # those are nil already
            of = f"*{of}"
        says = f.says + (" (YYYY-MM-DD)" if f.shape.kind == "date" else "")
        if f.deprecated:
            says = f"{_stop(says)} Deprecated: it is going away."
        tag = f.name if f.required or not f.nullable else f"{f.name},omitzero"
        blocks.append([*_comment(says.strip(), "\t"), f'\t{names(name(f.name), f"{message.name}.{f.name}")} {of} `json:"{tag}"`'])
    return [*_comment(_stop(f"{go}: {message.says}") if message.says else f"{go} is a message."),
            f"type {go} struct {{", *_spaced(blocks), "}", ""]


def _ends(op: Union[Route, Command]) -> str:
    said = [f"{verb} {_article(shape)}" for verb, shape in (("Takes", op.takes), ("answers", op.answers)) if shape]
    return _stop(", ".join(said)[:1].upper() + ", ".join(said)[1:])


def _article(shape: Shape) -> str:
    if shape.kind == "list":
        return f"a list of {_type(shape.of)}"
    return f"{'an' if _type(shape)[0] in 'AEIO' else 'a'} {_type(shape)}"


def _commands(contract: Contract, top: _Names) -> list[str]:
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
            going = " Deprecated: it is going away." if c.deprecated else ""
            blocks.append([*_comment(f"{_stop(c.says)} {_ends(c)}{going}".strip(), "\t"), f'\t{taken[-1]} = "{c.handler}"'])
        lines += [*_spaced(blocks), ")", "",
                  *_comment(f"{go}Commands is every one of them, for the service that serves {obj} to check itself against."),
                  f'var {top(f"{go}Commands", f"commands of {obj}")} = []string{{{", ".join(taken)}}}', ""]
    return lines


def _routes(contract: Contract, top: _Names) -> list[str]:
    lines: list[str] = []
    for r in contract.routes:
        go = top(f"{name(r.name)}Path", f"route {r.name}")
        pieces = re.split(r"\{([^}]+)\}", r.path)      # text, param, text, ...
        call = " + ".join(_param(p) if i % 2 else _string(p) for i, p in enumerate(pieces) if p)
        params = f"{', '.join(map(_param, r.params))} string" if r.params else ""
        lines += [*_comment(f"{go} is where {name(r.name)} is served ({r.method}). {_stop(r.says)} {_ends(r)}".strip()),
                  *(["//", "// Deprecated: it is going away."] if r.deprecated else []),
                  f"func {go}({params}) string {{", f"\treturn {call}", "}", ""]
    return lines
