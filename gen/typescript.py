"""
TypeScript: ts/<service>.d.ts, one module per contract. Types only, so there is nothing to build and
nothing to ship to a browser.

A named id is a number (or a string) that remembers what it counts: a plain number may be passed for one,
another kind of id may not. A set of words is a union of them, and a choice between messages a union of
those: looking at the field that tells them apart narrows it. A field that may be null is `| null`, and one
that may be left out is optional (`?`). A `row` is an object of unknown values, unless its service says whose message it
is: then it is that, from the module of its own contract, and so none of it is written here again (`Omit` of it, for the
fields it is without).

A page may keep the types of one document in a file of its own, `drop_in`: the same, and at its end every
message by the document's own name for it, as openapi-typescript has them (`components["schemas"]["Week"]`), and
every route by its method and path (`routes["GET /week/{team_id}"]["answers"]`), with all that a call to it needs. What
a call may leave out may be undefined there, and so is what a route doesn't have. Nothing after the ? is null, whatever
the document says: it would be sent as a word. An answer that is a stream is `unknown`, as it isn't a message, and beside it
`events` is what each event of it is, by its name, if the service says: looking at the name narrows the data.

Its calls may have a file too, `calls`: a function per route, by the route's name. How a call is made is the page's own
affair, so each is only its route's key handed to a function that the page writes once.

The modules here have no routes, and no commands: nothing in TypeScript calls one through the registry.
"""

from __future__ import annotations

import json
import re
import textwrap
from dataclasses import replace
from typing import Optional

from gen.contract import Choice, Contract, ContractError, Field, Message, Route, Scalar, Shape, Words
from gen.documents import REGISTRY

KINDS = {"text": "string", "int": "number", "number": "number", "bool": "boolean", "date": "string", "time": "string",
         "row": "{ [key: string]: unknown }", "any": "unknown", "stream": "unknown"}
FORMS = {"date": "YYYY-MM-DD", "time": "RFC 3339"}

CALLER = "caller"       # what the page's own function is called, which every call is made from

# What nothing in a module may be called.
RESERVED = {*"""arguments await break case catch class const continue debugger default delete do else enum eval export extends
            false finally for function if implements import in instanceof interface let new null package private protected
            public return static super switch this throw true try typeof var void while with yield""".split()}


def path(contract: Contract) -> str:
    return f"ts/{contract.service}.d.ts"


def _comment(text: str, indent: str = "") -> list[str]:
    """A doc comment, which what a contract says can't end early."""
    lines = textwrap.wrap(text.replace("*/", "*\\/"), 100 - len(indent), break_on_hyphens=False)
    if len(lines) < 2:
        return [f"{indent}/** {line} */" for line in lines]
    return [f"{indent}/**", *(f"{indent} * {line}" for line in lines), f"{indent} */"]


def _module(document: str) -> str:
    """What another contract's module is called in the code: a word that starts small, which no type here does."""
    return re.sub(r"-+(\w)", lambda found: found[1].upper(), document)


def _theirs(name: str) -> str:
    document, message = name.split("/")
    return f"{_module(document)}.{message}"


def _type(shape: Shape) -> str:
    if shape.kind == "row" and shape.name:
        without = " | ".join(map(json.dumps, shape.words))
        return f"Omit<{_theirs(shape.name)}, {without}>" if without else _theirs(shape.name)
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


def _field(f: Field, indent: str) -> list[str]:
    form = f" ({FORMS[f.shape.kind]})" if f.shape.kind in FORMS else ""
    going = " @deprecated It is going away." if f.deprecated else ""
    says = f"{f.says}{form}"
    if f.left_out:
        says += f"{'' if not says or says.endswith(('.', '?', '!')) else '.'} {f.left_out}"
    return [*_comment(f"{says}{going}".strip(), indent),
            f'{indent}{f.name if f.name.isidentifier() else json.dumps(f.name)}{"" if f.required else "?"}: {_type(f.shape)}{" | null" if f.nullable else ""};']


