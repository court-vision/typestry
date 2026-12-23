"""
What a change to a contract would break for the side that doesn't have it yet.

The two ends of a message deploy at different times, so one of them always meets what an older or a newer
build wrote. There is one question: can an end that reads a message as `reader` has it take whatever an end
on `writer` writes? What it is asked of depends on the document (documents.py):

    live    twice. The new server reads what an older caller asks; that caller reads the new server's answer.
    kept    four times: each end, the older and the newer, reads what the other wrote, whichever way the
            message goes. Restate has commands and answers in its journal across a deploy.

A reader needs every field that its own copy says is always there, never null where that says so, and each value
of a type it reads. It ignores a field it doesn't know, unless it has to keep it or its service refuses one.
Words, cases and limits count only where they are checked. A server checks all three; a Python reader checks
words and cases (`Route.read`), and everyone else takes them as they come.

So a new word in an answer that Python reads has to reach the reader first. The check can't see a deploy, so the
service says so in its own code, with FIRST on the word: README.md, "A new word".

What is going away is marked `deprecated` first; once that is on the registry's main it may be deleted. A field's
default may change: what it means to leave one out is up to the service that reads it.

oasdiff, the usual tool, doesn't look inside a field that may be null, which is where most of our
messages sit, and it judges a request apart from an answer; here a journal holds both.
"""

from __future__ import annotations

import operator
from typing import Any, Iterator, Optional, Union

from gen.contract import FIRST, Choice, Command, Contract, Field, Message, Route, Scalar, Shape, Type, Words
from gen.documents import Document

# A limit's new value against its old one, when it refuses nothing new. Any other limit has to stay as it is.
LOOSER = {**dict.fromkeys(("minimum", "exclusiveMinimum", "minLength", "minItems", "minProperties"), operator.le),
          **dict.fromkeys(("maximum", "exclusiveMaximum", "maxLength", "maxItems", "maxProperties"), operator.ge),
          "keys": lambda now, was: set(now) >= set(was)}      # the words that may be a map's keys

GOING = "mark it deprecated first, and delete it once that is out"

# What a value of the first kind may be read as, besides itself.
ALSO = {"int": ("number",), "date": ("text",), "time": ("text",), "word": ("text",), "map": ("row",)}


def breaks(old: Contract, new: Contract, document: Document) -> list[str]:
    """A line for each change from `old` to `new` that an end still on `old`, or a journal it wrote, can't take."""
    newer = _Reads(new, old, newer=True, checks=True, keeps=document.kept)
    older = _Reads(old, new, newer=False, checks=document.checked, keeps=document.kept)
    asked, answered = ((older, newer), (older, newer)) if document.kept else ((newer,), (older,))
    now, lines = _calls(new), []
    for call, was in _calls(old).items():
        if call in now:
            for end, readers in (("takes", asked), ("answers", answered)):
                for reads in readers:
                    lines += reads.body(f"{call} {end}", getattr(was, end), getattr(now[call], end))
        elif not was.deprecated:
            lines.append(f"{call} is gone: {GOING}")
    return list(dict.fromkeys(lines))


def _calls(contract: Contract) -> dict[str, Union[Route, Command]]:
    """What is called, by what the check calls it."""
    return {**{f"{r.method} {r.path}": r for r in contract.routes}, **{f"{c.object}/{c.handler}": c for c in contract.commands}}


