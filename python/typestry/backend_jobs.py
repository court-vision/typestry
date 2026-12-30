# Generated from schemas/backend-jobs.json by python -m gen. Do not edit.
"""The contract of the Court Vision backend's jobs. What the data platform asks the backend: a team's
lineup and daily actions, an analyst's read, and what AI has spent and may.
"""

from __future__ import annotations

from typing import Any, Literal, NotRequired, TypedDict

from typestry import Route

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

# How a look at one team's lineup went
type EvaluationOutcome = Literal[
    # there are moves, and none was made: that wasn't asked for, or writes are switched off
    "planned",
    # the moves were made
    "applied",
    # there is no move to make
    "noop",
    # ESPN refused the moves, or the user's sign-in to it
    "rejected",
    # ESPN or the writer couldn't be reached
    "failed",
    # the team can't be looked at, or its moves can't be made (why in `reason`)
    "skipped",
]

# What a lineup move does
type MoveRole = Literal[
    # a bench player enters an active slot
    "start",
    # an active player leaves for the bench
    "bench",
    # an active player moves between active slots to make a chain work
    "shift",
]

# How one team's pass went
type DailyActionsOutcome = Literal[
    # at least one write went
    "applied",
    # the list had no IR move or open-spot pickup
    "noop",
    # the pass can't run on this team today (why in `reason`)
    "skipped",
    # ESPN refused the first write, so nothing went
    "rejected",
    # the first write couldn't reach the writer, so nothing went
    "failed",
]

# How one read went
type AnalystOutcome = Literal[
    # a proposal came back
    "read",
    # the model declined the request
    "declined",
    # the answer could not be read as a proposal
    "malformed",
    # this month's budget for reads is used up: nothing was asked
    "budget",
    # the analyst is switched off: nothing was asked
    "off",
]

# What a read says to do with the player's note
type AnalystDecision = Literal[
    # a note should stand from today, given whole: it replaces the analyst's own
    "write",
    # the analyst's own note still says it: only its review date and what it cites are new
    "keep",
    # the analyst's own note no longer holds, and nothing replaces it
    "retire",
    # no note is warranted, and there is none to retire
    "none",
]

# What a note is about
type AnalystNoteKind = Literal[
    # a player who is out
    "injury_current",
    # limits on his way back
    "injury_return",
    # a change in his minutes or his share of the offense
    "role",
    # a trade
    "trade",
    # none of these
    "other",
]

# How sure the news is
type AnalystConfidence = Literal[
    # the team or the league has said it
    "confirmed",
    # a credible report has, and nothing contradicts it
    "likely",
    # anything less
    "possible",
]

# A line of AI spend, each with a monthly cap
type AiLine = Literal[
    # Dime's chat, its draft room and the user's replies in a check-in
    "desk",
    # the check-ins Dime starts itself
    "autopilot",
    # the live rankings' morning reads
    "analyst",
]

# What spent a row of the ledger
type AiFeature = Literal[
    # a message to Dime on the AI desk
    "chat",
    # a note in Dime's draft room (the desk's budget)
    "draft",
    # the user's reply inside a check-in's conversation (the desk's budget)
    "checkin_reply",
    # a check-in Dime started itself (the autopilot budget); `detail` is its kind
    "checkin",
    # one of the live rankings' analyst reads
    "analyst",
    # desk spend whose turn is gone (a deleted chat) or was never written
    "unlinked",
]

# Whether Anthropic's bill could be read
type AiBillState = Literal[
    # Anthropic answered
    "ok",
    # ANTHROPIC_ADMIN_KEY isn't set on the backend
    "no_key",
    # Anthropic refused the key (401 or 403): not an Admin key, or revoked
    "refused",
    # the organization has no Usage and Cost Analytics API (404)
    "unavailable",
    # Anthropic didn't answer, or answered with an error of its own
    "unreachable",
]

