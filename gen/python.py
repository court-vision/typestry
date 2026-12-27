"""
Python: python/<package>/<service>.py, one module per contract, for a service that calls the one it describes.

A message is a TypedDict: the plain dict that the JSON reads as, so nothing converts it and a type checker still
knows its keys. A field that may be left out is `NotRequired`, one that may be null is `| None`. A set of words
is a Literal, and a choice between messages a union of them, as any value of several kinds is. A named id is another
name for its int: a checker doesn't tell two kinds apart, as it would have to be converted at every step. Dates and
times are the text that travels, and so are a map's keys, whole numbers included. A `row` is a dict, and it and `any`
are unread.

A route is a constant that holds its path and both its messages (route.py). What may follow the ? of its address is a
TypedDict too, where null isn't a value: it would say no more than leaving the field out. Commands aren't written:
nothing in Python takes one through the registry.
"""

from __future__ import annotations

import json
import keyword
import re
import textwrap
from dataclasses import replace
from typing import Optional

from gen.contract import Choice, Contract, Field, Message, Names, Route, Scalar, Shape, Words, camel, sayable
from gen.documents import REGISTRY

KINDS = {"text": "str", "int": "int", "number": "float", "bool": "bool", "date": "str", "time": "str",
         "row": "dict[str, Any]", "any": "Any"}
FORMS = {"date": "YYYY-MM-DD", "time": "RFC 3339"}
TYPING = ("Any", "Literal", "NotRequired", "TypedDict")
TAKEN = {**dict.fromkeys(keyword.kwlist, "a word of Python's own"), **{name: f"typing's {name}" for name in TYPING},
         "Route": "the package's Route"}
UNFIT = {*keyword.kwlist, "str", "int", "float", "bool", "dict", "list", "tuple"}   # as the name of a class's field
WIDTH = 110


def path(contract: Contract) -> str:
    return f"python/{REGISTRY.package}/{contract.service.replace('-', '_')}.py"


def _comment(text: str, indent: str = "") -> list[str]:
    return [f"{indent}# {line}" for line in textwrap.wrap(text, WIDTH - 2 - len(indent), break_on_hyphens=False)]


def _docstring(text: str, indent: str = "") -> list[str]:
    """A docstring, which what a contract says can't end early. Escaped a line at a time, so that no escape is cut in two."""
    lines = [re.sub(r'"(?="|$)', r'\"', line.replace("\\", "\\\\"))
             for line in textwrap.wrap(text, WIDTH - 6 - len(indent), break_on_hyphens=False)]
    if len(lines) < 2:
        return [f'{indent}"""{line}"""' for line in lines]
    return [f'{indent}"""{lines[0]}', *(indent + line for line in lines[1:]), f'{indent}"""']


def _string(text: str) -> str:
    """A string literal. JSON's escapes are Python's too."""
    return json.dumps(text, ensure_ascii=False)


def _type(shape: Shape) -> str:
    """The type of a shape; with None when it is an item that may be null."""
    if shape.kind == "list":
        of = f"list[{_type(shape.of)}]"
    elif shape.kind == "map":
        of = f"dict[str, {_type(shape.of)}]"
    elif shape.kind == "tuple":
        of = f"tuple[{', '.join(map(_type, shape.parts))}]"
    elif shape.kind == "words":
        of = f"Literal[{', '.join(map(_string, shape.words))}]"
    elif shape.kind == "union":
        of = " | ".join(map(_type, shape.parts))
    else:
        of = shape.name if shape.kind == "named" else KINDS[shape.kind]
    return f"{of} | None" if shape.nullable else of


def _whole(shape: Shape) -> bool:
    """Whether some map in a shape has whole numbers as its keys, which its type can't say."""
    return shape.whole or any(map(_whole, shape.inside()))


def write(contract: Contract) -> str:
    sayable(contract, "Python", unions=True, query=True)
    top = Names("Python", TAKEN)
    aliases: list[list[str]] = []
    for t in contract.all(Scalar):
        aliases.append([*_comment(t.says), f"type {top(t.name, f'type {t.name}')} = {_type(t.shape)}"])
    for t in contract.all(Words):
        words = [line for word, says in t.words.items() for line in (*_comment(says, "    "), f"    {_string(word)},")]
        aliases.append([*_comment(t.says), f"type {top(t.name, f'type {t.name}')} = Literal[", *words, "]"])
    for t in contract.all(Choice):
        aliases.append([*_comment(t.says), f"type {top(t.name, f'type {t.name}')} = {' | '.join(t.cases.values())}"])
    going = may_lack(contract)
    messages = [_message(top(t.name, f"type {t.name}"), t, going) for t in contract.all(Message)]
    messages += [_message(top(q.name, f"the query of route {r.name}"), q, set()) for r in contract.routes if (q := _query(r))]
    routes = [_route(top(r.name.upper(), f"route {r.name}"), r) for r in contract.routes]

    about = [f"# Generated from schemas/{contract.service}.json by python -m gen. Do not edit.",
             *_docstring(f"The contract of the {contract.title}. {contract.says}".strip())]
    uses = _uses(contract)
    imports = [f"from typing import {', '.join(uses)}"] if uses else []
    if contract.routes:
        imports += [*([""] if uses else []), f"from {REGISTRY.package} import Route"]
    alias, message, route = ("\n\n".join(map("\n".join, aliases)), "\n\n\n".join(map("\n".join, messages)),
                             "\n\n".join(map("\n".join, routes)))
    head = "\n\n".join(filter(None, ("\n".join(about), "from __future__ import annotations", "\n".join(imports), alias)))
    return "\n\n\n".join(filter(None, (head, message, route))) + "\n"


