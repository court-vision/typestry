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

import json
import operator
from typing import Any, Collection, Iterator, Optional, Union

from gen.contract import FIRST, Choice, Command, Contract, Field, Message, Route, Scalar, Shape, Type, Words
from gen.documents import Document

# A limit's new value against its old one, when it refuses nothing new. Any other limit has to stay as it is.
LOOSER = {**dict.fromkeys(("minimum", "exclusiveMinimum", "minLength", "minItems", "minProperties"), operator.le),
          **dict.fromkeys(("maximum", "exclusiveMaximum", "maxLength", "maxItems", "maxProperties"), operator.ge),
          "keys": lambda now, was: set(now) >= set(was)}      # the words that may be a map's keys

GOING = "mark it deprecated first, and delete it once that is out"

# What a value of the first kind may be read as, besides itself.
ALSO = {"int": ("number",), "date": ("text",), "time": ("text",), "map": ("row",)}


def breaks(old: Contract, new: Contract, document: Document) -> list[str]:
    """A line for each change from `old` to `new` that an end still on `old`, or a journal it wrote, can't take."""
    newer = Reads(new, old, newer=True, checks=True, keeps=document.kept)
    older = Reads(old, new, newer=False, checks=document.checked, keeps=document.kept)
    asked, answered = ((older, newer), (older, newer)) if document.kept else ((newer,), (older,))
    now, lines = calls(new), []
    for call, was in calls(old).items():
        if call in now:
            for reads in asked if isinstance(was, Route) else ():
                lines += reads.query(f"{call} ?", was, now[call])
            for end, readers in (("takes", asked), ("answers", answered)):
                for reads in readers:
                    lines += reads.body(f"{call} {end}", getattr(was, end), getattr(now[call], end))
        elif not was.deprecated:
            lines.append(f"{call} is gone: {GOING}")
    if older.first and not document.kept:       # then a reader that has the word meets what the older service answers
        ahead = Reads(new, old, newer=True, checks=True, keeps=False)
        lines += [f"{line}. The readers go first, for a word that is new here too: make it two changes"
                  for call, was in calls(old).items() if call in now
                  for line in ahead.body(f"{call} answers", was.answers, now[call].answers)]
    return list(dict.fromkeys(lines))


def calls(contract: Contract) -> dict[str, Union[Route, Command]]:
    """What is called, by what the check calls it."""
    return {**{f"{r.method} {r.path}": r for r in contract.routes}, **{f"{c.object}/{c.handler}": c for c in contract.commands}}