# What a cap can be set on
type AiCapLine = Literal[
    # Dime's chat, its draft room and the user's replies in a check-in
    "desk",
    # the check-ins Dime starts itself
    "autopilot",
    # the live rankings' morning reads
    "analyst",
    # the whole app's spend, on every line together (migration 0056): a cap only, no ledger row is on it
    "app",
]


class LineupEvaluateReq(TypedDict):
    team_id: int
    user_id: int
    # (YYYY-MM-DD)
    nba_date: str
    apply: NotRequired[bool]


class LineupEvaluationResp(TypedDict):
    status: ApiStatus
    message: str
    data: LineupEvaluationData | None
    error_code: str | None
    timestamp: str | None


class LineupEvaluationData(TypedDict):
    outcome: EvaluationOutcome
    reason: str | None
    moves: list[LineupMoveResult]
    unfilled: list[LineupUnfilled]
    verified: bool | None
    scoring_period_id: int | None
    nba_date: str | None
    first_game_time_et: str | None
    first_game_date: str | None
    team_name: str
    audit_id: int | None


class LineupMoveResult(TypedDict):
    player_id: int
    name: str
    from_slot_id: int
    from_slot: str
    to_slot_id: int
    to_slot: str
    role: MoveRole
    note: str | None


class LineupUnfilled(TypedDict):
    """A bench player with a game today the planner could not start."""

    player_id: int
    name: str
    slot: str
    reason: str


class DailyActionsRunReq(TypedDict):
    """One team's pass, once a day before the first tip (services/pre_game.py)."""

    team_id: int
    user_id: int
    # (YYYY-MM-DD)
    nba_date: str


class DailyActionsRunResp(TypedDict):
    status: ApiStatus
    message: str
    data: DailyActionsRunData | None
    error_code: str | None
    timestamp: str | None


class DailyActionsRunData(TypedDict):
    outcome: DailyActionsOutcome
    reason: str | None
    ir_moves: list[LineupMoveResult]
    adds: list[DailyActionsAdd]
    held: str | None
    open_spots: int
    nba_date: str | None
    first_game_time_et: str | None
    team_name: str


class DailyActionsAdd(TypedDict):
    """A free agent the pass picked up for an open roster spot."""

    player: DailyActionPlayer
    detail: str | None
    verified: bool
    audit_id: int | None


class DailyActionPlayer(TypedDict):
    player_id: int
    nba_player_id: int | None
    name: str
    team: str
    injury_status: str | None
    lineup_slot_id: int | None
    lineup_slot: str | None
    avg_points: float | None


class AnalystReadReq(TypedDict):
    season: str
    # The morning the read is for (YYYY-MM-DD)
    as_of: str
    player_id: int
    name: str
    team: NotRequired[str | None]
    # Why the screen picked him, in words
    reasons: NotRequired[list[str]]
    # What the live projection assumes about him this morning (see the prompt)
    projection: NotRequired[dict[str, Any]]
    recent_games: NotRequired[list[dict[str, Any]]]
    # The availability feed's latest verdict
    availability: NotRequired[dict[str, Any] | None]
    teammates: NotRequired[list[AnalystTeammate]]
    items: NotRequired[list[AnalystItem]]
    # The analyst's own live note, if it has one
    own_note: NotRequired[dict[str, Any] | None]
    # The note written by hand, if there is one
    owner_note: NotRequired[dict[str, Any] | None]
    # The limits a note is held to
    bounds: NotRequired[dict[str, Any]]


class AnalystTeammate(TypedDict):
    """A rotation teammate: who the player's role may depend on."""

    player_id: int
    name: str
    # His usual minutes a game
    minutes: NotRequired[float | None]
    # Whether the projection has him out now
    out: NotRequired[bool]
    status: NotRequired[str | None]
    # (YYYY-MM-DD)
    expected_return: NotRequired[str | None]


class AnalystItem(TypedDict):
    """A stored item about the player: a news item or an availability report."""

    # news:<id> or report:<id>: what a note cites
    ref: str
    # injury, availability, lineup, transaction, performance, rumor, other
    kind: str
    # Whether a note may rest on it: never a rumor or a performance item
    citable: bool
    source: str
    # When the source published it, Eastern
    at: NotRequired[str | None]
    # The headline and the blurb
    text: str