class _Reads:
    """Whether an end on `reader` takes whatever an end on `writer` writes: a line for each thing it may not."""

    def __init__(self, reader: Contract, writer: Contract, *, newer: bool, checks: bool, keeps: bool):
        self.reader, self.writer = reader, writer
        self.newer = newer         # the reader is the newer end
        self.checks = checks       # it refuses a word or a case it doesn't know
        self.keeps = keeps         # it stores or passes on what it reads: a field it doesn't know would be lost
        self.seen: set[tuple[str, str]] = set()

    def turn(self, reads: Any, writes: Any) -> tuple[Any, Any]:
        """What was there before, and what is there now."""
        return (writes, reads) if self.newer else (reads, writes)

    def changed(self, where: str, reads: Optional[Shape], writes: Optional[Shape]) -> str:
        was, now = self.turn((self.reader, reads), (self.writer, writes))
        return f"{where} was {_name(*was)}, now {_name(*now)}"

    def body(self, where: str, was: Optional[Shape], now: Optional[Shape]) -> Iterator[str]:
        reads, writes = self.turn(was, now)
        if reads and writes:
            yield from self.shape(where, reads, writes)
        elif reads or writes and self.newer and self.keeps:
            yield self.changed(where, reads, writes)

    def shape(self, where: str, reads: Shape, writes: Shape) -> Iterator[str]:
        a, b = _named(self.reader, reads), _named(self.writer, writes)
        r, w = (t.shape if isinstance(t, Scalar) else s for t, s in ((a, reads), (b, writes)))
        if isinstance(a, Message) and isinstance(b, Message):
            yield from self.message(a, b)             # its name isn't on the wire, so it may change
        elif isinstance(a, Words) and isinstance(b, Words):
            yield from self.known(a.name if self.newer else b.name, a.words, b.words, b.first)
        elif isinstance(a, Choice) and isinstance(b, Choice):
            yield from self.choice(a, b)
        elif isinstance(a, Scalar) and isinstance(b, Scalar) and a.name != b.name:
            was, now = self.turn(a.name, b.name)      # an id under another name counts something else
            yield f"{where} was {was}, now {now}"
        elif r.inside() and r.kind == w.kind and len(r.parts) == len(w.parts) and (w.whole or not r.whole):
            for i, (x, y) in enumerate(zip(r.inside(), w.inside()), 1):      # a list, a map, a tuple
                part = f"{where}, part {i}" if r.parts else where
                yield from self.shape(part, x, y)
                if y.nullable and not x.nullable:
                    yield f"{part}: " + "{} before, now {}".format(*self.turn("an item is never null", "an item may be null"))
        elif not self.same(r, a, w, b):
            yield self.changed(where, reads, writes)
        if self.newer:
            yield from _tighter(where, _limits(writes, b), _limits(reads, a))

    def same(self, r: Shape, a: Optional[Type], w: Shape, b: Optional[Type]) -> bool:
        """Whether a value of one kind can be read as another."""
        if r.kind == "any":
            return True
        if isinstance(a, Words) and w.kind == "text":       # any word at all, now
            return not self.checks and not self.keeps
        if isinstance(a, (Words, Message, Choice)) or r.inside():
            return False
        if isinstance(b, (Words, Message, Choice)):
            return r.kind == ("text" if isinstance(b, Words) else "row")
        return r.kind in (w.kind, *ALSO.get(w.kind, ())) and (r.kind != "word" or r.name == w.name)

    def choice(self, reads: Choice, writes: Choice) -> Iterator[str]:
        name = (reads if self.newer else writes).name
        if (reads.name, writes.name) in self.seen:
            return
        self.seen.add((reads.name, writes.name))
        if reads.tag != writes.tag:
            was, now = self.turn(reads.tag, writes.tag)
            yield f"{name}: its cases were told apart by {was}, now by {now}"
            return
        yield from self.known(name, reads.cases, writes.cases, writes.first)
        for word in reads.cases:
            if word in writes.cases:
                yield from self.message(self.reader.types[reads.cases[word]], self.writer.types[writes.cases[word]])

    def known(self, name: str, reads: dict[str, str], writes: dict[str, str], first: frozenset[str]) -> Iterator[str]:
        """The words, of a set or of a choice's cases, that a reader which checks them would refuse."""
        unknown = [word for word in writes if word not in reads and (self.newer or word not in first)]
        if unknown and self.newer:
            yield f"{name} no longer has {', '.join(unknown)}"
        elif unknown and self.checks:
            yield (f"{name} has {', '.join(unknown)} now, which a reader refuses until its own copy has it: deploy the "
                   f"readers first, and mark it {FIRST} to say so")

    def message(self, reads: Message, writes: Message) -> Iterator[str]:
        if (reads.name, writes.name) in self.seen:
            return
        self.seen.add((reads.name, writes.name))
        name = (reads if self.newer else writes).name
        yield from self.fields(f"{name}.", reads.fields, writes.fields, closed=name if reads.closed else "")

    def fields(self, where: str, reads: dict[str, Field], writes: dict[str, Field], closed: str = "") -> Iterator[str]:
        for key, f in reads.items():
            g = writes.get(key)
            if g is None:
                if f.required and self.newer:
                    yield f"{where}{key} is new and always there: what an older build wrote doesn't have it"
                elif f.required and not f.deprecated:
                    yield f"{where}{key} is gone: {GOING}"
                continue
            yield from self.shape(f"{where}{key}", f.shape, g.shape)
            for less, words in ((f.required and not g.required, ("always there", "may be left out")),
                                (g.nullable and not f.nullable and f.shape.kind != "any", ("never null", "may be null"))):
                if less:
                    yield f"{where}{key}: " + "{} before, now {}".format(*self.turn(*words))
        for key, g in writes.items():
            if key not in reads and self.newer and not g.deprecated and (self.keeps or closed):
                yield f"{where}{key} is gone" + ("" if self.keeps else f", and {closed} refuses a field it doesn't know") + f": {GOING}"


def _named(contract: Contract, shape: Shape) -> Optional[Type]:
    return contract.types[shape.name] if shape.kind == "named" else None


def _limits(shape: Shape, named: Optional[Type]) -> dict[str, Any]:
    return {**named.shape.limits, **shape.limits} if isinstance(named, Scalar) else shape.limits


def _tighter(where: str, was: dict[str, Any], now: dict[str, Any]) -> Iterator[str]:
    """The limits that would refuse a value `was` let through."""
    for limit, value in now.items():
        if limit not in was or not LOOSER.get(limit, operator.eq)(value, was[limit]):
            yield f"{where}: its {limit} was {was.get(limit, 'not set')}, now {value}"


def _name(contract: Contract, shape: Optional[Shape]) -> str:
    if shape is None:
        return "nothing"
    if named := _named(contract, shape):
        what = {Message: "a message", Words: "words", Choice: "a choice"}.get(type(named)) or named.shape.kind
        return f"{named.name} ({what})"
    return _plain(shape)


def _plain(shape: Shape) -> str:
    inside = ", ".join(map(_plain, shape.inside()))
    if shape.kind == "map":
        return f"a map of {inside}{' by whole numbers' if shape.whole else ''}"
    if inside:
        return f"a {shape.kind} of {inside}"
    return f'always "{shape.name}"' if shape.kind == "word" else shape.name or shape.kind