class Reads:
    """Whether an end on `reader` takes whatever an end on `writer` writes: a line for each thing it may not."""

    def __init__(self, reader: Contract, writer: Contract, *, newer: bool, checks: bool, keeps: bool):
        self.reader, self.writer = reader, writer
        self.newer = newer         # the reader is the newer end
        self.checks = checks       # it refuses a word or a case it doesn't know
        self.keeps = keeps         # it stores or passes on what it reads: a field it doesn't know would be lost
        self.seen: set[tuple[str, str]] = set()
        self.first = False         # whether a word was let through because its readers have it first

    def turn(self, reads: Any, writes: Any) -> tuple[Any, Any]:
        """What was there before, and what is there now."""
        return (writes, reads) if self.newer else (reads, writes)

    def changed(self, where: str, reads: Optional[Shape], writes: Optional[Shape]) -> str:
        was, now = self.turn((self.reader, reads), (self.writer, writes))
        return f"{where} was {_name(*was)}, now {_name(*now)}"

    def query(self, where: str, was: Route, now: Route) -> Iterator[str]:
        reads, writes = self.turn(was, now)
        yield from self.fields(where, reads.query, writes.query)

    def body(self, where: str, was: Optional[Shape], now: Optional[Shape]) -> Iterator[str]:
        reads, writes = self.turn(was, now)
        if reads and writes:
            yield from self.shape(where, reads, writes)
            if _null(reads, writes):
                yield f"{where}: " + "{} before, now {}".format(*self.turn("never null", "may be null or left out"))
        elif reads and not reads.nullable or writes and self.newer and self.keeps:
            yield self.changed(where, reads, writes)

    def shape(self, where: str, reads: Shape, writes: Shape) -> Iterator[str]:
        (a, r), (b, w) = _named(self.reader, reads), _named(self.writer, writes)
        if r.kind == "any":
            return
        if isinstance(a, Message) and isinstance(b, Message):
            yield from self.message(a, b)             # its name isn't on the wire, so it may change
        elif isinstance(a, Scalar) and isinstance(b, Scalar) and a.name != b.name:
            was, now = self.turn(a.name, b.name)      # an id under another name counts something else
            yield f"{where} was {was}, now {now}"
        elif (x := _words(a, r)) is not None and (y := _words(b, w)) is not None:
            if not all(_kinds(x) & {kind, *ALSO.get(kind, ())} for kind in _kinds(y)):
                was, now = self.turn(*(" and ".join(sorted(_kinds(words))) for words in (x, y)))
                yield f"{self.called(where, a, b)}: its words were {was}, now {now}"
                return
            yield from self.known(self.called(where, a, b), x, y, b.first if isinstance(b, Words) else ())
        elif (x := _cases(a, r)) and (y := _cases(b, w)):
            yield from self.cases(self.called(where, a, b), x, y, b.first if isinstance(b, Choice) else ())
        elif len(parts := _parts(a, r)) > 1 or len(_parts(b, w)) > 1:
            for part in _parts(b, w):
                like = [p for p in parts if p == part] or [p for p in parts if self.like(p, part)]
                if not like:
                    yield self.changed(where, reads, writes)
                    return
                yield from self.best(where, like, part)
        elif not self.like(r, w):
            yield self.changed(where, reads, writes)
        else:
            for part, p, q in _pairs(where, r, w):
                yield from self.shape(part, p, q)
                if _null(p, q):
                    yield f"{part}: " + "{} before, now {}".format(*self.turn("an item is never null", "an item may be null"))
        if self.newer:
            yield from _tighter(where, _limits(writes, b), _limits(reads, a))

    def best(self, where: str, reads: list[Shape], writes: Shape) -> Iterator[str]:
        """What is wrong with a value of a union when read as the kind that suits it best: nothing, if one takes it."""
        seen, tried = self.seen, []
        for kind in reads:
            self.seen = set(seen)       # what one kind found out about a message inside, the next has to ask again
            tried.append((list(self.shape(where, kind, writes)), self.seen))
            if not tried[-1][0]:
                break
        lines, self.seen = min(tried, key=lambda one: len(one[0]))
        yield from lines

    def like(self, reads: Shape, writes: Shape) -> bool:
        """Whether a value of one kind can be read as another, before looking inside. Two messages with different names
        are two kinds here, since this is asked of the parts of a union."""
        (a, r), (b, w) = _named(self.reader, reads), _named(self.writer, writes)
        x, y = _words(a, r), _words(b, w)
        if x is not None:       # any word at all, now
            return y is not None or w.kind in _kinds(x) and not self.checks and not self.keeps
        if y is not None:
            return all(r.kind in (kind, *ALSO.get(kind, ())) for kind in _kinds(y))
        if r.kind == w.kind == "stream":
            # An event that a page doesn't know is stepped over. One that is no longer said to be what it was isn't
            return bool(w.words) or not r.words
        if r.kind == w.kind and r.inside():
            return len(r.parts) == len(w.parts) and (w.whole or not r.whole)
        if "named" in (r.kind, w.kind):
            return r.kind == "row"
        if r.kind == w.kind == "row":
            return self.hands_on(r, w)
        return r.kind in (w.kind, *ALSO.get(w.kind, ()))

    def hands_on(self, r: Shape, w: Shape) -> bool:
        """Whether what one end has as another contract's message is that at the other end too, with each field of it that is
        read. When it is only now said to be one, that is no change to what was sent before."""
        return not r.name or r.name == w.name and set(w.words) <= set(r.words) or self.newer and not w.name

    def called(self, where: str, a: Optional[Type], b: Optional[Type]) -> str:
        """What to call a set of words or a choice: its name now, or where it is."""
        now = a if self.newer else b
        return now.name if now else where

    def cases(self, name: str, reads: tuple[str, dict[str, str]], writes: tuple[str, dict[str, str]],
              first: Collection[str]) -> Iterator[str]:
        (tag, known), (told, sent) = reads, writes
        if tag != told:
            was, now = self.turn(tag, told)
            yield f"{name}: its cases were told apart by {was}, now by {now}"
            return
        yield from self.known(name, known, sent, first)
        for word in known:
            if word in sent:
                yield from self.message(self.reader.types[known[word]], self.writer.types[sent[word]])

    def known(self, name: str, reads: Collection[Any], writes: Collection[Any], first: Collection[Any]) -> Iterator[str]:
        """The words, of a set or of a choice's cases, that a reader which checks them would refuse."""
        new = [word for word in writes if word not in reads]
        self.first = self.first or self.checks and not self.newer and any(word in first for word in new)
        unknown = ", ".join(str(word) for word in new if self.newer or word not in first)
        if unknown and self.newer:
            yield f"{name} no longer has {unknown}"
        elif unknown and self.checks:
            yield (f"{name} has {unknown} now, which a reader refuses until its own copy has it: deploy the "
                   f"readers first, and mark it {FIRST} to say so")

    def message(self, reads: Message, writes: Message) -> Iterator[str]:
        if (reads.name, writes.name) in self.seen:
            return
        self.seen.add((reads.name, writes.name))
        name = (reads if self.newer else writes).name
        if not self.hands_on(reads.over or Shape("row"), writes.over or Shape("row")):
            yield f"{name} " + "had the fields of {} too, now {}".format(*(_plain(over) if over else "none" for over in self.turn(reads.over, writes.over)))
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


