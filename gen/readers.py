"""
What a new contract takes away that a reader still uses, by the reports that the readers' own CI leaves here (uses.py).

changes.py asks whether an older build can take a change, and lets go of what was marked deprecated. That says nothing of
whether the readers have let go of it. So a pull request that takes something away is held to their reports too: it fails
while one of them reads a field that would be gone, sends one, or calls a route that would, and says which.

A report has the names of the contract as that reader has it, so each field is followed from there to the new contract by
the calls that carry it: what a message is called isn't on the wire, and may change.

What a report can't say isn't guessed at:

- A reader that hasn't said which fields it uses may use any, so nothing is taken away until it has.
- A report is as old as the reader's last run on its main, so the time is beside what it says.
- A reader may hand a message on without reading a field of it. Whoever reads it then isn't a reader here (`Used.notes`).
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Collection, Iterable, Optional, Union

from gen.changes import Reads, calls
from gen.contract import Command, Contract, Message, Route, Shape, read
from gen.documents import Document
from gen.python import may_lack

HOWS = {"read": "reads", "sent": "sends"}
FAR = 50        # how many versions back to look for the one that a reader has
MANY = 25       # how many names to give before counting the rest
Git = Callable[..., Optional[str]]


@dataclass
class Gone:
    """What a contract has that a newer one doesn't, by the older one's names."""

    calls: set[str] = field(default_factory=set)
    # As a caller has them, "read" or "sent": the message, the field, and the call that lost it. Another may still have it.
    fields: dict[str, set[tuple[str, str, str]]] = field(default_factory=lambda: {how: set() for how in HOWS})

    def __bool__(self) -> bool:
        return bool(self.calls or any(self.fields.values()))

    def __str__(self) -> str:
        return _list([*self.calls, *(f"{m}.{f}" for those in self.fields.values() for m, f, _ in those)])

    def beyond(self, how: str, before: Gone) -> set[tuple[str, str]]:
        """The fields that went from some call since `before`."""
        return {(message, key) for message, key, _ in self.fields[how] - before.fields[how]}


def end(call: Union[Route, Command], how: str) -> Optional[Shape]:
    """What a caller of a service reads or sends in a call. A command goes the other way: its service sends it."""
    return call.answers if (how == "read") == isinstance(call, Route) else call.takes


def gone(old: Contract, new: Contract, only: Optional[Collection[str]] = None) -> Gone:
    """What `new` no longer has. `only`: of these calls."""
    was = {call: what for call, what in calls(old).items() if only is None or call in only}
    now, found = calls(new), Gone(was.keys() - calls(new).keys())
    for how in HOWS:
        met = set()       # what a call still has something in the place of
        for call in was.keys() - found.calls:
            before, after = end(was[call], how), end(now[call], how)
            walk = Reads(old, new, newer=False, checks=False, keeps=False)
            list(walk.body(call, before, after))
            pairs = walk.seen if after else {(name, None) for name in old.within([before])}       # the whole body may be gone
            met |= {name for name, other in pairs if other}
            found.fields[how] |= {(name, key, call) for name, other in pairs for key in _fields_of(old, name) - _fields_of(new, other)}
        for call in found.calls:       # what went with it may be in another, which is where a reader may have it from
            found.fields[how] |= {(name, key, call) for name in old.within([end(was[call], how)]) - met
                                  for key in _fields_of(old, name) - _fields_of(new, name)}
    return found


def _fields_of(contract: Contract, name: Optional[str]) -> set[str]:
    message = contract.types.get(name or "")
    return set(message.fields) if isinstance(message, Message) else set()


@dataclass
class Used:
    """What stands in the way of a change, and what the reports can't tell of it."""

    taken: Gone
    lines: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