def may_lack(contract: Contract) -> set[tuple[str, str]]:
    """The fields of what a caller reads that it has to do without: those going away. `Route.read` refuses an answer that
    lacks a field its types have always there, so a caller could never be ahead of the service that deletes one."""
    read = contract.within([r.answers for r in contract.routes] + [c.takes for c in contract.commands])
    return {(m.name, f.name) for m in contract.all(Message) if m.name in read for f in m.fields.values() if f.deprecated}


def names(contract: Contract) -> dict[str, list[str]]:
    """What each name of the module stands for: a type of the contract, or its route (uses.py)."""
    return ({name: [name] for name in contract.types} | {q.name: [r.name] for r in contract.routes if (q := _query(r))}
            | {r.name.upper(): [r.name] for r in contract.routes})


def _uses(contract: Contract) -> list[str]:
    """What a contract's module needs from typing."""
    messages = [*contract.all(Message), *filter(None, map(_query, contract.routes))]
    fields = [f for t in messages for f in t.fields.values()]
    shapes = [f.shape for f in fields] + [e for r in contract.routes for e in (r.takes, r.answers) if e]
    kinds: set[str] = set()
    while shapes:
        shape = shapes.pop()
        kinds.add(shape.kind)
        shapes += shape.inside()
    used = {"Any": bool(kinds & {"row", "any"}), "Literal": "words" in kinds or any(contract.all(Words)),
            "NotRequired": not all(f.required for f in fields) or bool(may_lack(contract)), "TypedDict": bool(messages)}
    return [name for name in TYPING if used[name]]


def _message(name: str, message: Message, going: set[tuple[str, str]]) -> list[str]:
    fields: dict[str, tuple[list[str], str]] = {}      # what is said of each, over its line, and its type
    for f in message.fields.values():
        of = _type(f.shape) + (" | None" if f.nullable else "")
        always = f.required and (message.name, f.name) not in going
        fields[f.name] = _comment(_about(f), "    "), of if always else f"NotRequired[{of}]"
    if UNFIT & fields.keys():      # a keyword can't be a class's field, and `int` there would hide the type
        body = [line for key, (says, of) in fields.items() for line in (*says, f'    "{key}": {_string(of)},')]
        return [*_comment(message.says), f'{name} = TypedDict("{name}", {{', *body, "})"]
    body = [line for key, (says, of) in fields.items() for line in (*says, f"    {key}: {of}")]
    says = _docstring(message.says, "    ")
    return [f"class {name}(TypedDict):", *says, *([""] if says and body else []), *(body if says or body else ["    pass"])]


def _about(f: Field) -> str:
    """What is said of a field: what its service says, and what its type can't."""
    says = f.says + (f" ({FORMS[f.shape.kind]})" if f.shape.kind in FORMS else "")
    for more in ("Its keys are whole numbers, as text." if _whole(f.shape) else "", f.left_out,
                 "Deprecated: it is going away." if f.deprecated else ""):
        if more:
            says += f"{'' if not says or says.endswith(('.', '?', '!')) else '.'} {more}"
    return says.strip()


def _query(route: Route) -> Optional[Message]:
    """What may follow the ? of a route's address, as a message."""
    fields = {name: replace(f, nullable=False) for name, f in route.query.items()}
    return Message(f"{camel(route.name)}Query", f"What may follow the ? of {route.method} {route.path}", fields) if fields else None


def _route(name: str, route: Route) -> list[str]:
    ends = [_type(end) if end else "None" for end in (route.takes, route.answers)] + [q.name for q in [_query(route)] if q]
    says = f"{route.says} Deprecated: it is going away." if route.deprecated else route.says
    return [*_comment(says.strip()), f"{name}: Route[{', '.join(ends)}] = Route(",
            f"    {', '.join((*map(_string, (route.name, route.method, route.path)), *ends))})"]