def _named(contract: Contract, shape: Shape) -> tuple[Optional[Type], Shape]:
    """The type a shape names, if it does, and the shape without it: an id's is its number's."""
    named = contract.types[shape.name] if shape.kind == "named" else None
    return named, named.shape if isinstance(named, Scalar) else shape


def _null(reads: Shape, writes: Shape) -> bool:
    """Whether a null may be written that isn't read."""
    return writes.nullable and not reads.nullable and reads.kind != "any"


def _words(named: Optional[Type], shape: Shape) -> Optional[Collection[Any]]:
    """The words of a set, with a name of its own or without."""
    return named.words if isinstance(named, Words) else shape.words if shape.kind == "words" else None


def _kinds(words: Collection[Any]) -> set[str]:
    return {next(kind for of, kind in ((str, "text"), (bool, "bool"), (int, "int"), (float, "number")) if isinstance(word, of))
            for word in words}


def _cases(named: Optional[Type], shape: Shape) -> Optional[tuple[str, dict[str, str]]]:
    """The field that tells a choice's messages apart, and which message each word in it says."""
    if isinstance(named, Choice):
        return named.tag, named.cases
    tagged = shape.kind == "union" and shape.words
    return (shape.name, dict(zip(shape.words, (part.name for part in shape.parts)))) if tagged else None


def _parts(named: Optional[Type], shape: Shape) -> tuple[Shape, ...]:
    """The shapes a value may have."""
    if isinstance(named, Choice):
        return tuple(Shape("named", name) for name in named.cases.values())
    return shape.parts if shape.kind == "union" else (shape,)


def _pairs(where: str, reads: Shape, writes: Shape) -> Iterator[tuple[str, Shape, Shape]]:
    """What two shapes of one kind are made of, each with its like, and what to call it: a stream's events by their names,
    and what a list, a map or a tuple is of by where it is."""
    if reads.kind == "stream":
        sent = dict(zip(writes.words, writes.parts))
        yield from ((f"{where}, {name}", data, sent[name]) for name, data in zip(reads.words, reads.parts) if name in sent)
        return
    for i, (p, q) in enumerate(zip(reads.inside(), writes.inside()), 1):
        yield f"{where}, part {i}" if reads.parts else where, p, q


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
    if named := _named(contract, shape)[0]:
        what = {Message: "a message", Words: "words", Choice: "a choice"}.get(type(named)) or named.shape.kind
        return f"{named.name} ({what})"
    return _plain(shape)


def _plain(shape: Shape) -> str:
    inside = ", ".join(map(_plain, shape.inside()))
    if shape.kind == "map":
        return f"a map of {inside}{' by whole numbers' if shape.whole else ''}"
    if shape.kind == "union":
        return " or ".join(map(_plain, shape.parts))
    if shape.kind == "row" and shape.words:
        return f"{shape.name} without {', '.join(shape.words)}"
    if inside:
        return f"a {shape.kind} of {inside}"
    return f"always {json.dumps(shape.words[0])}" if len(shape.words) == 1 else shape.name or shape.kind
