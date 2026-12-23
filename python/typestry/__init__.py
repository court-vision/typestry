"""
The shape of every message that crosses a Court Vision service, for the Python services that call it. A module
per service, generated from its contract: its messages as TypedDicts, and a `Route` per call it answers.

    from typestry import data_platform

    answer = data_platform.TRIGGER_LIVE_STATS.read(response.content)
    answer["data"].get("sheet")     # a type checker knows it is a LiveSheet, or null
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
from typing import Any, Generic, TypeVar

from pydantic import TypeAdapter

# The older way to write them, on purpose: a checker works out for itself how `class Route[Takes, Answers]`
# varies, finds that nothing here holds a `Takes`, and then lets any body through for any route.
Takes = TypeVar("Takes")
Answers = TypeVar("Answers")


@dataclass(frozen=True)
class Route(Generic[Takes, Answers]):
    """A call a service answers: where it is, what it takes and what it answers. A type checker holds a
    function that takes a `Route[Takes, Answers]` and a `Takes` to sending that route's own message."""

    name: str
    method: str
    path: str       # with its parameters in braces: "/players/{player_id}"
    takes: Any      # the message's type; None when the route has no body
    answers: Any

    @cached_property
    def _reader(self) -> TypeAdapter[Answers]:
        return TypeAdapter(self.answers)

    def read(self, body: bytes | str) -> Answers:
        """The answer in a response's body, checked against the contract, as plain dicts. Fields this copy of
        the contract doesn't know are left out. Raises pydantic's ValidationError, a ValueError, on an answer
        that isn't one."""
        return self._reader.validate_json(body, strict=True)
