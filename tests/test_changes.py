"""
What an older build can take from a newer contract, and what it can't: first of a document whose messages are
kept, then of a live one.
"""

import copy

import pytest
from conftest import KEPT, LIVE, maybe, ref

from gen.changes import breaks
from gen.contract import read
from gen.documents import Document


def found(document, edit, first=lambda d: None, by=KEPT):
    old = copy.deepcopy(document)
    first(old)
    new = copy.deepcopy(old)
    edit(new)
    return breaks(read("desk", old), read("desk", new), by)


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


# Live: the new server reads what an older caller asks (CancelPickup), and that caller reads its answer (Answer).

PAGE = Document({"scout": "typescript"}, kept=False)


def required(d, name, *fields):
    d["components"]["schemas"][name]["required"] += fields


def gains_a_word(d, **mark):
    d["components"]["schemas"]["Outcome"].update(enum=["cancelled", "not_found", "late"], **{"x-enum-descriptions": [""] * 3}, **mark)


@pytest.fixture
def live(document):
    del document["webhooks"]
    return document


def operation(d):
    return d["paths"]["/pickups/{pickup_id}/cancel"]["post"]


@pytest.mark.parametrize("edit", [
    lambda d: (props(d, "Answer").update(at={"type": "string"}), required(d, "Answer", "at")),      # the everyday one
    lambda d: props(d, "Answer").pop("pickup"),                                                     # it may be left out
    lambda d: required(d, "Answer", "due_at"),
    lambda d: props(d, "Answer").update(due_at={"type": "string", "format": "date-time"}),
    lambda d: props(d, "Answer").update(outcome=ref("Outcome", maxLength=4)),
    lambda d: d["components"]["schemas"]["Outcome"].update(enum=["cancelled"], **{"x-enum-descriptions": ["a"]}),
    lambda d: gains_a_word(d, **{"x-readers-first": ["late"]}),
    lambda d: gains_a_word(d, **{"x-readers-first": True}),
    lambda d: props(d, "CancelPickup").pop("quiet"),
    lambda d: (props(d, "CancelPickup").update(team_id={"type": "number"}), d["components"]["schemas"]["CancelPickup"].update(required=[])),
    lambda d: operation(d).pop("requestBody"),
])
def test_a_live_change_it_can(live, edit):
    assert found(live, edit, by=LIVE) == []


@pytest.mark.parametrize("edit, says", [
    (lambda d: props(d, "Answer").pop("days"), ["Answer.days is gone: mark it deprecated first"]),
    (lambda d: d["components"]["schemas"]["Answer"]["required"].remove("days"),
     ["Answer.days: always there before, now may be left out"]),
    (lambda d: props(d, "Answer").update(days=maybe({"type": "array", "items": {"type": "string", "format": "date"}})),
     ["Answer.days: never null before, now may be null"]),
    (lambda d: props(d, "Answer").update(days={"type": "string"}), ["Answer.days was a list of date, now text"]),
    (lambda d: props(d, "Answer")["days"].update(items=maybe({"type": "string", "format": "date"})),
     ["Answer.days: an item is never null before, now an item may be null"]),
    (gains_a_word, ["Outcome has late now, which a reader refuses until its own copy has it: deploy the readers first"]),
    (lambda d: props(d, "Answer").update(outcome={"type": "string"}), ["Answer.outcome was Outcome (words), now text"]),
    (lambda d: operation(d)["responses"].pop("200"), ["answers was Answer (a message), now nothing"]),
    (lambda d: d["paths"].clear(), ["POST /pickups/{pickup_id}/cancel is gone"]),
    (lambda d: (props(d, "CancelPickup").update(user_id={"type": "integer"}), required(d, "CancelPickup", "user_id")),
     ["CancelPickup.user_id is new and always there: what an older build wrote doesn't have it"]),
    (lambda d: required(d, "CancelPickup", "quiet"), ["CancelPickup.quiet: may be left out before, now always there"]),
    (lambda d: props(d, "CancelPickup").update(add_player_id=ref("EspnPlayerId")),
     ["CancelPickup.add_player_id: may be null before, now never null"]),
    (lambda d: props(d, "CancelPickup").update(team_id=ref("EspnPlayerId")), ["CancelPickup.team_id was TeamId, now EspnPlayerId"]),
    (lambda d: d["components"]["schemas"]["TeamId"].update(maximum=9), ["CancelPickup.team_id: its maximum was not set, now 9"]),
])
def test_a_live_change_it_cant(live, edit, says):
    lines = found(live, edit, by=LIVE)
    assert len(lines) == len(says) and all(s in line for s, line in zip(says, lines)), lines


