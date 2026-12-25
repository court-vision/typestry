# Generated from typestry.toml and gen/route.py by python -m gen. Do not edit.
"""
The shape of every message that crosses a Court Vision service, for whoever calls them from Python. A module
per document, generated from its contract: its messages as TypedDicts, and a `Route` per call it answers.

    from typestry import a_document

    answer = a_document.A_ROUTE.read(response.content)      # a type checker knows its fields
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
from typing import Any, Generic, TypeVar

import typing_extensions
from pydantic import TypeAdapter

# The older way to write them, on purpose: a checker works out for itself how `class Route[Takes, Answers]`
# varies, finds that nothing here holds a `Takes`, and then lets any body through for any route.
Takes = TypeVar("Takes")
Answers = TypeVar("Answers")
Query = typing_extensions.TypeVar("Query", default=None)


@dataclass(frozen=True)
class Route(Generic[Takes, Answers, Query]):
    """A call a service answers: where it is, what it takes and what it answers. A type checker holds a
    function that takes a `Route[Takes, Answers]` and a `Takes` to sending that route's own message, and lets
    it have no route that also takes something after the ?, which is a `Route[Takes, Answers, Query]`."""

    name: str
    method: str
    path: str       # with its parameters in braces: "/players/{player_id}"
    takes: Any      # the message's type; None when the route has no body
    answers: Any
    query: Any = None       # the type of what may follow the ?; None when nothing does

    @cached_property
    def _reader(self) -> TypeAdapter[Answers]:
        return TypeAdapter(self.answers)

    def read(self, body: bytes | str) -> Answers:
        """The answer in a response's body, checked against the contract's types and words, as plain dicts. Fields
        this copy of the contract doesn't know are left out; a value's limits (its least, its length) are the
        service's to keep, and aren't checked again. Raises pydantic's ValidationError, a ValueError, on an answer
        that isn't one. A route that answers nothing has an empty body."""
        if self.answers is None and not body:
            body = b"null"
        return self._reader.validate_json(body, strict=True)
