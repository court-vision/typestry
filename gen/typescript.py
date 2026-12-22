"""
TypeScript: ts/<service>.d.ts, one module per contract. Types only, so there is nothing to build and
nothing to ship to a browser.

A named id is a number (or a string) that remembers what it counts: a plain number may be passed for one,
another kind of id may not. A set of words is a union of them. A field that may be null is `| null`, and
one that may be left out is optional (`?`). A `row` is an object of unknown values.

Routes and commands aren't written yet: nothing in TypeScript calls one through the registry.
"""

from __future__ import annotations

import json
import textwrap

from gen.contract import Contract, Message, Scalar, Shape, Words

KINDS = {"text": "string", "int": "number", "number": "number", "bool": "boolean", "date": "string", "time": "string",
         "row": "{ [key: string]: unknown }"}
FORMS = {"date": "YYYY-MM-DD", "time": "RFC 3339"}


def path(contract: Contract) -> str:
    return f"ts/{contract.service}.d.ts"


def _comment(text: str, indent: str = "") -> list[str]:
    """A doc comment, which what a contract says can't end early."""
    lines = textwrap.wrap(text.replace("*/", "*\\/"), 100 - len(indent), break_on_hyphens=False)
    if len(lines) < 2:
        return [f"{indent}/** {line} */" for line in lines]
    return [f"{indent}/**", *(f"{indent} * {line}" for line in lines), f"{indent} */"]


def _type(shape: Shape) -> str:
    if shape.kind == "list":
        return f"{_type(shape.of)}[]"
    return shape.name if shape.kind == "named" else KINDS[shape.kind]


def write(contract: Contract) -> str:
    body: list[str] = []
    for t in contract.all(Scalar):
        body += [*_comment(t.says), f'export type {t.name} = {_type(t.shape)} & {{ readonly __is?: "{t.name}" }};', ""]
    for t in contract.all(Words):
        body += [*_comment(t.says), f"export type {t.name} ="]
        for word, says in t.words.items():
            body += [*_comment(says, "  "), f"  | {json.dumps(word, ensure_ascii=False)}"]
        body[-1] += ";"
        body.append("")
    for t in contract.all(Message):
        body += [*_comment(t.says), f"export interface {t.name} {{"]
        for f in t.fields.values():
            form = f" ({FORMS[f.shape.kind]})" if f.shape.kind in FORMS else ""
            going = " @deprecated It is going away." if f.deprecated else ""
            body += [*_comment(f"{f.says}{form}{going}".strip(), "  "),
                     f'  {f.name}{"" if f.required else "?"}: {_type(f.shape)}{" | null" if f.nullable else ""};']
        body += ["}", ""]
    return "\n".join([f"// Generated from schemas/{contract.service}.json by python -m gen. Do not edit.", "",
                      *_comment(f"The contract of the {contract.title}. {contract.says}".strip()), "", *body])