class AnalystReadResp(TypedDict):
    status: ApiStatus
    message: str
    data: AnalystReadData | None
    error_code: str | None
    timestamp: str | None


class AnalystReadData(TypedDict):
    """How one read went, with the proposal when one came back."""

    outcome: AnalystOutcome
    proposal: AnalystProposal | None
    detail: str | None
    usage: AnalystUsage | None
    prompt_version: str
    month_spent_micros: int
    month_cap_micros: int


class AnalystProposal(TypedDict):
    """What the analyst answered. Inputs only: a date, minutes, a share of the offense."""

    decision: AnalystDecision
    # One or two plain sentences: what the items say and what follows
    reason: str
    kind: AnalystNoteKind
    # (YYYY-MM-DD)
    return_date: str | None
    # (YYYY-MM-DD)
    return_earliest: str | None
    # (YYYY-MM-DD)
    return_latest: str | None
    out_for_season: bool
    minutes: float | None
    usage: float | None
    # (YYYY-MM-DD)
    until_date: str | None
    until_player_id: int | None
    confidence: AnalystConfidence
    # (YYYY-MM-DD)
    review_date: str | None
    cites: list[str]
    against_owner_note: str | None


class AnalystUsage(TypedDict):
    model: str
    input_tokens: int
    output_tokens: int
    cache_read_input_tokens: int
    cache_creation_input_tokens: int
    cost_micros: int
    fallback: bool


class AnalystSpendResp(TypedDict):
    status: ApiStatus
    message: str
    data: AnalystSpendData | None
    error_code: str | None
    timestamp: str | None


class AnalystSpendData(TypedDict):
    """This month's spend on reads and the line's cap, in millionths of a dollar."""

    enabled: bool
    month_spent_micros: int
    month_cap_micros: int
    read_max_micros: int
    model: str
    prompt_version: str


class AiSpendResp(TypedDict):
    status: ApiStatus
    message: str
    data: AiSpendReport | None
    error_code: str | None
    timestamp: str | None


class AiSpendReport(TypedDict):
    # (RFC 3339)
    as_of: str
    # (YYYY-MM-DD)
    month_start: str
    # First UTC day of the window (YYYY-MM-DD)
    since: str
    days: int
    # What one desk turn or check-in reserves before it starts
    turn_max_micros: int
    # What one analyst read reserves before it starts
    read_max_micros: int
    lines: list[AiSpendLine]
    # The cap on the whole app, over every line
    app: AiSpendApp
    rows: list[AiSpendRow]
    usage: list[AiUsageRow]
    users: list[AiSpendUser]
    teams: list[AiSpendTeam]


class AiSpendLine(TypedDict):
    """One line's month so far."""

    # In force; null: no cap of the user's own on this line
    cap_micros: int | None
    # What applies with no row; null: none
    default_cap_micros: int | None
    # A row from the dashboard sets it
    cap_set: bool
    # (RFC 3339)
    updated_at: str | None
    updated_by: str | None
    line: AiLine
    # This month, settled turns and reads
    spent_micros: int
    # This month, reservations not settled: running now, or died mid-call (counted at their ceiling)
    open_micros: int


class AiSpendApp(TypedDict):
    """The whole app's month so far against its cap: every line together."""

    # In force; null: no cap of the user's own on this line
    cap_micros: int | None
    # What applies with no row; null: none
    default_cap_micros: int | None
    # A row from the dashboard sets it
    cap_set: bool
    # (RFC 3339)
    updated_at: str | None
    updated_by: str | None
    # This month on every line, settled
    spent_micros: int
    # This month on every line, reservations not settled
    open_micros: int


class AiSpendRow(TypedDict):
    """The ledger over the window, summed per UTC day, line, feature, user and team."""

    # (YYYY-MM-DD)
    day: str
    line: AiLine
    feature: AiFeature
    # A check-in's kind: morning, weekly, pre_lock, night, event
    detail: str | None
    user_id: int | None
    team_id: int | None
    # Settled and open together, as the caps count it
    cost_micros: int
    open_micros: int
    entries: int


