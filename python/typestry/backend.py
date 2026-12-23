# Generated from schemas/backend.json by python -m gen. Do not edit.
"""The contract of the Court Vision backend. What the backend serves other services, and the commands it
sends the durable flows.
"""

from __future__ import annotations

from typing import Any, Literal, NotRequired, TypedDict

from typestry import Route

# a Court Vision user (usr.users.id)
type UserId = int

# a team someone saved in Court Vision (usr.teams.team_id), not an NBA team
type TeamId = int

# a player in ESPN's numbering, not the NBA's (nba.players.id)
type EspnPlayerId = int

# a day of the season in ESPN's count (its scoringPeriodId)
type EspnDayId = int

# What a step did about a pickup. An answer, never an error, so nothing retries a step that gave one.
type PickupOutcome = Literal[
    # write: the row is in (this call's, or an earlier run of it)
    "stored",
    # write: that player already has a pending pickup on the team
    "duplicate",
    # write: the player to drop holds an active stream lane
    "refused",
    # write: the id is another pickup's, or one the table's sequence never handed out
    "conflict",
    # cancel: it was pending, and now it is off
    "cancelled",
    # cancel: it had already ended
    "not_pending",
    # cancel: an attempt has its move out with no answer yet, so it can't be called back
    "in_progress",
    # cancel, attempt: no such pickup of this team's that the flow times
    "not_found",
    # attempt: this call ran the attempt (the row says how it went)
    "attempted",
    # attempt: not due yet, or another attempt holds it
    "waiting",
    # attempt: it had already ended
    "settled",
]

# Standard API response statuses
type ApiStatus = Literal[
    "success",
    "error",
    "skipped",
    "bad_request",
    "validation_error",
    "authentication_error",
    "authorization_error",
    "not_found",
    "conflict",
    "rate_limited",
    "server_error",
]


class SchedulePickup(TypedDict):
    """A pickup the backend has checked against the board and the pool, to store and to make at its time."""

    # whose pickup it is
    user_id: UserId
    # the team it is for
    team_id: TeamId
    # the free agent to add
    add_player_id: EspnPlayerId
    # the player to release; none when a seat is open
    drop_player_id: NotRequired[EspnPlayerId | None]
    # the add's name, for the emails and the desk
    add_name: str
    # the add's NBA team, abbreviated
    add_team: NotRequired[str | None]
    # the drop's name
    drop_name: NotRequired[str | None]
    # the drop's NBA team, abbreviated
    drop_team: NotRequired[str | None]
    # the day the pickup is for
    scoring_period_id: EspnDayId
    # that day on the calendar (YYYY-MM-DD)
    nba_date: str
    # when the first attempt is made (RFC 3339)
    not_before_at: str
    # the day's first tip, after which it has expired; none: until the day passes (RFC 3339)
    deadline_at: NotRequired[str | None]
    # whether Dime scheduled it
    made_by_autopilot: NotRequired[bool]


class PickupAnswer(TypedDict):
    """What a step or a command answers about one pickup."""

    # what happened
    outcome: PickupOutcome
    # the pickup as the desk shows it (a ScheduledPickup), passed on unread
    pickup: NotRequired[dict[str, Any] | None]
    # when the next attempt is due, while it is pending: the flow's timer (RFC 3339)
    due_at: NotRequired[str | None]
    # duplicate, refused, conflict: why
    error: NotRequired[PickupRefusal | None]


class PickupRefusal(TypedDict):
    """Why a pickup wasn't stored, for the desk to show."""

    # the API's code for it
    error_code: str
    # the sentence the desk shows
    message: str
    # what the desk needs to explain it
    data: NotRequired[dict[str, Any] | None]


class CancelPickup(TypedDict):
    """Call a pickup off, if it is this team's and nothing is making it right now."""

    # the team the caller owns
    team_id: TeamId


class PickupStepResp(TypedDict):
    """The envelope around a pickup step's answer."""

    status: ApiStatus
    message: str
    data: NotRequired[PickupAnswer | None]
    error_code: NotRequired[str | None]
    timestamp: NotRequired[str | None]


# Store the checked row under its id. Run again, it answers the row it stored.
WRITE_PICKUP: Route[SchedulePickup, PickupStepResp] = Route(
    "write_pickup", "POST", "/v1/internal/flows/pickups/{pickup_id}/write", SchedulePickup, PickupStepResp)

# Cancel the row, if it is the team's and pending.
CANCEL_PICKUP: Route[CancelPickup, PickupStepResp] = Route(
    "cancel_pickup", "POST", "/v1/internal/flows/pickups/{pickup_id}/cancel", CancelPickup, PickupStepResp)

# Make one attempt, as the executor makes one, and email the owner once it settles.
ATTEMPT_PICKUP: Route[None, PickupStepResp] = Route(
    "attempt_pickup", "POST", "/v1/internal/flows/pickups/{pickup_id}/attempt", None, PickupStepResp)