def write(contract: Contract, modules: str = ".") -> str:
    """`modules`: where those of the other contracts are, from the file that this is for."""
    if "Omit" in contract.types and any(contract.theirs().values()):
        raise ContractError("TypeScript: a message called Omit would stand for TypeScript's own, which one here is written with")
    body: list[str] = []
    for document in dict.fromkeys(name.split("/")[0] for name in contract.theirs()):
        body.append(f'import type * as {_module(document)} from "{modules}/{document}";')
    body += [""] if body else []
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
        body += [*_comment(t.says), f"export interface {t.name} {f'extends {_type(t.over)} ' if t.over else ''}{{"]
        for f in t.fields.values():
            body += _field(f, "  ")
        body += ["}", ""]
    return "\n".join([f"// Generated from schemas/{contract.service}.json by python -m gen. Do not edit.", "",
                      *_comment(f"The contract of the {contract.title}. {contract.says}".strip()), "", *body])


def names(contract: Contract) -> dict[str, list[str]]:
    """What each name of the module stands for: a type of the contract (uses.py)."""
    return {name: [name] for name in contract.types}


def _about(route: Route, indent: str = "") -> list[str]:
    return _comment(f"{route.says}{' @deprecated It is going away.' if route.deprecated else ''}".strip(), indent)


def _key(route: Route) -> str:
    return json.dumps(f"{route.method} {route.path}")


def _route(route: Route) -> list[str]:
    given = []
    for name, some in (("path", route.params), ("query", route.query)):
        lines = [line for f in some.values() for line in _field(replace(f, nullable=False), "      ")]
        given += [f"    {name}: {{", *lines, "    };"] if lines else [f"    {name}: undefined;"]
    shows = " | ".join(json.dumps(one, ensure_ascii=False) if one else "undefined" for one in route.security) or "undefined"
    takes, answers = route.takes, route.answers
    return [*_about(route, "  "), f"  {_key(route)}: {{", *given,
            f"    security: {shows};",
            f"    takes{'?' if takes and takes.nullable else ''}: {_item(takes) if takes else 'undefined'};",
            f"    answers: {_item(answers) if answers else 'undefined'};", *_events(answers), "  };"]


def _events(answers: Optional[Shape]) -> list[str]:
    if not answers or answers.kind != "stream" or not answers.parts:
        return []
    lines = [f"      | {{ event: {json.dumps(name)}; data: {_item(data)} }}" for name, data in zip(answers.words, answers.parts)]
    return ["    events:", *lines[:-1], f"{lines[-1]};"]


def first_line(contract: Contract, shared: bool) -> str:
    """Of a file that a reader writes for itself. `shared`: the contract is one of the registry's (uses.py looks for it)."""
    whose = f"{contract.service}'s contract" if shared else "this repo's own API"
    return f"// Generated from {whose} by typestry (python -m gen types). Do not edit."


def drop_in(contract: Contract, shared: bool = True) -> str:
    types = write(contract, REGISTRY.package).split("\n", 1)[1]
    index = [f"    {json.dumps(source)}: {name};" for source, name in contract.called.items()]
    return "\n".join([first_line(contract, shared), types,
                      "/** Every type by the name the API gives it. */", "export interface components {", "  schemas: {",
                      *index, "  };", "}", "",
                      *_comment("Every route by its method and path: what goes in the path and after the ?, what the caller has to show, the body it "
                                "takes and what it answers."),
                      "export interface routes {", *(line for route in contract.routes for line in _route(route)), "}", ""])


def calls(contract: Contract, module: str, shared: bool = True) -> str:
    """`module`: where the page has its `caller`, by the name that its code imports it by. Nothing happens when one of
    these is made, which is said to a bundler (PURE), so a page is sent those that it calls."""
    lines: list[str] = []
    made: dict[str, Route] = {}
    for route in contract.routes:
        name = re.sub(r"_+([a-z0-9])", lambda found: found[1].upper(), route.name)
        taken = ("TypeScript has that word for itself" if name in RESERVED else "that is what makes them" if name == CALLER
                 else f"{made[name].method} {made[name].path} is too" if name in made else "")
        if taken:
            raise ContractError(f"{route.method} {route.path}: would be called {name}, and {taken}")
        made[name] = route
        lines += ["", *_about(route), f"export const {name} = /* @__PURE__ */ {CALLER}({_key(route)});"]
    return "\n".join([first_line(contract, shared), "", f"import {{ {CALLER} }} from {json.dumps(module)};", *lines, ""])