class AiUsageRow(TypedDict):
    """What each call's own record says it used, per UTC day, feature and model: the AI desk's turns and
    the analyst's reads. Spend whose record is gone (a deleted chat) or never written (an open
    reservation) is in the ledger only.
    """

    # (YYYY-MM-DD)
    day: str
    feature: AiFeature
    model: str
    # Turns, or analyst reads
    records: int
    model_calls: int
    input_tokens: int
    output_tokens: int
    cache_read_input_tokens: int
    cache_creation_input_tokens: int
    cost_micros: int


class AiSpendUser(TypedDict):
    """A user on the AI desk's allowlist, or with spend or a cap: their month on each line."""

    user_id: int
    email: str
    # On AI_AGENT_USER_IDS
    allowed: bool
    desk: AiUserLine
    autopilot: AiUserLine


class AiUserLine(TypedDict):
    # In force; null: no cap of the user's own on this line
    cap_micros: int | None
    # What applies with no row; null: none
    default_cap_micros: int | None
    # A row from the dashboard sets it
    cap_set: bool
    # (RFC 3339)
    updated_at: str | None
    updated_by: str | None
    # This month, settled and open
    spent_micros: int


class AiSpendTeam(TypedDict):
    team_id: int
    user_id: int
    name: str


class AiBillResp(TypedDict):
    status: ApiStatus
    message: str
    data: AiBill | None
    error_code: str | None
    timestamp: str | None


class AiBill(TypedDict):
    state: AiBillState
    # Why the check couldn't run, in Anthropic's words when it said
    message: str | None
    # When Anthropic was read (answers are kept a few minutes) (RFC 3339)
    read_at: str
    # Anthropic's data_refreshed_at: its numbers are complete up to here, short after it (RFC 3339)
    refreshed_at: str | None
    # Last month, then this month
    months: list[AiBillMonth]
    # Every UTC day of both months to today
    days: list[AiBillDay]
    # This month, largest first
    keys: list[AiBillKey]


class AiBillMonth(TypedDict):
    """One calendar month (UTC): what Anthropic bills against what the ledger priced."""

    # Its first day (YYYY-MM-DD)
    month: str
    # Anthropic's cost for the whole organization, before credits
    billed_micros: int
    # Of it, on this app's API key; null: the key wasn't found
    ours_micros: int | None
    # The ledger's settled spend
    ledger_micros: int
    # The ledger's reservations still open (turns running)
    open_micros: int


class AiBillDay(TypedDict):
    # (YYYY-MM-DD)
    day: str
    billed_micros: int
    ours_micros: int | None
    ledger_micros: int
    open_micros: int


class AiBillKey(TypedDict):
    """An API key Anthropic billed this month, as its key list names it."""

    # Null: usage made without a key (the Console)
    api_key_id: str | None
    name: str | None
    # Anthropic's partial hint, like sk-ant-api03-R2D...igAA
    hint: str | None
    # The key this app sends its model calls with
    ours: bool
    billed_micros: int


class AiCapReq(TypedDict):
    """Set a line's monthly cap (no `user_id`), the whole app's (`line` app), or one user's on a line;
    `monthly_usd` null deletes the row, so the environment's number applies again.
    """

    line: AiCapLine
    user_id: NotRequired[int | None]
    monthly_usd: NotRequired[float | str | None]
    author: NotRequired[str | None]


class AiCapResp(TypedDict):
    status: ApiStatus
    message: str
    data: AiCapData | None
    error_code: str | None
    timestamp: str | None


class AiCapData(TypedDict):
    # In force; null: no cap of the user's own on this line
    cap_micros: int | None
    # What applies with no row; null: none
    default_cap_micros: int | None
    # A row from the dashboard sets it
    cap_set: bool
    # (RFC 3339)
    updated_at: str | None
    updated_by: str | None
    line: AiCapLine
    user_id: int | None


