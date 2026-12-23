"""
TypeScript: ts/<service>.d.ts, one module per contract. Types only, so there is nothing to build and
nothing to ship to a browser.

A named id is a number (or a string) that remembers what it counts: a plain number may be passed for one,
another kind of id may not. A set of words is a union of them, and a choice between messages a union of
those: looking at the field that tells them apart narrows it. A field that may be null is `| null`, and one
that may be left out is optional (`?`). A `row` is an object of unknown values.

A page may keep the types of one document in a file of its own, `drop_in`: the same, and at its end every
message by the document's own name for it, as openapi-typescript has them (`components["schemas"]["Week"]`).

Routes and commands aren't written yet: nothing in TypeScript calls one through the registry.
"""

from __future__ import annotations

import json
import textwrap

from gen.contract import Choice, Contract, Message, Scalar, Shape, Words

KINDS = {"text": "string", "int": "number", "number": "number", "bool": "boolean", "date": "string", "time": "string",
         "row": "{ [key: string]: unknown }", "any": "unknown"}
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
        several = shape.of.nullable or shape.of.kind == "union" or len(shape.of.words) > 1
        return f"({_item(shape.of)})[]" if several else f"{_type(shape.of)}[]"
    if shape.kind == "map":     # `number` keys are how TypeScript says text that is a whole number
        return f"{{ [key: {'number' if shape.whole else 'string'}]: {_item(shape.of)} }}"
    if shape.kind == "tuple":
        return f"[{', '.join(map(_item, shape.parts))}]"
    if shape.kind == "union":
        return " | ".join(dict.fromkeys(map(_type, shape.parts)))
    if shape.kind == "words":
        return " | ".join(json.dumps(word, ensure_ascii=False) for word in shape.words)
    return shape.name if shape.kind == "named" else KINDS[shape.kind]


def _item(shape: Shape) -> str:
    return _type(shape) + (" | null" if shape.nullable else "")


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
    for t in contract.all(Choice):
        body += [*_comment(t.says), f"export type {t.name} = {' | '.join(t.cases.values())};", ""]
    for t in contract.all(Message):
        body += [*_comment(t.says), f"export interface {t.name} {{"]
        for f in t.fields.values():
            form = f" ({FORMS[f.shape.kind]})" if f.shape.kind in FORMS else ""
            going = " @deprecated It is going away." if f.deprecated else ""
            says = f"{f.says}{form}"
            if f.left_out:
                says += f"{'' if not says or says.endswith(('.', '?', '!')) else '.'} {f.left_out}"
            body += [*_comment(f"{says}{going}".strip(), "  "),
                     f'  {f.name if f.name.isidentifier() else json.dumps(f.name)}{"" if f.required else "?"}: {_type(f.shape)}{" | null" if f.nullable else ""};']
        body += ["}", ""]
    return "\n".join([f"// Generated from schemas/{contract.service}.json by python -m gen. Do not edit.", "",
                      *_comment(f"The contract of the {contract.title}. {contract.says}".strip()), "", *body])


def drop_in(contract: Contract) -> str:
    types = write(contract).split("\n", 1)[1]
    index = [f"    {json.dumps(source)}: {name};" for source, name in contract.called.items()]
    return "\n".join([f"// Generated from {contract.service}'s contract by typestry (python -m gen types). Do not edit.", types,
                      "/** Every type by the name the API gives it. */", "export interface components {", "  schemas: {",
                      *index, "  };", "}", ""])
