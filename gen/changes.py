"""
What a change to a contract would break for the side that doesn't have it yet.

The two ends of a message deploy at different times, and Restate keeps commands and answers in its
journal across a deploy. So at any moment either end may be reading what an older or a newer one
wrote, whichever way the message travels. That holds up as long as a message only gains fields that
may be left out, a set of words only gains words, and a limit on a value (its least, its pattern) only
loosens. Anything else is a new field, message or route beside the old one. What is going away is marked
`deprecated` first; once that is on the registry's main it may be deleted.

oasdiff, the usual tool, doesn't look inside a field that may be null, which is where most of our
messages sit, and it judges a request apart from an answer; here a journal holds both.
"""

from __future__ import annotations

import operator
from typing import Any, Iterator, Optional

from gen.contract import Contract, Message, Scalar, Shape, Type, Words

# A limit's new value against its old one, when it refuses nothing new. Any other limit has to stay as it is.
LOOSER = {**dict.fromkeys(("minimum", "exclusiveMinimum", "minLength", "minItems", "minProperties"), operator.le),
          **dict.fromkeys(("maximum", "exclusiveMaximum", "maxLength", "maxItems", "maxProperties"), operator.ge)}

FIRST = "mark it deprecated first, and delete it once that is out"


def breaks(old: Contract, new: Contract) -> list[str]:
    """A line for each change from `old` to `new` that an end still on `old`, or a journal it wrote, can't take."""
    return list(dict.fromkeys(_Compare(old, new).lines()))


class _Compare:
    def __init__(self, old: Contract, new: Contract):
        self.old, self.new = old, new
        self.seen: set[tuple[str, str]] = set()

    def lines(self) -> Iterator[str]:
        routes = {(r.method, r.path): r for r in self.new.routes}
        for was in self.old.routes:
            yield from self._ends(f"{was.method} {was.path}", was, routes.get((was.method, was.path)))
        commands = {(c.object, c.handler): c for c in self.new.commands}
        for was in self.old.commands:
            yield from self._ends(f"{was.object}/{was.handler}", was, commands.get((was.object, was.handler)))

    def _ends(self, where: str, was, now) -> Iterator[str]:
        if now is None:
            if not was.deprecated:
                yield f"{where} is gone: {FIRST}"
            return
        for end in ("takes", "answers"):
            yield from self._shape(f"{where} {end}", getattr(was, end), getattr(now, end))

    def _shape(self, where: str, was: Optional[Shape], now: Optional[Shape]) -> Iterator[str]:
        a, b = self.old.types.get(was.name) if was else None, self.new.types.get(now.name) if now else None
        if was and now and was.kind == now.kind == "list":
            yield from self._shape(where, was.of, now.of)
        elif isinstance(a, Message) and isinstance(b, Message):
            yield from self._message(a, b)            # its name isn't on the wire, so it may change
        elif isinstance(a, Words) and isinstance(b, Words):
            lost = [w for w in a.words if w not in b.words]
            if lost:
                yield f"{b.name} no longer has {', '.join(lost)}"
        elif isinstance(a, Scalar) and isinstance(b, Scalar) and a.name != b.name:
            yield f"{where} was {a.name}, now {b.name}"      # an id under another name counts something else
        elif isinstance(a, Scalar) or isinstance(b, Scalar):
            if (a.shape if isinstance(a, Scalar) else was) != (b.shape if isinstance(b, Scalar) else now):
                yield f"{where} was {_name(was, a)}, now {_name(now, b)}"
        elif a or b or was != now:      # a set of words and a message under one name are two things
            yield f"{where} was {_name(was, a)}, now {_name(now, b)}"
        if was and now:
            yield from _tighter(where, _limits(was, a), _limits(now, b))

    def _message(self, was: Message, now: Message) -> Iterator[str]:
        if (was.name, now.name) in self.seen:
            return
        self.seen.add((was.name, now.name))
        for name, f in was.fields.items():
            g = now.fields.get(name)
            where = f"{now.name}.{name}"
            if g is None:
                if not f.deprecated:
                    yield f"{where} is gone: {FIRST}"
                continue
            yield from self._shape(where, f.shape, g.shape)
            for part, yes, no in (("required", "always there", "may be left out"), ("nullable", "may be null", "never null")):
                if getattr(f, part) != getattr(g, part):
                    yield f"{where}: {yes if getattr(f, part) else no} before, now {yes if getattr(g, part) else no}"
        for name, g in now.fields.items():
            if name not in was.fields and g.required:
                yield f"{now.name}.{name} is new and always there: what is already written doesn't have it"


def _limits(shape: Shape, named: Optional[Type]) -> dict[str, Any]:
    return {**named.shape.limits, **shape.limits} if isinstance(named, Scalar) else shape.limits


def _tighter(where: str, was: dict[str, Any], now: dict[str, Any]) -> Iterator[str]:
    """The limits that would refuse a value `was` let through."""
    for limit, value in now.items():
        if limit not in was or not LOOSER.get(limit, operator.eq)(value, was[limit]):
            yield f"{where}: its {limit} was {was.get(limit, 'not set')}, now {value}"


def _name(shape: Optional[Shape], named: Optional[Type] = None) -> str:
    if shape is None:
        return "nothing"
    if named:
        what = named.shape.kind if isinstance(named, Scalar) else "a message" if isinstance(named, Message) else "words"
        return f"{named.name} ({what})"
    return f"a list of {_name(shape.of)}" if shape.of else shape.name or shape.kind
