# Generated from schemas/data-platform.json by python -m gen. Do not edit.
"""The contract of the Court Vision data platform. What the data platform answers the services that call
it, and the live sheet the browser gets.
"""

from __future__ import annotations

from typing import Literal, NotRequired, TypedDict

from typestry import Route

# a game in the NBA's numbering (nba.games.game_id)
type NbaGameId = str

# a player in the NBA's numbering (nba.players.id)
type NbaPlayerId = int

# a player in ESPN's numbering, not the NBA's
type EspnPlayerId = int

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


class LiveStatsResponse(TypedDict):
    """The answer of a live-stats call."""

    status: ApiStatus
    message: str
    data: LiveStatsData


class LiveStatsData(TypedDict):
    """What one call for the live stats did."""

    pipeline_name: str
    # how the run went, or "skipped" when the route answered without one
    status: str
    records_processed: NotRequired[int]
    games_total: NotRequired[int]
    # every game of the night is final
    all_games_complete: NotRequired[bool]
    duration_seconds: NotRequired[float | None]
    # No game is on: no games today, more than 15 minutes before the first tip, or every game final and
    # stored. Nothing was read, and gofer asks every 15 s instead of every 5 until an answer isn't quiet. A
    # run that read box scores, or lost the run lock to one that is reading them, is not quiet.
    quiet: NotRequired[bool]
    # the night as this run left it; null when nothing ran, or when it could not be read back
    sheet: NotRequired[LiveSheet | None]


class LiveSheet(TypedDict):
    """The night as a live run left it, or the part of it that changed."""

    # the night, an Eastern date (YYYY-MM-DD)
    game_date: str
    # the newest stamp on the sheet: UTC, written without an offset
    written_at: str | None
    games: list[LiveSheetGame]
    lines: list[LiveSheetLine]


class LiveSheetGame(TypedDict):
    """A game's newest score snapshot (nba.live_game_score_snapshots)."""

    game_id: NbaGameId
    home_team: str
    away_team: str
    home_score: int
    away_score: int
    period: int | None
    # time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S)
    game_clock: str | None
    # 1 scheduled, 2 in play, 3 final
    game_status: int
    # when the snapshot was taken: UTC, written without an offset
    captured_at: str | None


class LiveSheetLine(TypedDict):
    """One player's line in one game as the run left it: the fields of the backend's GET
    /v1/live/players/today (LivePlayerItem), so a screen can lay it over the answer it holds.
    """

    player_id: NbaPlayerId
    espn_id: EspnPlayerId | None
    player_name: str
    game_id: NbaGameId
    # the night, an Eastern date (YYYY-MM-DD)
    game_date: str
    # 1 scheduled, 2 in play, 3 final
    game_status: int
    period: int | None
    # time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S)
    game_clock: str | None
    fpts: int
    pts: int
    reb: int
    ast: int
    stl: int
    blk: int
    tov: int
    min: int
    fgm: int
    fga: int
    fg3m: int
    fg3a: int
    ftm: int
    fta: int
    # when the line was written, which every run does: UTC, written without an offset
    last_updated: str | None


# Read the live box scores into nba.live_player_stats, and answer with the night as the run left it. Called
# every 5 seconds by gofer's live-stats job while a game is on. Self-gates against the game schedule: returns
# at once, without a run, if no games are scheduled today, if it is more than 15 minutes before tip-off, or
# once every game is final and stored. Those answers say `quiet`, and gofer then asks every 15 seconds until
# one isn't. After a run the answer carries the night's `sheet` (services/live_sheet.py), which gofer hands to
# the live wire for the open screens. The answer is part of this service's contract (schemas/live_stats.py).
TRIGGER_LIVE_STATS: Route[None, LiveStatsResponse] = Route(
    "trigger_live_stats", "POST", "/v1/internal/pipelines/live-stats", None, LiveStatsResponse)
