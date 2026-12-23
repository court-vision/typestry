"""
What a Python type checker makes of the generated types, imported as a reader does, from the installed package:
`pyright`, which fails on a mistake here, and on a line marked as one that isn't. Never run; what the types do
at run time is in test_shapes.py. (types.py is a name Python has taken.)
"""

from typing import assert_type

from typestry import Route, backend, data_platform
from typestry.data_platform import LiveSheet, LiveSheetLine


def call[Takes, Answers](route: Route[Takes, Answers], body: Takes) -> Answers:
    """What a service writes once around its own http client."""
    print(route.method, route.path, body)
    return route.read(b"")


def lines(sheet: LiveSheet) -> list[LiveSheetLine]:
    return sheet["lines"]


wemby: backend.SchedulePickup = {
    "user_id": 1, "team_id": 24, "add_player_id": 5104157, "add_name": "Victor Wembanyama",
    "scoring_period_id": 64, "nba_date": "2026-12-23", "not_before_at": "2026-12-23T17:00:00Z",
}

# A route takes its own message and gives its own answer.
answer = call(backend.WRITE_PICKUP, wemby)
assert_type(answer, backend.PickupStepResp)
live = call(data_platform.TRIGGER_LIVE_STATS, None)
assert_type(live, data_platform.LiveStatsResponse)

call(backend.WRITE_PICKUP, None)  # pyright: ignore[reportArgumentType]  # no message
call(backend.WRITE_PICKUP, {"team_id": 24})  # pyright: ignore[reportArgumentType]  # most of it is missing
call(backend.WRITE_PICKUP, {**wemby, "team_id": "24"})  # pyright: ignore[reportArgumentType]  # text for a number
call(data_platform.TRIGGER_LIVE_STATS, wemby)  # pyright: ignore[reportArgumentType]  # it takes none

# A field that isn't there, a word that isn't one, and what may be null and wasn't looked at.
live["dta"]  # pyright: ignore[reportGeneralTypeIssues]
stored: backend.PickupOutcome = "stored"
lost: backend.PickupOutcome = "lost"  # pyright: ignore[reportAssignmentType]


def written(sheet: LiveSheet) -> int:
    return len(sheet["written_at"])  # pyright: ignore[reportArgumentType]
