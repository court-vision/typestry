"""
What a change takes away that a reader still uses: each way to still use it, each thing that isn't one, and what is said
when a report can't tell.
"""

import copy
import json

import pytest
from conftest import KEPT, LIVE, body, maybe, ref
from test_publish import ci, merge, publishes, registry, run     # noqa: F401  the registry in a folder, and its CI

from gen import python, uses
from gen.contract import read
from gen.documents import Document
from gen.readers import gone

PAGE = Document({"b": "typescript"}, kept=False, pinned=False)


@pytest.fixture
def report(registry, tmp_path, monkeypatch):     # noqa: F811
    """Puts what a reader uses on the registry, as the reader's CI does."""
    run(tmp_path, "git", "clone", "-q", registry, "reports")

    def one(reader, fields, names=(), document="desk", pinned="main", at="2026-12-23T09:30:00Z", program=None):
        there = tmp_path / "reports"
        run(there, "git", "fetch", "-q", "origin")
        reads = {"document": document, "pinned": pinned and run(there, "git", "rev-parse", f"origin/{pinned}"), "names": list(names)}
        with monkeypatch.context() as during:
            during.chdir(there)
            return uses.put({"reader": reader, "at": at, "searched": [] if fields is None else ["desk", "scout"], "programs": [
                {"name": program or reader, "reads": [reads if fields is None else {**reads, "fields": fields}]}]})
    return one


@pytest.fixture
def live(document):
    """Only what is asked and answered at once."""
    del document["webhooks"]
    return document


def without(document, message, *names, deprecated=False):
    """The document with some of a message's fields gone, or on their way."""
    changed = copy.deepcopy(document)
    shape = changed["components"]["schemas"][message]
    for name in names:
        if deprecated:
            shape["properties"][name] = {**shape["properties"][name], "deprecated": True}
        else:
            del shape["properties"][name]
            shape["required"] = [key for key in shape["required"] if key != name]
    return changed


def test_a_field_somebody_reads(table, publishes, ci, report, live):     # noqa: F811
    table("desk", LIVE)
    publishes(live)
    report("c", {"Answer": {"read": ["due_at"]}, "CancelPickup": {"sent": ["quiet"]}}, ["cancel_pickup"])

    code, out = ci(without(live, "Answer", "due_at"), "--branch", "x")
    assert code == 1 and "- c reads `Answer.due_at`, as of 2026-12-23 09:30 UTC." in out
    code, out = ci(without(live, "CancelPickup", "quiet"), "--branch", "x")
    assert code == 1 and "- c sends `CancelPickup.quiet`, as of" in out
    # nobody reads this one, and it may be left out: any reader has done without it
    code, out = ci(without(live, "Answer", "pickup"), "--branch", "x")
    assert code == 0 and "No reader uses what this takes away from the desk contract, by their own reports: `Answer.pickup`." in out

    assert report("c", {"Answer": {"read": ["outcome"]}}, ["cancel_pickup"], at="2026-12-23T10:00:00Z") == "has it now"
    assert ci(without(live, "Answer", "due_at"), "--branch", "x")[0] == 0


def test_a_reader_that_has_not_said(table, publishes, ci, report, live):     # noqa: F811
    table("desk", LIVE)
    publishes(live)
    more = copy.deepcopy(live)
    more["components"]["schemas"]["Answer"]["properties"]["new"] = maybe({"type": "string"})
    assert ci(more, "--branch", "x")[0] == 0                      # nothing is taken away, so nobody is asked
    less = without(live, "Answer", "due_at")
    said = "- c hasn't said which fields it uses, so it may use any of these: `Answer.due_at`. Run its checks on its main"
    code, out = ci(less, "--branch", "y")
    assert code == 1 and said in out
    report("c", None, ["cancel_pickup"])                          # its CI found the names alone
    code, out = ci(less, "--branch", "y")
    assert code == 1 and said in out
    report("c", None, at="2026-12-23T09:45:00Z", document="scout")      # it found the names of another alone, so not that this has none
    code, out = ci(less, "--branch", "y")
    assert code == 1 and said in out
    report("c", {}, at="2026-12-23T10:00:00Z", document="scout")  # it reads another, and nothing of this
    assert ci(less, "--branch", "y")[0] == 0


def test_a_python_reader_checks_an_answer_whole(table, publishes, ci, report, live):     # noqa: F811
    table("desk", LIVE)
    publishes(live)
    report("c", {"Answer": {"read": ["outcome"]}}, ["cancel_pickup"])
    publishes(going := without(live, "Answer", "days", deprecated=True))
    code, out = ci(without(live, "Answer", "days"), "--branch", "x")
    assert code == 1 and "- c refuses an answer without `Answer.days`, by the types it pins" in out
    report("c", {"Answer": {"read": ["outcome"]}}, ["cancel_pickup"], at="2026-12-23T10:00:00Z")      # it pins the newer one
    assert ci(without(live, "Answer", "days"), "--branch", "x")[0] == 0

    assert "days: NotRequired[list[str]]" in python.write(read("desk", going))
    asked = without(live, "CancelPickup", "team_id", deprecated=True)       # which only goes the other way
    assert "team_id: TeamId" in python.write(read("desk", asked))


