"""
What a page that shows every message reads: catalog/index.json, the table of documents as typestry.toml has it, and
catalog/<document>.json, a contract's calls and types with their words. Such a page can ask GitHub for them as they are
on `main`, and then it is as new as the registry and holds no copy. catalog/README.md is the table for whoever has no page.

A type is said here in no language's words: `text`, `int`, `Player[]`, `{text: Player}`, `Player | null`. A name
in it is another type of the same document, and `billing/Invoice` is one of another's, handed on
(`billing/Invoice without paid_on`: all of it but that). A stream is `events {note: Note, done: Total}`.
"""

from __future__ import annotations

import json
from typing import Any, Iterable, Optional

from gen.contract import Choice, Contract, Field, Message, Scalar, Shape, Words
from gen.documents import DOCUMENTS, LANGUAGES, NAME, REGISTRY

INDEX, README = "catalog/index.json", "catalog/README.md"
KINDS = {"row": "object", "any": "anything", "stream": "events"}     # the rest are called what they are


def path(service: str) -> str:
    return f"catalog/{service}.json"


def index() -> str:
    """The table of documents: whose each is, who reads it and in what, how long its messages live and why, and the
    branch that has its newest."""
    return _lines({"documents": [
        {"name": name, "service": about.service or name, "readers": about.readers, "kept": about.kept, "why": about.why,
         "branch": about.branch(name)} for name, about in DOCUMENTS.items()]})


def readme(contracts: Iterable[Contract]) -> str:
    """The same table to read, with what each contract says of itself."""
    says = {contract.service: contract.says for contract in contracts}
    table = [["Document", "What it is", "Served by", "Read by", "Its messages"], ["---"] * 5]
    for name, about in DOCUMENTS.items():
        lacks = "Not published yet." if about.pinned else f"Its newest is on the branch `{about.branch(name)}`."
        table.append([f"[`{name}`]({name}.json)" if name in says else f"`{name}`", says.get(name, lacks), about.service or name,
                      ", ".join(f"{reader} ({LANGUAGES[language]})" for reader, language in about.readers.items()),
                      f"{'kept' if about.kept else 'live'}. {about.why}"])
    return "\n".join([f"<!-- Generated from {NAME} and schemas/ by python -m gen. Do not edit. -->", "# Who reads what", "",
                      f"{REGISTRY.about}. Kept messages outlive the call, in a journal or passed on to others, so either end may meet",
                      "what an older or a newer build wrote. Live ones are asked and answered at once.", "",
                      *(f"| {' | '.join(' '.join(cell.split()).replace('|', chr(92) + '|') for cell in row)} |" for row in table), ""])


def write(contract: Contract) -> str:
    commands = ({"name": c.called, "kind": "command", **_about(c), **_ends(c)} for c in contract.commands)
    routes = ({"name": r.name, "kind": "route", "at": f"{r.method} {r.path}", **_about(r),
               **_some(query=[_field(f) for f in r.query.values()]), **_ends(r)} for r in contract.routes)
    return _lines({"document": contract.service, "title": contract.title, "says": contract.says,
                   "calls": [*commands, *routes], "types": [_type(t) for t in contract.types.values()]})


def said(shape: Optional[Shape]) -> str:
    """A shape in words, with null when it may be."""
    if shape is None:
        return ""
    if shape.kind == "list":
        inside = said(shape.of)
        text = f"({inside})[]" if " | " in inside else f"{inside}[]"
    elif shape.kind == "map":
        text = f"{{{'int' if shape.whole else 'text'}: {said(shape.of)}}}"
    elif shape.kind == "tuple":
        text = f"[{', '.join(map(said, shape.parts))}]"
    elif shape.kind == "union":
        text = " | ".join(dict.fromkeys(map(said, shape.parts)))
    elif shape.kind == "row" and shape.name:
        text = f"{shape.name}{' without ' if shape.words else ''}{', '.join(shape.words)}"
    elif shape.kind == "stream" and shape.parts:
        text = f"events {{{', '.join(f'{name}: {said(data)}' for name, data in zip(shape.words, shape.parts))}}}"
    elif shape.kind == "words":
        text = " | ".join(json.dumps(word, ensure_ascii=False) for word in shape.words)
    else:
        text = shape.name if shape.kind == "named" else KINDS.get(shape.kind, shape.kind)
    return f"{text} | null" if shape.nullable else text


def _some(**said: Any) -> dict[str, Any]:
    """Only what there is to say."""
    return {key: value for key, value in said.items() if value}


def _about(of: Any) -> dict[str, Any]:
    return _some(says=of.says, deprecated=getattr(of, "deprecated", False))


def _ends(call: Any) -> dict[str, Any]:
    return _some(takes=said(call.takes), answers=said(call.answers))


def _field(f: Field) -> dict[str, Any]:
    default = {} if f.required or f.reads_empty or not isinstance(f.default, (str, int, float, bool)) else {"default": f.default}
    return {"name": f.name, "type": said(f.shape), **_about(f),
            **_some(optional=not f.required, null=f.nullable, limits=f.shape.limits), **default}


def _type(t: Any) -> dict[str, Any]:
    head = {"name": t.name}
    if isinstance(t, Scalar):
        return {**head, "kind": "id", **_about(t), "type": said(t.shape), **_some(limits=t.shape.limits)}
    if isinstance(t, Words):
        return {**head, "kind": "words", **_about(t), "words": t.words}
    if isinstance(t, Choice):
        return {**head, "kind": "choice", **_about(t), "by": t.tag, "cases": t.cases}
    assert isinstance(t, Message)
    return {**head, "kind": "message", **_about(t), **_some(over=said(t.over)), "fields": [_field(f) for f in t.fields.values()]}


def _lines(document: dict[str, Any]) -> str:
    """JSON with a line per call and per type, so a change to one is a change to its line."""
    def one(value: Any) -> str:
        return json.dumps(value, ensure_ascii=False)

    def rows(values: Iterable[Any]) -> str:
        text = ",\n".join(f"  {one(value)}" for value in values)
        return f"[\n{text}\n ]" if text else "[]"

    return "{\n" + ",\n".join(f" {one(key)}: {rows(value) if isinstance(value, list) else one(value)}"
                              for key, value in document.items()) + "\n}\n"