class AiSpendQuery(TypedDict):
    """What may follow the ? of GET /v1/internal/jobs/ai/spend"""

    # How many UTC days back, today included. Left out, it reads as 30.
    days: NotRequired[int]


# Plan today's fill-only moves for one team; apply them when `apply` is set. Called by data-platform's
# lineup-alerts pipeline until its look before the first tip is gone: a team's own look here does the same
# (services/pre_game.py), and only one of the two has the team at a time. Business outcomes are reported in
# `data.outcome`, never raised. Deprecated: it is going away.
EVALUATE_LINEUP: Route[LineupEvaluateReq, LineupEvaluationResp] = Route(
    "evaluate_lineup", "POST", "/v1/internal/jobs/lineup/evaluate", LineupEvaluateReq, LineupEvaluationResp)

# Make one team's daily actions at Act: the Week desk's IR moves and a free agent for each open roster spot,
# never a drop. Called by data-platform's daily_actions pipeline until its look before the first tip is gone,
# as `evaluate_lineup` is. The outcome is reported in `data.outcome`, never raised: applied (with the IR moves
# and pickups made, and `held` when something was left), noop, skipped (why), rejected or failed (nothing
# went). Deprecated: it is going away.
RUN_DAILY_ACTIONS: Route[DailyActionsRunReq, DailyActionsRunResp] = Route(
    "run_daily_actions", "POST", "/v1/internal/jobs/daily-actions/run", DailyActionsRunReq, DailyActionsRunResp)

# One read of one player by the live rankings' analyst (the Live rankings plan, step 4). Called by
# data-platform's analyst pipeline for each player its morning screen picks, with what the live projection
# assumes about him and the stored items about him. The answer is a proposal in the projection's own inputs (a
# return date, minutes, a share of the offense, an end, the items it rests on), or that nothing should be
# written. Nothing is written here: the data platform checks the proposal against its stored items and bounds
# and owns the tables. `data.outcome` carries every business result (`read`, `declined`, `malformed`,
# `budget`, `off`); only a provider failure is an error, and the pipeline reads the player again on its next
# run.
ANALYST_READ: Route[AnalystReadReq, AnalystReadResp] = Route(
    "analyst_read", "POST", "/v1/internal/jobs/analyst/read", AnalystReadReq, AnalystReadResp)

# What the analyst's reads have spent this month and what they may, for the data platform's morning digest.
ANALYST_SPEND: Route[None, AnalystSpendResp] = Route(
    "analyst_spend", "GET", "/v1/internal/jobs/analyst/spend", None, AnalystSpendResp)

# What AI has spent, for the data platform's AI spend page: this month against each line's cap (the desk,
# Dime's check-ins, the analyst) and against the whole app's, the ledger over the window split by day,
# feature, user and team, what each call's record says it used (model and tokens), and every user with spend
# or a cap, with their caps.
AI_SPEND: Route[None, AiSpendResp, AiSpendQuery] = Route(
    "ai_spend", "GET", "/v1/internal/jobs/ai/spend", None, AiSpendResp, AiSpendQuery)

# The bill check, for the data platform's AI spend page: what Anthropic bills the organization, last month and
# this one by UTC day and by API key, beside the ledger. Read with ANTHROPIC_ADMIN_KEY and kept 5 minutes;
# `state` says why when it couldn't be read (no key, a refused key). No model call: it spends nothing.
AI_BILL: Route[None, AiBillResp] = Route(
    "ai_bill", "GET", "/v1/internal/jobs/ai/bill", None, AiBillResp)

# Set a line's monthly cap, the whole app's (`line` app), or one user's cap on the desk or autopilot line,
# from the next reservation on. `monthly_usd` null clears it: the environment's number applies again (and a
# user's desk cap is an equal part of the desk's).
AI_CAP: Route[AiCapReq, AiCapResp] = Route(
    "ai_cap", "PUT", "/v1/internal/jobs/ai/caps", AiCapReq, AiCapResp)
