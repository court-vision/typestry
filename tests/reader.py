"""
What a Python type checker makes of the generated types, written as a reader would: `pyright`, which fails on a
mistake here, and on a line marked as one that isn't. test_shapes.py puts the shapes' module beside it and runs
the checker; this is never run. (types.py is a name Python has taken.)
"""

from typing import assert_type

import shapes

from contracts import Route


def call[Takes, Answers](route: Route[Takes, Answers], body: Takes) -> Answers:
    """What a service writes once around its own http client."""
    print(route.method, route.path, body)
    return route.read(b"")


def players(board: shapes.BoardAnswer) -> list[shapes.Player]:
    return board["players"]


ask: shapes.Ask = {
    "named": [("Victor Wembanyama", 1641705)], "presses": [{"do": "place", "player_id": 5104157, "slot": 11}],
    "slot_counts": [(11, 1)], "teams": ["SAS"], "timeline": None, "today": "2026-12-23", "weights": {"pts": 1},
}

# A route takes its own message and gives its own answer.
answer = call(shapes.BOARD, ask)
assert_type(answer, shapes.BoardAnswer)
assert_type(call(shapes.LAST, None), shapes.BoardAnswer)

call(shapes.BOARD, None)  # pyright: ignore[reportArgumentType]  # no message
call(shapes.BOARD, {"today": "2026-12-23"})  # pyright: ignore[reportArgumentType]  # most of it is missing
call(shapes.BOARD, {**ask, "teams": "SAS"})  # pyright: ignore[reportArgumentType]  # text for a list
call(shapes.LAST, ask)  # pyright: ignore[reportArgumentType]  # it takes none

# A field that isn't there, a word that isn't one, and what may be null and wasn't looked at.
answer["plyers"]  # pyright: ignore[reportGeneralTypeIssues]
final: shapes.Status = "final"
over: shapes.Status = "over"  # pyright: ignore[reportAssignmentType]


def ahead(board: shapes.BoardAnswer) -> bool:
    return board["rank"] < 3  # pyright: ignore[reportOptionalOperand]


def slot(press: shapes.Press) -> int | None:
    """The word in the field they all have says which message it is."""
    if press["do"] == "place":
        return press.get("slot")
    return press["slot"]  # pyright: ignore[reportGeneralTypeIssues]