def test_a_word_that_goes_to_the_readers_first(live):
    """They read what the older service answers until it has deployed too, so nothing else may ask it to go first."""
    def both(d):
        gains_a_word(d, **{"x-readers-first": ["late"]})
        props(d, "Answer").update(at={"type": "string"})
        required(d, "Answer", "at")

    line, = found(live, both, by=LIVE)
    assert line == ("Answer.at is new and always there: what an older build wrote doesn't have it. The readers go first, "
                    "for a word that is new here too: make it two changes")
    assert found(live, both, by=PAGE) == []


@pytest.mark.parametrize("by", [LIVE, PAGE])
def test_words_that_become_numbers(live, by):
    def words(*enum):
        return lambda d: props(d, "Answer").update(side={"enum": list(enum)})

    assert found(live, words(1, 2), first=words("you", "them"), by=by) == ["Answer.side: its words were text, now int"]


@pytest.mark.parametrize("order", [1, -1])
def test_a_union_reads_a_value_as_the_kind_that_suits_it(live, order):
    """Two lists look alike from outside, so which one takes it shows only once each is tried."""
    def union(*kinds):
        return {"anyOf": [{"type": "array", "items": {"type": k}} for k in kinds[::order]]}

    def one(kind):
        return lambda d: props(d, "Answer").update(tags={"type": "array", "items": {"type": kind}})

    first = lambda d: props(d, "Answer").update(tags=union("string", "number"))     # noqa: E731
    assert found(live, one("integer"), first=first, by=LIVE) == []
    assert len(found(live, one("boolean"), first=first, by=LIVE)) == 1


def test_a_body_it_didnt_need(live):
    body = operation(live)["requestBody"]
    lines = found(live, lambda d: operation(d).update(requestBody=body), first=lambda d: operation(d).pop("requestBody"), by=LIVE)
    assert lines == ["POST /pickups/{pickup_id}/cancel takes was nothing, now CancelPickup (a message)"]


def test_a_server_that_refuses_a_field_it_doesnt_know(live):
    def close(d):
        d["components"]["schemas"]["CancelPickup"]["additionalProperties"] = False

    def drop(d):
        props(d, "CancelPickup").pop("quiet")

    line, = found(live, drop, first=close, by=LIVE)
    assert line.startswith("CancelPickup.quiet is gone, and CancelPickup refuses a field it doesn't know: mark it deprecated")
    assert found(live, drop, first=lambda d: (close(d), props(d, "CancelPickup")["quiet"].update(deprecated=True)), by=LIVE) == []


def test_a_page_takes_any_word(live):
    assert found(live, gains_a_word, by=PAGE) == []
    assert found(live, lambda d: props(d, "Answer").update(outcome={"type": "string"}), by=PAGE) == []


@pytest.mark.parametrize("by, says", [(LIVE, ["Act has lock now, which a reader refuses"]), (PAGE, [])])
def test_a_new_case_of_a_choice(live, by, says):
    def case(word, **more):
        return {"type": "object", "required": ["do"], "properties": {"do": {"type": "string", "const": word}}, **more}

    def choose(d):
        d["components"]["schemas"]["Act"] = {"oneOf": [case("add"), case("drop")]}
        props(d, "Answer")["act"] = maybe(ref("Act"))

    def lock(d, **mark):
        d["components"]["schemas"]["Act"]["oneOf"].append(case("lock", **mark))

    lines = found(live, lock, first=choose, by=by)
    assert len(lines) == len(says) and all(s in line for s, line in zip(says, lines)), lines
    assert found(live, lambda d: lock(d, **{"x-readers-first": True}), first=choose, by=by) == []


def test_a_word_marked_as_schemars_does(live):
    """A word with a mark of its own is a const beside the plain ones."""
    def words(d, *more):
        d["components"]["schemas"]["Outcome"] = {"oneOf": [{"type": "string", "enum": ["cancelled", "not_found"]}, *more]}

    late = {"type": "string", "const": "late"}
    assert len(found(live, lambda d: words(d, late), by=LIVE)) == 1
    assert found(live, lambda d: words(d, {**late, "x-readers-first": True}), by=LIVE) == []
    # Once it is out the mark may go.
    assert found(live, lambda d: words(d, late), first=lambda d: words(d, {**late, "x-readers-first": True}), by=LIVE) == []