def still_used(now: Contract, new: Contract, document: Document, git: Git) -> Optional[Used]:
    """What `new` takes away from `now`, the registry's, that a reader's report says it uses. None if it takes nothing."""
    found = Used(gone(now, new))
    if not found.taken:
        return None
    for reader, language in document.readers.items():
        report = json.loads(git("show", f"origin/uses/{reader}:uses/{reader}.json", ok=True) or "{}")
        asked = [(program["name"], reads) for program in report.get("programs", ()) for reads in program["reads"]
                 if reads["document"] == now.service]
        if not report or any("fields" not in reads for _, reads in asked):
            found.lines.append(f"{reader} hasn't said which fields it uses, so it may use any of these: {found.taken}. Run its checks "
                               "on its main, which say why if they can't tell")
            continue
        as_of = f"as of {report['at'][:16].replace('T', ' ')} UTC" if report["at"] else "at an unknown time"
        for program, reads in asked:
            who = reader if program == reader else f"{reader}'s {program}"
            if has := _as_read(now, reads, document, git):
                _compare(found, who, as_of, reads, has, now, new, strict=language == "python")
            else:
                found.lines.append(f"{who} pins {reads['pinned'][:7]}, and there is no {now.service} contract there to go by")
    return found


def _compare(found: Used, who: str, as_of: str, reads: dict[str, Any], has: Contract, now: Contract, new: Contract, *, strict: bool) -> None:
    """What one program of a reader's still uses, of what goes away between the contract it `has` and the new one. What
    `now` lacks already went before this. `strict`: it checks an answer whole, so a field it doesn't read counts too."""
    already, everything = gone(has, now), calls(has)
    called = {call for call, what in everything.items() if {call, getattr(what, "name", call)} & {*reads["names"]}}
    if some := called & gone(has, new).calls - already.calls:
        found.lines.append(f"{who} calls {_list(some)}, {as_of}")
    lost = gone(has, new, everything.keys() - some)       # and not each field that goes with those
    uses = {how: {(message, key) for message, hows in reads["fields"].items() for key in hows.get(how, ())} for how in HOWS}
    for how, does in HOWS.items():
        if some := uses[how] & lost.beyond(how, already):
            found.lines.append(f"{who} {does} {_fields(some)}, {as_of}")
    if strict:
        held = gone(has, new, called).beyond("read", already) - uses["read"] - may_lack(has)
        if some := {(message, key) for message, key in held if has.types[message].fields[key].required}:
            found.lines.append(f"{who} refuses an answer without {_fields(some)}, by the types it pins, {as_of}. Once that is "
                               "marked deprecated, have it pin a commit where it is")
    sent, touched = has.within(end(everything[call], "read") for call in called), {message for message, _ in uses["read"]}
    if some := {(message, key) for message, key in lost.beyond("read", already) if message in sent - touched}:
        found.notes.append(f"{who} is sent {_fields(some)} and reads nothing of what that is in. If it hands it on, or has types of "
                           "its own for it, make sure that nobody reads it there")


def _as_read(now: Contract, reads: dict[str, Any], document: Document, git: Git) -> Optional[Contract]:
    """The contract as a reader has it. One that pins none has a file of its own, which may be behind: the newest that has
    all it uses."""
    path, there = f"schemas/{now.service}.json", [reads["pinned"]]
    if not reads["pinned"]:
        there = (git("log", f"-{FAR}", "--format=%H", f"origin/{document.branch(now.service)}", "--", path, ok=True) or "").split()
    for sha in there:
        text = git("show", f"{sha}:{path}", ok=True)
        has = read(now.service, json.loads(text)) if text else None
        if has and (reads["pinned"] or _has_all(has, reads["fields"])):
            return has
    return None if reads["pinned"] else now


def _has_all(contract: Contract, fields: dict[str, dict[str, list[str]]]) -> bool:
    return all(isinstance(message := contract.types.get(name), Message) and {key for some in hows.values() for key in some} <= message.fields.keys()
               for name, hows in fields.items())


def _fields(some: Iterable[tuple[str, str]]) -> str:
    return _list(f"{message}.{key}" for message, key in some)


def _list(names: Iterable[str]) -> str:
    names = sorted(set(names))
    return ", ".join(f"`{name}`" for name in names[:MANY]) + (f" and {len(names) - MANY} more" if len(names) > MANY else "")
