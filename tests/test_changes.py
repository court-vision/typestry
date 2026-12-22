"""What an older build can take from a newer contract, and what it can't."""

import copy

import pytest
from conftest import maybe, ref

from gen.changes import breaks
from gen.contract import read


def found(document, edit, first=lambda d: None):
    old = copy.deepcopy(document)
    first(old)
    new = copy.deepcopy(old)
    edit(new)
    return breaks(read("desk", old), read("desk", new))


def props(d, name):
    return d["components"]["schemas"][name]["properties"]


def rename(d):
    """The message is called something else, everywhere: its name isn't on the wire."""
    d["components"]["schemas"]["CallOff"] = d["components"]["schemas"].pop("CancelPickup")
    for op in (d["webhooks"]["Pickup/cancel"], d["paths"]["/pickups/{pickup_id}/cancel"]):
        op["post"]["requestBody"]["content"]["application/json"]["schema"] = ref("CallOff")


@pytest.mark.parametrize("edit", [
    lambda d: None,
    rename,
    lambda d: props(d, "CancelPickup").update(why=maybe({"type": "string"})),
    lambda d: props(d, "CancelPickup").update(loud={"type": "boolean", "default": False}),
    lambda d: props(d, "CancelPickup")["team_id"].update(description="other words"),
    lambda d: d["components"]["schemas"]["Outcome"].update(enum=["cancelled", "not_found", "late"], **{
        "x-enum-descriptions": ["a", "b", "c"]}),
    lambda d: props(d, "CancelPickup").update(team_id={"type": "integer"}),                     # the id lost its name
    lambda d: d["paths"].update({"/new": {"get": {"operationId": "new", "responses": {}}}}),
    lambda d: d["paths"]["/pickups/{pickup_id}/cancel"]["post"].update(operationId="call_off"),
    lambda d: d["components"]["schemas"]["TeamId"].update(exclusiveMinimum=-1),
    lambda d: d["components"]["schemas"]["TeamId"].pop("exclusiveMinimum"),
])
def test_a_change_it_can(document, edit):
    assert found(document, edit) == []


@pytest.mark.parametrize("edit, says", [
    (lambda d: props(d, "CancelPickup").pop("quiet"), ["CancelPickup.quiet is gone"]),
    (lambda d: (props(d, "Answer").update(at=props(d, "Answer").pop("due_at"))), ["Answer.due_at is gone"]),
    (lambda d: (props(d, "CancelPickup").update(user_id={"type": "integer"}),
                d["components"]["schemas"]["CancelPickup"]["required"].append("user_id")), ["user_id is new and always"]),
    (lambda d: props(d, "CancelPickup").update(team_id=ref("EspnPlayerId")), ["team_id was TeamId, now EspnPlayerId"]),
    (lambda d: d["components"]["schemas"]["TeamId"].update(type="string"), ["team_id was TeamId (int), now TeamId (text)"]),
    (lambda d: props(d, "Answer").update(days={"type": "array", "items": {"type": "string"}}), ["Answer.days was date, now text"]),
    (lambda d: props(d, "Answer").update(days={"type": "string"}), ["Answer.days was a list of date, now text"]),
    (lambda d: d["components"]["schemas"]["Outcome"].update(enum=["cancelled"], **{"x-enum-descriptions": ["a"]}),
     ["Outcome no longer has not_found"]),
    (lambda d: d["components"]["schemas"]["Answer"]["required"].remove("days") or props(d, "Answer").update(
        days=maybe({"type": "array", "items": {"type": "string", "format": "date"}})),
     ["Answer.days: always there before, now may be left out", "Answer.days: never null before, now may be null"]),
    (lambda d: d["paths"].clear(), ["POST /pickups/{pickup_id}/cancel is gone"]),
    (lambda d: d["webhooks"].clear(), ["Pickup/cancel is gone"]),
    (lambda d: d["paths"]["/pickups/{pickup_id}/cancel"]["post"].pop("requestBody"), ["takes was CancelPickup (a message), now nothing"]),
    (lambda d: d["components"]["schemas"]["TeamId"].update(exclusiveMinimum=100),
     ["CancelPickup.team_id: its exclusiveMinimum was 0, now 100"]),
    (lambda d: d["components"]["schemas"]["TeamId"].update(maximum=9), ["team_id: its maximum was not set, now 9"]),
    (lambda d: props(d, "CancelPickup").update(team_id={"type": "integer", "exclusiveMinimum": 5}), ["was 0, now 5"]),
    (lambda d: props(d, "Answer")["days"].update(maxItems=7), ["Answer.days: its maxItems was not set, now 7"]),
    (lambda d: props(d, "Answer")["days"]["items"].update(format="uuid"), ["was date, now text", "its format was not set"]),
    # The same name, and another thing altogether.
    (lambda d: d["components"]["schemas"].update(Outcome={"type": "object", "required": ["code"], "properties": {
        "code": {"type": "string"}}}), ["Answer.outcome was Outcome (words), now Outcome (a message)"]),
    (lambda d: d["components"]["schemas"].update(CancelPickup={"type": "string", "enum": ["now"]}),
     ["Pickup/cancel takes was CancelPickup (a message), now CancelPickup (words)", "/cancel takes was CancelPickup"][::-1]),
    (lambda d: props(d, "Answer").update(outcome={"type": "string"}), ["Answer.outcome was Outcome (words), now text"]),
])
def test_a_change_it_cant(document, edit, says):
    lines = found(document, edit)
    assert len(lines) == len(says) and all(s in line for s, line in zip(says, lines)), lines


def test_what_was_deprecated_may_go(document):
    def deprecate(d):
        props(d, "CancelPickup")["quiet"]["deprecated"] = True
        d["paths"]["/pickups/{pickup_id}/cancel"]["post"]["deprecated"] = True

    def drop(d):
        props(d, "CancelPickup").pop("quiet")
        d["paths"].clear()

    assert found(document, drop, first=deprecate) == []
    assert len(found(document, lambda d: (deprecate(d), drop(d)))) == 2   # not in one change