def test_a_route_and_a_command(table, publishes, ci, report, document):     # noqa: F811
    table("desk", KEPT)
    document["webhooks"]["Pickup/cancel"]["post"]["deprecated"] = document["paths"]["/pickups/{pickup_id}/cancel"]["post"]["deprecated"] = True
    document["components"]["schemas"]["Answer"]["properties"]["due_at"]["deprecated"] = True
    publishes(document)
    # A command's reader is sent what it takes, and answers it
    report("a", {"CancelPickup": {"read": ["add_player_id"]}, "Answer": {"sent": ["due_at"]}}, ["Pickup/cancel"], program="flows")
    report("b", {}, ["TeamId"])
    code, out = ci(without(document, "Answer", "due_at"), "--branch", "x")
    assert code == 1 and "- a's flows sends `Answer.due_at`" in out and "b reads" not in out

    less = copy.deepcopy(document)
    del less["webhooks"]["Pickup/cancel"]
    code, out = ci(less, "--branch", "x")
    assert code == 1 and "- a's flows calls `Pickup/cancel`" in out and "CancelPickup" not in out
    less = copy.deepcopy(document)
    del less["paths"]["/pickups/{pickup_id}/cancel"]
    code, out = ci(less, "--branch", "x")
    assert code == 0 and "`POST /pickups/{pickup_id}/cancel`" in out
    report("b", {}, ["cancel_pickup"], at="2026-12-23T10:00:00Z")
    assert "- b calls `POST /pickups/{pickup_id}/cancel`" in ci(less, "--branch", "x")[1]


def test_a_reader_with_a_file_of_its_own(table, ci, report, live, registry):     # noqa: F811
    table("desk", PAGE)
    assert ci(live)[0] == 0                                    # the service's main puts it on desk/main
    renamed = json.loads(json.dumps(live).replace('"Answer"', '"PickupAnswer"').replace("schemas/Answer", "schemas/PickupAnswer"))
    assert ci(renamed)[0] == 0
    report("b", {"Answer": {"read": ["due_at"]}}, ["POST /pickups/{pickup_id}/cancel"], pinned=None)      # written before that
    code, out = ci(without(renamed, "PickupAnswer", "due_at"), "--branch", "x")
    assert code == 1 and "- b reads `Answer.due_at`" in out
    assert ci(without(renamed, "PickupAnswer", "pickup"), "--branch", "x")[0] == 0


def test_a_message_that_is_only_handed_on(table, publishes, ci, report, live, monkeypatch):     # noqa: F811
    table("desk", LIVE)
    publishes(live)
    report("c", {}, ["cancel_pickup"])
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    code, out = ci(without(live, "Answer", "pickup"), "--branch", "x")
    assert code == 0 and "::warning::c is sent `Answer.pickup` and reads nothing of what that is in." in out


def test_what_went_before_is_not_this_change(table, publishes, ci, report, live):     # noqa: F811
    table("desk", LIVE)
    publishes(live)
    report("c", {"Answer": {"read": ["outcome", "why"]}}, ["cancel_pickup"])
    report("c", {"Answer": {"read": ["outcome", "due_at"]}}, ["cancel_pickup"], at="2026-12-23T10:00:00Z")
    publishes(first := without(live, "Answer", "why"))         # which it had let go of
    report("c", {"Answer": {"read": ["outcome", "why"]}}, ["cancel_pickup"], at="2026-12-23T11:00:00Z", pinned="main~1")
    code, out = ci(without(first, "Answer", "pickup"), "--branch", "x")
    assert code == 0 and "`Answer.pickup`" in out and "why" not in out


def test_a_message_two_calls_have_and_one_split_from(document):
    split = copy.deepcopy(document)
    split["components"]["schemas"]["Slim"] = {"type": "object", "required": ["outcome"], "properties": {"outcome": ref("Outcome")}}
    document["paths"]["/pickups"] = {"get": {"operationId": "pickups", "responses": {"200": body(ref("Answer"))}}}
    split["paths"]["/pickups"] = {"get": {"operationId": "pickups", "responses": {"200": body(ref("Slim"))}}}
    old, new = read("desk", document), read("desk", split)
    assert gone(old, new).fields == {"read": {("Answer", name, "GET /pickups") for name in ("days", "due_at", "pickup", "why")}, "sent": set()}
    assert not gone(old, new, ["POST /pickups/{pickup_id}/cancel"]) and not gone(old, old)


def test_a_field_that_went_from_another_call_before(table, publishes, ci, report, live):     # noqa: F811
    """What the reader pins has it in both. It went from the one a while ago, and goes from the one that is called now."""
    table("desk", LIVE)
    live["paths"]["/pickups"] = {"get": {"operationId": "pickups", "responses": {"200": body(ref("Answer"))}}}
    live["components"]["schemas"]["Slim"] = {"type": "object", "required": ["outcome"], "properties": {"outcome": ref("Outcome")}}
    live["components"]["schemas"]["Answer"]["required"] = ["outcome"]
    publishes(live)
    report("c", {}, [])
    first = copy.deepcopy(live)
    first["paths"]["/pickups"]["get"]["responses"] = {"200": body(ref("Slim"))}
    publishes(first)
    report("c", {"Answer": {"read": ["due_at"]}}, ["cancel_pickup"], at="2026-12-23T11:00:00Z", pinned="main~1")
    code, out = ci(without(first, "Answer", "due_at"), "--branch", "x")
    assert code == 1 and "- c reads `Answer.due_at`" in out


def test_a_body_that_is_gone_whole(table, publishes, ci, report, live):     # noqa: F811
    table("desk", LIVE)
    publishes(live)
    report("c", {"CancelPickup": {"sent": ["team_id"]}}, ["cancel_pickup"])
    del live["paths"]["/pickups/{pickup_id}/cancel"]["post"]["requestBody"]
    code, out = ci(live, "--branch", "x")
    assert code == 1 and "- c sends `CancelPickup.team_id`" in out
