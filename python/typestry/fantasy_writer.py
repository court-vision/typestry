# Generated from schemas/fantasy-writer.json by python -m gen. Do not edit.
"""The contract of the fantasy-writer. Writes a team's lineup moves, adds and drops to ESPN"""

from __future__ import annotations

from typing import Literal, NotRequired, TypedDict

from typestry import Route

type Sport = Literal[
    "nba",
    "nfl",
]

type ErrorCode = Literal[
    "INVALID_MOVES",
    "ESPN_AUTH_REJECTED",
    "ESPN_REJECTED",
    "ESPN_UPSTREAM_ERROR",
    "ESPN_TIMEOUT",
]


class LineupWriteRequest(TypedDict):
    """Slot moves on one day's lineup (one week's in football)."""

    # What the league plays. ESPN numbers each sport's leagues on their own, so league_id means nothing
    # without it. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    season: int
    league_id: int
    espn_team_id: int
    member_id: str
    credentials: EspnCredentials
    scoring_period_id: int
    # Printable ASCII, no whitespace; one key per intended change
    idempotency_key: str
    moves: list[LineupMoveIn]
    # ESPN's current day (week in football), for a lineup of a later one. A scoring_period_id before it is
    # refused; left out, scoring_period_id is today
    current_scoring_period_id: NotRequired[int | None]


class EspnCredentials(TypedDict):
    """The two cookies ESPN needs."""

    espn_s2: str
    swid: str


class LineupMoveIn(TypedDict):
    # ESPN player ID (not an NBA ID). A football defense's is below zero
    player_id: int
    # ESPN's number for a lineup slot, in the league's sport
    from_slot_id: int
    # ESPN's number for a lineup slot, in the league's sport
    to_slot_id: int


class WriteResponse(TypedDict):
    """What came of a write. An error's body is this too, whatever its status."""

    ok: bool
    error_code: NotRequired[ErrorCode | None]
    # Why the request itself was refused (422)
    detail: NotRequired[str | None]
    # ESPN's HTTP status, when ESPN answered
    http_status: NotRequired[int | None]
    # First 1000 chars of ESPN's response body
    espn_body_excerpt: NotRequired[str | None]
    # ESPN's own sentence for a refused transaction
    espn_message: NotRequired[str | None]
    # ESPN's error type for a refused transaction
    espn_error_code: NotRequired[str | None]
    idempotent_replay: NotRequired[bool]


class TransactionWriteRequest(TypedDict):
    """An add, a drop, or both at once."""

    # What the league plays. ESPN numbers each sport's leagues on their own, so league_id means nothing
    # without it. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    season: int
    league_id: int
    espn_team_id: int
    member_id: str
    credentials: EspnCredentials
    scoring_period_id: int
    # Printable ASCII, no whitespace; one key per intended change
    idempotency_key: str
    # ESPN player ID to add (not an NBA ID)
    add_player_id: NotRequired[int | None]
    # ESPN player ID to drop (not an NBA ID)
    drop_player_id: NotRequired[int | None]


# One day's slot moves (one week's in football), sent to ESPN once. Never retried; a 504 means the outcome is
# unknown.
ESPN_LINEUP: Route[LineupWriteRequest, WriteResponse] = Route(
    "espn_lineup", "POST", "/v1/espn/lineup", LineupWriteRequest, WriteResponse)

# Sent to ESPN once. The idempotency cache is shared with the lineup route. Never retried; a 504 means the
# outcome is unknown.
ESPN_TRANSACTION: Route[TransactionWriteRequest, WriteResponse] = Route(
    "espn_transaction", "POST", "/v1/espn/transaction", TransactionWriteRequest, WriteResponse)
