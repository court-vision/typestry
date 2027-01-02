# Generated from schemas/fantasy-writer.json by python -m gen. Do not edit.
"""The contract of the fantasy-writer. Writes a team's lineup moves, adds, drops and waiver claims to ESPN"""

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
    # A claim's id, for taking it back and for finding how it ended. Only a claim's answer has one
    claim_id: NotRequired[str | None]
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


class ClaimWriteRequest(TypedDict):
    """A waiver claim: a player on waivers, and who is dropped for him if the claim is won. ESPN settles
    claims early in the morning. Until then the roster is as it was, and the claim can be taken back. A
    league that bids for its players isn't covered: a claim there needs an amount.
    """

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
    # ESPN player ID (not an NBA ID). A football defense's is below zero
    add_player_id: int
    drop_player_id: NotRequired[int | None]


class ClaimCancelRequest(TypedDict):
    """Take a pending waiver claim back."""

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
    # The claim's id, as the claim's own answer gave it
    claim_id: str


# One day's slot moves (one week's in football), sent to ESPN once. Never retried; a 504 means the outcome is
# unknown.
ESPN_LINEUP: Route[LineupWriteRequest, WriteResponse] = Route(
    "espn_lineup", "POST", "/v1/espn/lineup", LineupWriteRequest, WriteResponse)

# Sent to ESPN once. The idempotency cache is shared with the lineup route. Never retried; a 504 means the
# outcome is unknown.
ESPN_TRANSACTION: Route[TransactionWriteRequest, WriteResponse] = Route(
    "espn_transaction", "POST", "/v1/espn/transaction", TransactionWriteRequest, WriteResponse)

# A 200 means that the claim is in, not that it is won. Sent to ESPN once. Never retried; a 504 means the
# outcome is unknown, and the team's pending claims say it.
ESPN_CLAIM: Route[ClaimWriteRequest, WriteResponse] = Route(
    "espn_claim", "POST", "/v1/espn/claim", ClaimWriteRequest, WriteResponse)

# A claim that isn't pending any more, settled or taken back before, is a 409. Sent to ESPN once. Never
# retried; a 504 means the outcome is unknown.
ESPN_CLAIM_CANCEL: Route[ClaimCancelRequest, WriteResponse] = Route(
    "espn_claim_cancel", "POST", "/v1/espn/claim/cancel", ClaimCancelRequest, WriteResponse)
