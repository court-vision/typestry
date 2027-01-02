# Generated from schemas/features.json by python -m gen. Do not edit.
"""The contract of the features service. The league math, the optimizers and the pricing engine."""

from __future__ import annotations

from typing import Any, Literal, NotRequired, TypedDict

from typestry import Route

# The sports a league can play. A request that names none is basketball's, as every request was before there
# was a second one.
type Sport = Literal[
    "nba",
    "nfl",
    # An answer names it only to a caller that asked about baseball, so nobody meets the word first.
    "mlb",
]

# Where a matchup stands.
type MatchupStatus = Literal[
    "final",
    "current",
    "upcoming",
]

# How a finished matchup went for your team.
type MatchupResult = Literal[
    "W",
    "L",
    "T",
]

# How a league scores.
type ScoringFormat = Literal[
    "points",
    "categories",
]

# Which status a board reads: ESPN's alone, or our verdicts where we have one.
type Statuses = Literal[
    "espn",
    "verdicts",
]

# What a streamer list is for: the rest of the week, or one day.
type StreamMode = Literal[
    "week",
    "daily",
]

# What the dropped player was valued by.
type SwapBasis = Literal[
    # His rest-of-season price per game.
    "season",
    # The season projection, not the board's average.
    "projection",
    # The board's average.
    "average",
]

# Which estimate a `lines` call reads.
type LinesView = Literal[
    # The model: skill, role and games.
    "projection",
    # Recent form alone, as the stored averages have it. Refused until it is built.
    "recent_form",
]

# How a state came to be.
type StateBasis = Literal[
    # Built as the data platform's stored morning came in, beside it and compared with it.
    "morning",
    # Rebuilt from what the tables hold then: a verdict, a note, the schedule, a player's team, a game's box
    # score at its final, or the day turning.
    "rerun",
]

# Whose notes a build reads.
type NotesRead = Literal[
    # The notes written by hand alone.
    "hand",
    # The analyst's notes laid under the ones written by hand: a player whose note by hand is in force is read
    # off that one alone.
    "analyst",
]

# What a part of the model does to a night.
type LineStep = Literal[
    # His season so far, every game alike, and a few games of his preseason projection.
    "usual",
    # His newest games count for more.
    "recent",
    # Who of his teammates is out, held to who was in the games he has played.
    "teammates",
    # The first games after an absence.
    "back",
    # How the league scores against what was projected of it, and how the young get better.
    "league",
    # A note on his minutes or his share of the ball, by hand or the analyst's.
    "note",
    # Who the game is against, and where.
    "opponent",
    # Whether he plays: no step of his line.
    "chance",
]

# What a run came to, over the whole board.
type IdeaVerdict = Literal[
    "worse",
    # Better at something, and worse at nothing by more than `TOLERATED`.
    "better",
    # Better at one thing and worse at another, and neither is small beside the other.
    "mixed",
    # Nothing that could be told from luck, or that mattered.
    "same",
]

# When a night was priced, or what was, for a figure of the board.
type BoardWhen = Literal[
    # That morning, on the injury report of the evening before.
    "tonight",
    # The same nights as the lineups lock, on the day's own report: who is out is mostly known.
    "tipoff",
    # Seven days ahead.
    "week",
    # Twenty-eight days ahead.
    "month",
    # All the games left.
    "rest_of_season",
]

# What the board judges.
type BoardFigure = Literal[
    "minutes",
    # The typical miss of a line, in points.
    "points",
    # The typical miss in points had his minutes been known.
    "points_at_his_minutes",
    # Brier's score of the chance to play.
    "chance",
    # The typical miss in games played.
    "games",
    # The points a night's three best pickups came to, each. Higher is better.
    "pickups",
    # The share of close start-or-sit calls it had right. Higher is better.
    "close_calls",
]

# What a comparison comes to.
type BoardReads = Literal[
    "better",
    "same",
    "maybe_worse",
    "worse",
    # More than luck usually does, and not enough to act on: one in twenty of these is luck.
    "maybe_better",
]

# Where a trial stands.
type TrialOutcome = Literal[
    # Fewer nights than a trial takes, so far.
    "running",
    # Worse at nothing, as far as the nights can tell: it may go live.
    "held",
    # Worse at something, by more than 0.2% and by more than luck usually does.
    "harmed",
]

# Whether an idea adds to the live model or takes a part of it away.
type IdeaKind = Literal[
    # Something the live model does not do.
    "new",
    # Something it does, taken away.
    "live",
]

# What an idea is meant to move. Its values are picked on this, and it is judged on the whole board.
type IdeaAim = Literal[
    "points",
    "minutes",
    "chance",
]

# How days ahead are lined up: as set on ESPN (carried forward) or the best fit for each day's games.
type LineupMode = Literal[
    "espn",
    "best",
]

# Where a game stands.
type GameStatus = Literal[
    "scheduled",
    "live",
    "final",
]

# Whose spot a previewed free agent may have on a day whose lineup is set.
type PreviewedSeat = Literal[
    # Whichever is worth most: the user sets the lineup around him himself.
    "best",
    # An open one, else that of a starter with no game: how a pickup scheduled to start is seated when it is
    # made. A starter who plays never sits for him, and he stays on the bench when a better player of yours
    # there would have the spot.
    "idle",
    # An open one only: nobody moves for him.
    "open",
]

# Whether a day is over, today, or still to come.
type DayKind = Literal[
    "past",
    "today",
    "future",
]

# What a row holds: a player, an open spot, or a previewed add.
type RowKind = Literal[
    "player",
    "open",
    "incoming",
]

# How a player's day stands.
type CellState = Literal[
    "none",
    "final",
    "live",
    "upcoming",
    "out",
    "dnp",
    # His team plays and he isn't expected to: a starting pitcher between two turns. Said only of a sport
    # whose players take turns.
    "rests",
]

# Why a game doesn't count.
type CellTag = Literal[
    "BENCH",
    "SITS",
    "IR",
    "DROP",
    # A start the league's limit has no room for by then. Said only in a league with one.
    "LIMIT",
]

# Which part of the lineup a spot is in.
type SeatGroup = Literal[
    "active",
    "bench",
    "ir",
    "drop",
]

# What the league's limit is counted over.
type AddsPer = Literal[
    "matchup",
    "game_day",
]

# What a move does: bench to a starting slot, anything to the bench, or the rest (one starting slot to
# another, and IR). In the order moves are sent.
type LineupMoveRole = Literal[
    "start",
    "shift",
    "bench",
]

# How a lane's day went, or is planned to.
type LaneState = Literal[
    # A switch that went through.
    "made",
    # A switch whose pickup is pending.
    "scheduled",
    # A switch that didn't go through: the spot's player stayed.
    "failed",
    # The lane decided to keep him.
    "kept",
    # No decision was made in time.
    "missed",
    # The plan ahead, which can change.
    "projected",
]

# How the league sets the matchup's adds: a known total, one whose days aren't counted yet, or no limit.
type AddsLimitKind = Literal[
    "total",
    "uncounted",
    "none",
]

# What a point of the race is: its start, a finished day, now, or a day ahead.
type RacePointKind = Literal[
    "start",
    "final",
    "now",
    "projected",
]

# Where a finished day's totals came from: ESPN's nightly snapshot, or the week's own day totals.
type DayTotalsFrom = Literal[
    "espn",
    "week",
]

# Who is ahead.
type Leader = Literal[
    "you",
    "opp",
    "tie",
]

# A free agent's day at a glance: a game that lands in an open spot, one that benches somebody, one too soon
# to count, or none.
type FreeAgentDay = Literal[
    "none",
    "past",
    "open",
    "busy",
]

# A macro, without its `@`.
type MacroName = Literal[
    # The top free agents, by what each adds to the week.
    "fa",
    # The cheapest player to give up that can be dropped now.
    "worst",
    # Your players ruled out on the day.
    "out",
    # Your starters with no game on the day.
    "idle",
    # Your bench players with a game on the day, none of them ruled out.
    "bench",
    # The opponent's roster.
    "opp",
]

# Only those on waivers, or only those free to add now.
type WaiverStatus = Literal[
    "waivers",
    "free",
]

# Where a game stands.
type NightGameState = Literal[
    "pre",
    "live",
    "final",
]

# What one refresh did.
type Refreshed = RefreshedMorning | RefreshedRerun | RefreshedUnchanged | RefreshedReplaced | RefreshedNoSnapshot

# One press on the desk.
type DeskAct = DeskActMove | DeskActUnmove | DeskActClear | DeskActRow | DeskActUnrow | DeskActRows | DeskActAutoslot | DeskActDrop | DeskActUndrop | DeskActAdd | DeskActSent | DeskActReset

# What to weigh the free agents for.
type PoolAsk = PoolAskWeek | PoolAskDay | PoolAskDrops | PoolAskReplace

# What to read.
type ReadAsk = ReadAskPickups | ReadAskMatchup | ReadAskFreeAgents | ReadAskRoster | ReadAskGames

# What was read, under the ask's own word.
type TerminalRead = TerminalReadMatchup | TerminalReadFreeAgents | TerminalReadRoster | TerminalReadGames | TerminalReadPickups

# A write, its players by ESPN id.
type WriteOp = WriteOpSwap | WriteOpStart | WriteOpBench | WriteOpDrop | WriteOpAdd | WriteOpIr | WriteOpAuto | WriteOpCancel | WriteOpSet

# The write that makes a plan, as the backend's write paths take it.
type PlannedWrite = PlannedWriteLineup | PlannedWriteLineups | PlannedWriteTransact | PlannedWriteSchedule | PlannedWriteCancel


class PlanRequest(TypedDict):
    """Several streamed roster spots to plan together over the days left. Mappings travel as lists of
    pairs, because their order sets the order of the model's rows.
    """

    # Each spot's player now.
    holders: list[PlanStreamer]
    # The free agents who could take one.
    candidates: list[PlanStreamer]
    # The rest of the roster on each day.
    rest_by_day: list[list[RestPlayer]]
    # The sport whose slots these are; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # Each lineup slot and how many the league has.
    slot_counts: list[tuple[int, int]]
    # The adds left; None: no limit.
    adds: NotRequired[int | None]
    # How many more starts the league's limit has room for when the first day begins (`stream_limit`); None:
    # no limit.
    starts_left: NotRequired[float | None]
    # The adds each day allows; None: no limit.
    day_limits: NotRequired[list[int | None] | None]
    # Days before a player the plan drops can hold a spot again. Left out, it reads as 2.
    rehold_after: NotRequired[int]
    # For each position with a limit, the players the spots may hold at it on each day.
    position_room: NotRequired[list[tuple[int, list[int]]] | None]
    # Seconds before a plan is returned as found. Left out, it reads as 10.0.
    time_limit: NotRequired[float]


class PlanStreamer(TypedDict):
    """A player who could hold a spot."""

    player_id: int
    # What he is worth on each day if he plays: 0 with no game, or out.
    values: list[float]
    # The active slots he may fill.
    eligible: list[int]
    # The first day he can take a spot (waivers clearing); 0 for a spot's player now.
    available_from: NotRequired[int]
    # His default position, for the position limits.
    position: NotRequired[int | None]
    # The days he may not be added. Left out, it reads as [].
    no_add: NotRequired[list[int]]
    # The days he may not leave his spot; a free agent's are ignored. Left out, it reads as [].
    kept: NotRequired[list[int]]
    # The chance that he starts on each day, for a pitcher in a league that limits starts (`starts_left`);
    # none without. Left out, it reads as [].
    starts: NotRequired[list[float]]


class RestPlayer(TypedDict):
    """A player in the rest of the roster on one day."""

    player_id: int
    value: float
    eligible: list[int]
    # The chance that he starts that day, as a spot's player has it (`PlanStreamer`).
    starts: NotRequired[float]


class StreamPlan(TypedDict):
    """Who should hold each streamed spot on each day."""

    # Each spot's player now.
    holder_ids: list[int]
    # `spots[k][d]`: who holds spot k on day d.
    spots: list[list[int]]
    # Per spot, its players as runs in day order.
    stretches: list[list[PlanStretch]]
    # What the spots' players add to each day's best lineup.
    day_values: list[float]
    # Their sum.
    value: float
    # The same with the spots' players now kept every day.
    hold_value: float
    adds: int
    # In day order.
    switches: list[PlanSwitch]
    # Proven best; false is the best found in the time limit.
    optimal: bool
    # `marginals[k][d]`: the stretches' values, day by day.
    marginals: list[list[float]]
    # Per spot, what its player now would add if kept every day, the other spots as planned.
    hold_values: list[float]
    # The free agents who could add to a day in a spot, by id.
    considered: list[int]


class PlanStretch(TypedDict):
    """One player holding a spot, from day `start` up to `end` (not included)."""

    player_id: int
    start: int
    end: int
    # What he adds to each day's best lineup with the other spots' players in it, summed. Two spots competing
    # for one seat can each be worth less than their players are together.
    value: float


class PlanSwitch(TypedDict):
    """A spot changing hands: `drop_id` out, `add_id` in, from `day` on."""

    day: int
    spot: int
    drop_id: int
    add_id: int


class LeagueRequest(TypedDict):
    """One league, as the backend read it."""

    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # The lineup day we are in (ESPN's, from 3 AM Eastern; in football the Tuesday the week opened on): the
    # first day projected. (YYYY-MM-DD)
    today: str
    # The league's points per stat, by the sport's stat keys (basketball's are the engine's, and `min`, `dd`
    # and `td`).
    weights: dict[str, float]
    # Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out, it
    # reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]
    # Every week of the season calendar.
    weeks: list[WeekSpan]
    # Matchup period -> the calendar weeks it is played over (a two-week playoff round is two). Its keys are
    # whole numbers, as text. Left out, it reads as {}.
    periods: NotRequired[dict[str, list[int]]]
    current_matchup: int
    regular_season_matchups: int
    playoff_teams: int
    # The survivors of each playoff round are paired again by seed.
    reseed: NotRequired[bool]
    # The league team that is the user's; None when the backend could not tell.
    mine: NotRequired[int | None]
    # ESPN slot name -> count, bench and IR included.
    roster_slots: dict[str, int]
    # Each NBA team whose game today has started -> the share of it still to play (1 at the tip, 0 once
    # final). None: the current matchup's score is ESPN's settled one, and today counts whole.
    today_left: NotRequired[dict[str, float] | None]
    # Left out, it reads as [].
    standings: NotRequired[list[Standing]]
    # Left out, it reads as [].
    schedule: NotRequired[list[Pairing]]
    rosters: list[RosterIn]
    # The free agents read (values and moves price them too). Left out, it reads as [].
    free_agents: NotRequired[list[PlayerIn]]
    # The seed of the season's runs: the same league on the same day plays the same runs.
    seed: NotRequired[int]
    # Left out, it reads as 10000.
    runs: NotRequired[int]


class WeekSpan(TypedDict):
    """One week of the season calendar: its number, first day and length in lineup days (basketball's
    All-Star week is longer; a football week is one, its Tuesday). Which teams play each day comes from
    the model's schedule, not the calendar.
    """

    number: int
    # (YYYY-MM-DD)
    start: str
    days: int


class Standing(TypedDict):
    """A team's record before the current matchup, as ESPN reports it."""

    league_team_id: int
    team_name: str
    rank: int
    wins: int
    losses: int
    ties: int
    points_for: float
    points_against: float


class Pairing(TypedDict):
    """One matchup of the league's schedule: its teams and, once scored, their scores. The current matchup
    carries the live score (ESPN's settled score plus tonight's so far) when the backend could read it,
    else the settled score.
    """

    matchup: int
    home: int
    # None: a bye.
    away: NotRequired[int | None]
    home_score: NotRequired[float | None]
    away_score: NotRequired[float | None]
    # `home`, `away` or `tie`, once final.
    winner: NotRequired[str | None]


class RosterIn(TypedDict):
    """One team's roster."""

    league_team_id: int
    team_name: str
    players: list[PlayerIn]


class PlayerIn(TypedDict):
    """One player on a roster or among the free agents."""

    name: str
    espn_id: NotRequired[int | None]
    # NBA id: how the engine knows him.
    player_id: NotRequired[int | None]
    # His NBA team's tricode as ESPN lists it; the engine's own team wins where it has one.
    team: NotRequired[str | None]
    # The ESPN lineup slots he can start in, by name. Left out, it reads as [].
    slots: NotRequired[list[str]]
    # The ESPN lineup slot he is in now; None when not known (a free agent).
    slot: NotRequired[str | None]
    fallback: NotRequired[Fallback | None]


class Fallback(TypedDict):
    """What the backend values a player at when the engine has no projection of him: his stored-stats
    points per game under the league's scoring, and his chance per game (0 when ESPN lists him OUT or he
    hasn't played this season, else 1).
    """

    value: float
    chance: float
    # He hasn't played this season, so he plays no games until he does.
    unplayed: NotRequired[bool]


class LeagueProjection(TypedDict):
    """A league projected: every roster's weeks ahead, the benchmarks, the matchups and the odds."""

    current_matchup: int
    regular_season_matchups: int
    playoff_matchups: list[int]
    # The calendar weeks the playoffs are played over.
    playoff_weeks: list[int]
    # Weeks with games the NBA hasn't set yet.
    incomplete_weeks: list[int]
    # The median roster's points in a whole week.
    typical_week: float
    # The seasons played out for the odds; 0 once the playoffs are on.
    simulations: int
    in_playoffs: bool
    benchmarks: Benchmarks
    # Best place in the standings first.
    teams: list[TeamProjection]
    matchups: list[MatchupProjection]
    # The engine state it was priced from.
    engine: EngineState
    # How long it took to work out, in milliseconds.
    ms: float


class Benchmarks(TypedDict):
    """An average week still to come, across the league."""

    regular_season: Benchmark
    playoffs: Benchmark


class Benchmark(TypedDict):
    """One measure across the league, and where your team stands in it. Null where there is nothing to
    measure.
    """

    you: float | None
    # 1 is best.
    rank: int | None
    median: float | None
    # The 25th percentile.
    low: float | None
    # The 75th percentile.
    high: float | None
    # The playoff line: the last playoff place's value.
    line: float | None
    best: float | None
    worst: float | None
    average: float | None
    # The teams measured.
    teams: int


class TeamProjection(TypedDict):
    """A roster's weeks ahead and its odds. The odds are null once the playoffs are on."""

    league_team_id: int
    team_name: str
    mine: bool
    # Its place in the league's standings.
    standing: int | None
    wins: int
    losses: int
    ties: int
    points_for: float | None
    points_against: float | None
    # Its average whole week still to come in the regular season.
    regular_season_week: float | None
    regular_season_rank: int | None
    # Its average week in the playoffs.
    playoff_week: float | None
    playoff_rank: int | None
    projected_wins: float | None
    playoff_odds: float | None
    title_odds: float | None
    # Its chance of each playoff seed, the first seed first.
    seed_odds: list[float]
    players_projected: int
    # The names of the players the engine carries no projection for.
    players_unprojected: list[str]


class MatchupProjection(TypedDict):
    """One matchup of the season: the league's scores once it is final, its projections until then."""

    matchup: int
    # The calendar weeks it is played over.
    weeks: list[int]
    # (YYYY-MM-DD)
    start: str | None
    # (YYYY-MM-DD)
    end: str | None
    status: MatchupStatus
    playoffs: bool
    # Whether one of its weeks has games the NBA hasn't set yet.
    schedule_incomplete: bool
    you: float | None
    # 1 is best.
    rank: int | None
    median: float | None
    # The 25th percentile.
    low: float | None
    # The 75th percentile.
    high: float | None
    # The playoff line: the last playoff place's value.
    line: float | None
    best: float | None
    worst: float | None
    average: float | None
    # The teams measured.
    teams: int
    # Your opponent's name; null when it isn't known yet.
    opponent: str | None
    opponent_league_team_id: int | None
    opponent_score: float | None
    # Null until it is final.
    result: MatchupResult | None
    # Your chance to win; null once it is final.
    win_chance: float | None
    # What every roster has or is heading for, in the rosters' order: what the benchmark is of.
    scores: list[TeamScore]


class TeamScore(TypedDict):
    """A roster's points in one matchup."""

    league_team_id: int
    # Its score once it is final; before that, what it has and what the rest is expected to add.
    score: float
    # What of that it has already.
    so_far: float


class EngineState(TypedDict):
    """The engine state an answer was priced from."""

    version: int
    # The fantasy day it prices from. (YYYY-MM-DD)
    as_of: str
    # When it was built, in UTC.
    built_at: str
    # The stored snapshot it sat beside.
    stored_run: str | None


class ValuesRequest(TypedDict):
    """Every player in a league priced over a window."""

    league: LeagueRequest
    # Left out, it reads as {"key": null, "first": null, "last": null}.
    window: NotRequired[WindowIn]


class WindowIn(TypedDict):
    """A window: a preset (`this_week`, `next_4`, `to_playoffs`, `playoffs`, `rest_of_season`), or its
    first and last matchup, which win over the preset.
    """

    key: NotRequired[str | None]
    first: NotRequired[int | None]
    last: NotRequired[int | None]


class LeagueValues(TypedDict):
    """Every player in the league priced over a window and the rest of the season."""

    window: PricedWindow
    # The league's last matchup, playoffs included.
    final_matchup: int
    # The last day of the fantasy season. (YYYY-MM-DD)
    season_end: str | None
    # A list per roster, in the request's order, a price per player.
    rostered: list[list[PlayerPrice]]
    # In the request's order.
    free_agents: list[PlayerPrice]
    # How many starters the league seats.
    starters: int
    # Where your team's points come from, against every roster's. Empty when none of the rosters is yours, or
    # yours has nobody on it.
    tracks: list[PointsTrack]
    # Null when none of your starters' tiers holds a player of yours.
    edge: StartersEdge | None
    # Best players first.
    tiers: list[Tier]
    # The same by what each player adds to his own roster's lineup (`started`): one roster's come to what its
    # lineup scores, so what is ahead or behind here is of the teams' points.
    lineup_tiers: list[Tier]
    # The engine state it was priced from.
    engine: EngineState
    # How long it took to work out, in milliseconds.
    ms: float


class PricedWindow(TypedDict):
    """The window that was priced, as the league's calendar has it."""

    # The preset that was asked for, if one was.
    key: str | None
    first_matchup: int
    last_matchup: int
    # Its calendar weeks.
    weeks: list[int]
    # Its first day from today on. (YYYY-MM-DD)
    start: str | None
    # (YYYY-MM-DD)
    end: str | None
    days: int
    # Whether it reaches into the playoffs.
    playoffs: bool
    schedule_incomplete: bool
    # Its weeks with games the NBA hasn't set yet.
    incomplete_weeks: list[int]


class PlayerPrice(TypedDict):
    """One player priced over the window and the rest of the season."""

    per_game: float
    team_games: int
    games: float
    value: float
    season_games: float
    season_value: float
    # In his own roster's lineup; None for a free agent.
    started: float | None
    window_rank: int
    season_rank: int
    projected: bool
    unplayed: bool
    # His NBA team, as priced (the engine's where it has one).
    team: str | None


class PointsTrack(TypedDict):
    """One place a team's points come from: your team's number among every roster's."""

    # `lineup`, `guards`, `forwards`, `centers`, `position`, `bench`, `depth` or `missed`.
    id: str
    # The position a `position` track is about ("QB"), left out of every other one.
    position: NotRequired[str | None]
    # More is better; false for the bench and missed games, where fewer is.
    higher: bool
    you: float
    median: float
    # The playoff line: the Nth best, N the league's playoff spots.
    line: float
    best: float
    worst: float
    # 1 = best; teams level with each other share the better rank.
    rank: int
    teams: int


class StartersEdge(TypedDict):
    """Your starters' tiers against the league's average, added up."""

    # Your Nth best less the league's average Nth best, over the tiers.
    total: float
    # Tiers where you beat the average, of `tiers`.
    ahead: int
    # Your starters' tiers.
    tiers: int
    # The tier you lead the league by most, when you lead at any.
    best: int | None
    # The tier you trail the league by most, when you trail at any.
    worst: int | None


class Tier(TypedDict):
    """The league's Nth-best players: every roster's Nth-best window value, and yours among them."""

    # N, from 1.
    tier: int
    # Null when your roster has no Nth player.
    you: float | None
    rank: int | None
    average: float
    # Yours less the league's average, as both are shown.
    vs_average: float | None
    median: float
    best: float
    worst: float
    # The rosters with an Nth player.
    teams: int


class MoveRequest(TypedDict):
    """A move to test against a league."""

    league: LeagueRequest
    move: MoveIn


class MoveIn(TypedDict):
    """A move named by ESPN ids. `partner` is the league team on the other side of a trade."""

    # Left out, it reads as [].
    give: NotRequired[list[int]]
    # Left out, it reads as [].
    get: NotRequired[list[int]]
    # Left out, it reads as [].
    add: NotRequired[list[int]]
    # Left out, it reads as [].
    drop: NotRequired[list[int]]
    partner: NotRequired[int | None]
    # The day it counts from; tomorrow when not given. (YYYY-MM-DD)
    from_day: NotRequired[str | None]


class MoveTest(TypedDict):
    """A move tested: the league with and without it, for both teams it touches."""

    # The day the move counts from. (YYYY-MM-DD)
    from_day: str
    move: AppliedMove
    you: MovedTeam
    # The other side of a trade.
    partner: MovedTeam | None
    # Your matchups still to be decided.
    matchups: list[MovedMatchup]
    # The seasons played out for the odds; 0 once the playoffs are on.
    simulations: int
    in_playoffs: bool
    # Weeks with games the NBA hasn't set yet.
    incomplete_weeks: list[int]
    # The engine state it was priced from.
    engine: EngineState
    # How long it took to work out, in milliseconds.
    ms: float


class AppliedMove(TypedDict):
    """The move as it was tested, with what the partner had to do to fit it."""

    partner_league_team_id: int | None
    partner_name: str | None
    give: list[MovePlayer]
    get: list[MovePlayer]
    add: list[MovePlayer]
    drop: list[MovePlayer]
    # Whom the partner drops to fit the trade.
    partner_drops: list[MovePlayer]
    # Whom the partner picks up into a spot the trade opened.
    partner_adds: list[MovePlayer]
    # Roster spots the move leaves you.
    open_spots: int


class MovePlayer(TypedDict):
    """A player in a move."""

    name: str
    espn_id: int | None
    # His NBA id.
    player_id: int | None
    nba_team: str | None
    positions: list[str]
    # The ESPN lineup slot he is in; null for a free agent.
    slot: str | None
    per_game: float
    # His worth over the rest of the fantasy season; null without an ESPN id.
    season_value: float | None
    # His worth over the window searched; null in a move test, which has no window.
    window_value: float | None
    # Whether the engine projects him.
    projected: bool


class MovedTeam(TypedDict):
    """A team before and after a move."""

    league_team_id: int
    team_name: str
    before: Outlook
    after: Outlook
    change: OutlookChange


class Outlook(TypedDict):
    """A team's average weeks still to come and its odds."""

    regular_season_week: float | None
    regular_season_rank: int | None
    playoff_week: float | None
    playoff_rank: int | None
    projected_wins: float | None
    playoff_odds: float | None
    title_odds: float | None


class OutlookChange(TypedDict):
    """An outlook after a move less the one before it; null where either is. A rank that falls is an
    improvement.
    """

    regular_season_week: float | None
    regular_season_rank: int | None
    playoff_week: float | None
    playoff_rank: int | None
    projected_wins: float | None
    playoff_odds: float | None
    title_odds: float | None


class MovedMatchup(TypedDict):
    """One of your matchups before and after a move."""

    matchup: int
    status: MatchupStatus
    playoffs: bool
    # The calendar weeks it is played over.
    weeks: list[int]
    # (YYYY-MM-DD)
    start: str | None
    # (YYYY-MM-DD)
    end: str | None
    # Whether one of its weeks has games the NBA hasn't set yet.
    schedule_incomplete: bool
    # Your opponent's name; null when it isn't known yet.
    opponent: str | None
    opponent_league_team_id: int | None
    before: MatchupOutlook
    after: MatchupOutlook


class MatchupOutlook(TypedDict):
    """How a matchup looks for you."""

    # Your projected score.
    you: float | None
    # Its rank in the league; 1 is best.
    rank: int | None
    opponent_score: float | None
    win_chance: float | None
    # The projected score of the team you trade with, whoever it plays; null without a trade.
    partner: float | None


class LineAsk(TypedDict):
    """The streaming line over a window of a league."""

    league: LeagueRequest
    line: LineIn


class LineIn(TypedDict):
    """What the line needs beside the league: `players` are your roster's, in the request's order, and
    `free_agents` the request's free agents, in its order.
    """

    matchups: list[LineMatchupIn]
    # (ESPN slot id, count) in the league's own order, which sets the order of the model's rows.
    slot_counts: list[tuple[int, int]]
    # Left out, it reads as 2.
    rehold_after: NotRequired[int]
    max_lanes: NotRequired[int | None]
    players: list[LinePlayerIn]
    free_agents: NotRequired[list[LineFreeAgentIn]]


class LineMatchupIn(TypedDict):
    """One matchup of the window: its days (consecutive, ascending) and the adds its lanes may use (None:
    no limit).
    """

    days: list[str]
    adds: NotRequired[int | None]


class LinePlayerIn(TypedDict):
    """One of your players, as the line needs him beside the league request's row: the active slots he may
    fill (ESPN ids), and whether he is locked or on IR.
    """

    espn_id: int
    eligible: list[int]
    protected: NotRequired[bool]
    on_ir: NotRequired[bool]


class LineFreeAgentIn(TypedDict):
    """A free agent a lane could take: his slots, and the first day he can hold a spot when waivers hold
    him.
    """

    espn_id: int
    eligible: list[int]
    # (YYYY-MM-DD)
    available_on: NotRequired[str | None]


class LeagueLine(TypedDict):
    """The streaming line of a window's matchups."""

    matchups: list[MatchupLine]
    # The plans it took.
    solves: int
    # Your players, in the roster's order.
    players: list[ShownPlayer]
    # The engine state it was priced from.
    engine: EngineState
    # How long it took to work out, in milliseconds.
    ms: float


class MatchupLine(TypedDict):
    """One matchup's streaming line: the points a game a pickup is worth to your lineup."""

    # The days planned.
    days: int
    # The adds the lanes could use; None: no limit.
    adds: int | None
    # The team's total with no lanes.
    base: float
    # One per lane count tried, from 1.
    lanes: list[LineLane]
    # The lanes worth running.
    worth_running: int
    # The pickups' points per game; None with no adds, or nobody picked up.
    line: float | None
    # The bottom of the band; None: no pickup left there.
    line_low: float | None
    # The pickups' expected games behind `line`.
    games: float
    # The same for `line_low`.
    low_games: float
    # Your players whose spots the plan streams.
    streamed: list[int]
    # Each player of yours and what he adds to your lineup over the rest of the roster.
    worth: list[tuple[int, float]]


class LineLane(TypedDict):
    """The kth lane: who holds it now, what the plan with k lanes totals and what the kth adds to it."""

    lane: int
    holder: int
    total: float
    gain: float
    # The adds the plan with k lanes makes.
    adds: int
    optimal: bool


class ShownPlayer(TypedDict):
    """One of your players as the line's answer shows him."""

    espn_id: int | None
    # His NBA id.
    player_id: int | None
    nba_team: str | None
    per_game: float
    # Whether the engine projects him.
    projected: bool


class TradesRequest(TypedDict):
    """A search for the trades both sides gain from."""

    league: LeagueRequest
    # Left out, it reads as {"key": null, "first": null, "last": null}.
    window: NotRequired[WindowIn]
    search: NotRequired[SearchIn]


class SearchIn(TypedDict):
    """The search: your protected players by ESPN id (never offered or dropped), one partner to search
    alone, the day the trade counts from, how many to keep and value in full. Left out of the body, it
    is the same as `{}`.
    """

    # Left out, it reads as [].
    protected: NotRequired[list[int]]
    partner: NotRequired[int | None]
    # (YYYY-MM-DD)
    from_day: NotRequired[str | None]
    # Left out, it reads as 20.
    kept: NotRequired[int]
    # Left out, it reads as 400.
    valued: NotRequired[int]


class FoundTrades(TypedDict):
    """The trades both sides gain from over a window, best for you first, and each side's own pickups."""

    # The day a trade counts from. (YYYY-MM-DD)
    from_day: str
    # The window's first and last day from then on. (YYYY-MM-DD)
    start: str | None
    # (YYYY-MM-DD)
    end: str | None
    days: int
    trades: list[FoundTrade]
    # The pickups that gain you the most without a trade.
    free_agent_moves: list[FreeAgentMove]
    # The same for the teams searched.
    partner_free_agent_moves: list[PartnerFreeAgentMove]
    # Trades looked at, those of them valued in full, and those both sides gain from.
    tried: int
    valued: int
    both_gain: int
    # Whether every trade worth valuing was valued.
    complete: bool
    lineups_valued: int
    # The engine state it was priced from.
    engine: EngineState
    # How long it took to work out, in milliseconds.
    ms: float


class FoundTrade(TypedDict):
    """A trade both sides gain from. The gains are points over the window, and a week of it."""

    # The players each side gives, such as `2-for-1`.
    kind: str
    partner_league_team_id: int
    partner_name: str
    give: list[MovePlayer]
    get: list[MovePlayer]
    # Whom you pick up into a spot the trade opens, and drop to fit it.
    add: list[MovePlayer]
    drop: list[MovePlayer]
    # The same for the partner.
    partner_adds: list[MovePlayer]
    partner_drops: list[MovePlayer]
    you_gain: float
    them_gain: float
    you_gain_week: float
    them_gain_week: float


class FreeAgentMove(TypedDict):
    """A pickup that gains a team points over the window."""

    add: MovePlayer
    # Null when there is a spot open for him.
    drop: MovePlayer | None
    gain: float
    gain_week: float


class PartnerFreeAgentMove(TypedDict):
    """A pickup another team would gain from."""

    partner_league_team_id: int
    partner_name: str
    add: MovePlayer
    # Null when there is a spot open for him.
    drop: MovePlayer | None
    gain: float
    gain_week: float


class DailyRequest(TypedDict):
    """`POST /v1/boards/daily`: both standard boards, as the Draft lab would show them right now."""

    season: str
    # The fantasy day (ESPN's, 3 AM ET). (YYYY-MM-DD)
    today: str
    # Whether today is in the regular season: games are then counted from today on, and this season's games
    # fold into every line.
    in_season: bool
    # The whole season, every week, in order.
    calendar: list[CalendarWeek]
    scoring: StandardScoring
    projections: list[ProjectionIn]
    season_rows: NotRequired[list[SeasonIn]]
    # Where each player plays now (`nba.player_profiles`). Its keys are whole numbers, as text. Left out, it
    # reads as {}.
    current_team: NotRequired[dict[str, str | None]]
    # The freshest live projection (no older than two days); None prices the board on the blend.
    live: NotRequired[LiveIn | None]


class CalendarWeek(TypedDict):
    """One fantasy week of the season calendar: its number, its first day, and the teams that play on each
    of its days (the All-Star week is two weeks long). In baseball a team with two games on a day is
    named twice.
    """

    number: int
    # (YYYY-MM-DD)
    start: str
    days: list[list[str]]


class StandardScoring(TypedDict):
    """The standard league's scoring, from cv-core's vocabulary (`scoring_vocab`)."""

    # ESPN's default points weights, in cv-core's order: the points board, and the volume the category board
    # seeds its cohort on.
    weights: list[tuple[str, float]]
    # The standard nine categories, each with the makes and attempts of a rate.
    categories: list[Category]
    # How many regular-season games one fantasy-playoff game counts as; snapped to the steps a drafter can
    # pick. None is the default.
    playoff_weight: NotRequired[float | None]


class Category(TypedDict):
    """One of a league's categories as the request names it: a counting stat, or a rate with the makes and
    attempts it is made of.
    """

    key: str
    # Left out, it reads as true.
    higher_is_better: NotRequired[bool]
    numerator: NotRequired[str | None]
    denominator: NotRequired[str | None]
    # What a rate is counted per: 27 for an ERA, which is the earned runs of 27 outs. 1 when it isn't said.
    per: NotRequired[float]
    # A second rate that is added to it: slugging, where the first is on-base and the category OPS.
    plus: NotRequired[Ratio | None]


class Ratio(TypedDict):
    """One stat over another, `per` times."""

    numerator: str
    denominator: str
    per: NotRequired[float]


class ProjectionIn(TypedDict):
    """One player's preseason projection (`nba.player_projections`, source `cv`)."""

    player_id: int
    # Per game, by canonical key.
    line: dict[str, float]
    projected_gp: NotRequired[int | None]
    dd_rate: NotRequired[float | None]
    td_rate: NotRequired[float | None]
    # The team of his last qualifying season (the board's stand-in where no profile says).
    team: NotRequired[str | None]


class SeasonIn(TypedDict):
    """One player's season so far (his newest `nba.player_season_stats` row of the season)."""

    player_id: int
    gp: int
    # Season totals, by canonical key.
    totals: dict[str, float]
    # Season fantasy points under the house weights (the stored `fpts`).
    fpts: NotRequired[float]
    team: NotRequired[str | None]


class LiveIn(TypedDict):
    """The morning's live projection."""

    # (YYYY-MM-DD)
    as_of: str
    rows: list[LiveRowIn]


class LiveRowIn(TypedDict):
    """One player's row of the morning's live projection, as stored."""

    player_id: int
    # The team the projection placed him on (`raw.team`).
    team: NotRequired[str | None]
    # His line in a game he plays, per game.
    line: dict[str, float]
    # `raw.timeline`: `[first day, last day, games, chance, minutes, usage]` per run of his team's games. Read
    # leniently: an entry that can't be read is left out.
    timeline: NotRequired[Any]


class DailyAnswer(TypedDict):
    """The standard league's two boards, points and nine categories, as of today."""

    season: str
    # The fantasy day games are counted from. (YYYY-MM-DD)
    as_of: str
    in_season: bool
    model: str
    # The morning of the live projection behind the board; None on the blend. (YYYY-MM-DD)
    live_as_of: str | None
    prior_games: int
    league_size: int
    rounds: int
    playoff_weight: float
    playoff_weeks: list[int]
    counts: PoolCounts
    # In points-board order.
    players: list[BoardRow]
    # How long it took to work out, in milliseconds.
    ms: float


class PoolCounts(TypedDict):
    """How the pool was built."""

    pool: int
    live: int
    blended: int
    season_only: int


class BoardRow(TypedDict):
    """One player on both boards."""

    player_id: int
    # live | projection | season: where his line came from.
    line_source: str
    team: str | None
    # Games played this season; None before opening night.
    season_gp: int | None
    points: BoardPlace
    categories: BoardPlace


class BoardPlace(TypedDict):
    """One player's place on one board."""

    rank: int
    # The per-game number the board shows: fantasy points, or the 9-cat index.
    value: float
    # What the rank is ordered by.
    score: float
    # The games he is expected to play from here.
    games: float


class StandardRequest(TypedDict):
    """`POST /v1/boards/standard`: the editor's pool on both standard boards."""

    calendar: list[CalendarWeek]
    scoring: StandardScoring
    players: list[StandardIn]


class StandardIn(TypedDict):
    """One player as the projections editor holds him."""

    player_id: int
    line: dict[str, float]
    # Expected games; None is "nobody projects them" (valued at 65).
    games: NotRequired[float | None]
    team: NotRequired[str | None]
    dd_rate: NotRequired[float | None]
    td_rate: NotRequired[float | None]


class StandardAnswer(TypedDict):
    """Where each player sent ranks in the standard league, on both boards."""

    league_size: int
    rounds: int
    playoff_weight: float
    playoff_weeks: list[int]
    # One per player sent, in the order sent.
    players: list[StandardRank]
    # How long it took to work out, in milliseconds.
    ms: float


class StandardRank(TypedDict):
    """One projection's place in the standard league, both formats."""

    player_id: int
    points_rank: int
    points_value: float
    points_season: float
    category_rank: int
    category_value: float
    category_score: float
    # Effective games in the standard league.
    games: float


class LedgerRequest(TypedDict):
    """Roster moves to score, and the box scores to score them from."""

    scoring: LedgerScoring
    # The last day with box scores (None before the first). (YYYY-MM-DD)
    stats_through: NotRequired[str | None]
    games: NotRequired[list[LedgerGameIn]]
    moves: list[LedgerMoveIn]


class LedgerScoring(TypedDict):
    """The league's scoring (`cv_core.league_scoring`): its points weights, and its categories when it
    plays categories.
    """

    format: ScoringFormat
    # The weights a points league scores, in the league's order, zeros and rate stats left out. Left out, it
    # reads as [].
    point_weights: NotRequired[list[tuple[str, float]]]
    # Left out, it reads as [].
    categories: NotRequired[list[Category]]


class LedgerGameIn(TypedDict):
    """One box score line of a player."""

    player_id: int
    # (YYYY-MM-DD)
    date: str
    # The stat table's columns, by name; the double-double flags are made here.
    line: dict[str, float]


class LedgerMoveIn(TypedDict):
    """One move: the day it counted, the last day of that matchup, and its sides."""

    # (YYYY-MM-DD)
    day: str
    # (YYYY-MM-DD)
    matchup_end: NotRequired[str | None]
    add: NotRequired[LedgerAddIn | None]
    drop: NotRequired[LedgerDropIn | None]


class LedgerAddIn(TypedDict):
    """The added player: his NBA id (None when it isn't known: no games) and the days he sat in an active
    slot on this team.
    """

    player_id: NotRequired[int | None]
    # Left out, it reads as [].
    active_days: NotRequired[list[str]]


class LedgerDropIn(TypedDict):
    """The dropped player: his NBA id (None when it isn't known: no games)."""

    player_id: NotRequired[int | None]


class LedgerAnswer(TypedDict):
    """What each move gained over its windows."""

    # One per move sent, in the order sent.
    moves: list[LedgerWindows]
    # How long it took to work out, in milliseconds.
    ms: float


class LedgerWindows(TypedDict):
    """A move's three windows."""

    day: LedgerWindow
    matchup: LedgerWindow
    two_weeks: LedgerWindow


class LedgerWindow(TypedDict):
    """One window's result."""

    # (YYYY-MM-DD)
    start: str
    # (YYYY-MM-DD)
    end: str
    complete: bool
    add: LedgerSide | None
    drop: LedgerSide | None
    net: NotRequired[float | None]
    edge: NotRequired[LedgerEdge | None]


class LedgerSide(TypedDict):
    """One side of a window: its games and points (a points league) or category totals."""

    games: int
    points: NotRequired[float | None]
    totals: NotRequired[dict[str, float] | None]
    counted_games: NotRequired[int | None]
    counted_points: NotRequired[float | None]
    counted_totals: NotRequired[dict[str, float] | None]


class LedgerEdge(TypedDict):
    """The categories the add won, lost and tied against the drop."""

    won: list[str]
    lost: list[str]
    tied: list[str]


class DayRequest(TypedDict):
    """One board and the plans asked of it."""

    # The board's fantasy day. (YYYY-MM-DD)
    day: str
    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # A points league's weights, by the sport's stat keys; none for a category league.
    weights: NotRequired[dict[str, float] | None]
    # Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out, it
    # reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]
    # A category league's categories. With neither, every player keeps the backend's value.
    categories: NotRequired[list[Category] | None]
    rules: BoardRules
    # Slot id -> how many the league has. Its keys are whole numbers, as text.
    slot_counts: dict[str, int]
    players: list[DayPlayer]
    # Dime's pins for the day: locked for the fill. Left out, it reads as [].
    pinned: NotRequired[list[int]]
    # Players Dime expects to miss the day: out for the fill. Left out, it reads as [].
    sitting: NotRequired[list[int]]
    # Your limit on a stat in the day's matchup, in a league that has one: a pitching staff's starts.
    limit: NotRequired[LimitAhead | None]
    fill: NotRequired[FillAsk | None]
    ir: NotRequired[IrAsk | None]
    reaction: NotRequired[ReactionAsk | None]


class BoardRules(TypedDict):
    """The board's vocabulary, as cv-core spells it (`cv_core.espn_vocab`): the slot ids that score, the
    bench's and IR's, the slots nothing edits, and which status words are out, may go to IR, and are
    doubtful.
    """

    active: list[int]
    bench: int
    ir: int
    # Left out, it reads as [].
    untouchable: NotRequired[list[int]]
    out: list[str]
    ir_statuses: list[str]
    doubtful: list[str]


class DayPlayer(TypedDict):
    """One player on the board, as ESPN has him."""

    # ESPN id: how the board and its moves name him.
    player_id: int
    # NBA id: how the engine knows him.
    nba_id: NotRequired[int | None]
    name: str
    slot_id: int
    # Left out, it reads as [].
    eligible_slot_ids: NotRequired[list[int]]
    has_game: bool
    locked: NotRequired[bool]
    # ESPN's `injured` flag: its IR rule.
    injured: NotRequired[bool]
    # "vs LAL · 7:30 PM", the note on a start.
    game_note: NotRequired[str | None]
    # ESPN's status word.
    status: NotRequired[str | None]
    # Our verdict, where the backend put one on him.
    verdict: NotRequired[StatusIn | None]
    # The backend's value for him (the stored average, or the category value): his worth wherever the engine
    # doesn't price him.
    value: NotRequired[float]


class StatusIn(TypedDict):
    """Our verdict as the planner's status word, and the one before it (out before doubtful is an upgrade)."""

    status: NotRequired[str | None]
    previous: NotRequired[str | None]


class LimitAhead(TypedDict):
    """Your side's limit in the matchup a day is in."""

    limit: StatLimit
    # The matchup's last day: what isn't used by then is lost. (YYYY-MM-DD)
    last_day: str


class StatLimit(TypedDict):
    """The most of a stat a side may use in a matchup, and what it has used."""

    # The stat, as a player's line names it: a pitcher's starts.
    stat: str
    # The day that begins with this many used, or more, counts none of it.
    most: float
    # Used on the days before today (before the board's day, on a day's board).
    before: float
    # Used today so far: a start does once its game has begun.
    today: NotRequired[float]


class FillAsk(TypedDict):
    """Ask for the day's best lineup."""

    statuses: Statuses
    # Plan on `ir_first`'s board (needs the `ir` ask).
    ir_first: NotRequired[bool]


class IrAsk(TypedDict):
    """Ask for the moves to and from IR."""

    # Whose statuses say who plays today (one expected to play stays off IR). IR's own moves read ESPN's
    # statuses, since ESPN enforces them.
    playing: Statuses


class ReactionAsk(TypedDict):
    """Ask how to cover one player who turned out not to play."""

    trigger_player_id: int
    statuses: Statuses


class DayAnswer(TypedDict):
    """What was asked of the board, and each player's worth to it. A plan that wasn't asked for is null."""

    values: list[DayValue]
    fill: DayPlan | None
    ir: list[IrAction] | None
    reaction: DayPlan | None
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class DayValue(TypedDict):
    """What a player is worth to the plans: on the board's day, and per game of his team ahead."""

    player_id: int
    day: float
    ahead: float
    # Priced by the engine (false: the backend's value).
    projected: bool


class DayPlan(TypedDict):
    """Lineup moves for the day, and the players it found no spot for."""

    moves: list[DayMove]
    unfilled: list[Unfilled]
    summary: str


class DayMove(TypedDict):
    """One player moved between two slots."""

    player_id: int
    from_slot_id: int
    to_slot_id: int
    # start | bench | shift
    role: str
    note: str | None


class Unfilled(TypedDict):
    """A player with a game the plan could not start."""

    player_id: int
    name: str
    slot_id: int
    # no_eligible_slot | slot_holder_locked
    reason: str


class IrAction(TypedDict):
    """A player who should go to IR, or come back from it."""

    # ir_in (an active or bench slot -> IR) | ir_out (IR -> an open active slot or the bench)
    kind: str
    player_id: int
    # None when the roster has no spot for the player coming back.
    move: DayMove | None
    # roster_full
    blocked_reason: str | None


class DraftRequest(TypedDict):
    """`POST /v1/draft/board`."""

    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    season: str
    # The day an in-season board counts from (the backend's rule: after opening night, and not an imported
    # room or one that started before it); None values the preseason. (YYYY-MM-DD)
    first_day: NotRequired[str | None]
    # The whole season, every week, in order. Left out, it reads as [].
    calendar: NotRequired[list[CalendarWeek]]
    league: LeagueIn
    # The pool before this season's games, in the backend's order. Basketball's only, like `season_rows`: any
    # other sport's players are priced here, and sending some is refused.
    players: NotRequired[list[PriorIn]]
    season_rows: NotRequired[list[SeasonRowIn]]
    people: NotRequired[list[PersonIn]]
    # Today's injury report, in season: every player not cleared to play. None before it. Its keys are whole
    # numbers, as text.
    live_injury: NotRequired[dict[str, str] | None]
    room: NotRequired[RoomIn]


class LeagueIn(TypedDict):
    """The league the room drafts for."""

    # points | categories | roto
    format: str
    # A points league's own weights, in its order. Left out, it reads as [].
    weights: NotRequired[list[tuple[str, float]]]
    # What it pays a position in place of those, by the position's name. Basketball pays every position alike.
    # Left out, it reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]
    # ESPN's default points weights: every row's points per game, and the volume a category board seeds its
    # cohort on.
    default_weights: list[tuple[str, float]]
    categories: NotRequired[list[CategoryIn]]
    # Teams in the draft (the room's pick order, else the league's); None when neither says.
    league_size: NotRequired[int | None]
    # Draftable roster spots (the room's rounds, else the lineup's); None when neither says.
    rounds: NotRequired[int | None]
    # The lineup the room drafts for, in the league's order; empty for a league whose settings never synced.
    # Left out, it reads as [].
    roster_slots: NotRequired[list[tuple[str, int]]]
    # Hard caps by primary position. Left out, it reads as {}.
    position_limits: NotRequired[dict[str, int]]
    provider: NotRequired[str | None]
    # The league's matchup periods as synced: where its playoffs fall is read off them.
    matchup_periods: NotRequired[Any]
    # How many regular-season games one playoff-week game counts as; snapped to the steps offered.
    playoff_weight: NotRequired[float | None]


class CategoryIn(TypedDict):
    """One of the league's categories, with the label the room shows."""

    key: str
    label: NotRequired[str | None]
    # Left out, it reads as true.
    higher_is_better: NotRequired[bool]
    numerator: NotRequired[str | None]
    denominator: NotRequired[str | None]
    # What a rate is counted per: 27 for an ERA. Basketball's are all 1. Left out, it reads as 1.0.
    per: NotRequired[float]
    # A second rate that is added to it: slugging, where the category is OPS. Basketball has none.
    plus: NotRequired[Ratio | None]


class PriorIn(TypedDict):
    """One player of the pool before this season's games: a projection, else his last season."""

    player_id: int
    # Per game, by canonical key.
    line: dict[str, float]
    # projection | baseline
    source: str
    # A projection's games; None where nothing projects them.
    projected_gp: NotRequired[int | None]
    # A baseline row's stored points per game; None is worked out from the line.
    fpts_avg: NotRequired[float | None]
    dd_rate: NotRequired[float | None]
    td_rate: NotRequired[float | None]
    # The team of his last qualifying season.
    team: NotRequired[str | None]


class SeasonRowIn(TypedDict):
    """One player's season so far, per game."""

    player_id: int
    gp: int
    line: dict[str, float]
    # Fantasy points per game under the house weights, as stored.
    fpts_avg: NotRequired[float]
    team: NotRequired[str | None]


class PersonIn(TypedDict):
    """What is on file about one player beside his line."""

    player_id: int
    # Where he plays now (`nba.player_profiles`).
    current_team: NotRequired[str | None]
    # His coarse position in basketball (G, F-C): what a cap falls back to.
    coarse: NotRequired[str | None]
    # ESPN's market snapshot carries him.
    in_market: NotRequired[bool]
    # ESPN's rank on this league's board: this morning's in season, the snapshot's before. For a recap, that
    # of the day the room was drafted.
    rank: NotRequired[int | None]
    # The snapshot's rank. Nothing reads it any more: `rank` is the snapshot's before the season. Deprecated:
    # it is going away.
    snapshot_rank: NotRequired[int | None]
    # The preseason crowd's average draft position. In season it decides nothing.
    adp: NotRequired[float | None]
    # ESPN's auction value on the same list as `rank`: what the recap prices a pick on.
    auction: NotRequired[float | None]
    # His ESPN primary position (PG ... C, or his sport's own).
    primary: NotRequired[str | None]
    # The lineup slots he can start in, by ESPN's names.
    slots: NotRequired[list[str] | None]
    # The market snapshot's injury flag; None is healthy.
    injury: NotRequired[str | None]


class RoomIn(TypedDict):
    """The room: who is drafted, by which seat, and whose pick is next."""

    my_slot: NotRequired[int | None]
    # Left out, it reads as [].
    punts: NotRequired[list[str]]
    # cv | espn: what orders the pick cards. Left out, it reads as "cv".
    rank_source: NotRequired[str]
    # ESPN ranks somebody: without it the cards are ordered by the room score whatever was asked.
    has_market: NotRequired[bool]
    # One past the last pick made on the clock.
    front: NotRequired[int | None]
    # My next turn, counted from the front.
    my_next_pick: NotRequired[int | None]
    # Drafted by anyone. Left out, it reads as [].
    picked: NotRequired[list[int]]
    # Drafted by me. Left out, it reads as [].
    mine: NotRequired[list[int]]
    # My picks of players the database doesn't know yet, by pick number: they fill a slot too. Left out, it
    # reads as [].
    unlisted: NotRequired[list[int]]
    # Seat -> the players it has drafted, every seat. Its keys are whole numbers, as text. Left out, it reads
    # as {}.
    seats: NotRequired[dict[str, list[int]]]


class DraftAnswer(TypedDict):
    """The room's board: every player valued, the pick cards, and what they were scored on."""

    # Every valued player, best first (the order `cv_rank` counts).
    players: list[DraftPlayer]
    # In the order sent.
    market_only: list[MarketOnlyOut]
    recommendations: list[PickCard]
    # What ordered the cards (the room's ask, or cv with no market to order by).
    rank_source: str
    # None in a points league.
    fit: FitOut | None
    # My players in the league's lineup.
    lineup: DraftLineup
    congestion: CongestionOut
    playoffs: PlayoffsOut | None
    playoff_weight: float
    in_season: InSeasonOut | None
    counts: DraftCounts
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class DraftPlayer(TypedDict):
    """One valued player, in big-board order."""

    player_id: int
    # His place over the full pool, drafted players included.
    cv_rank: int
    # Not drafted by anyone.
    available: bool
    # Points per game under the league's weights, or the category index.
    value: float
    season_value: float
    # His season's value over that of the last starter the league has at his position, before anybody is
    # drafted: what the board is ordered by where no slot takes everybody. Left out in basketball, where it
    # goes by `season_value`.
    over: NotRequired[float | None]
    # projection | baseline | season | live
    value_source: str
    team: str | None
    # Effective games behind the value.
    season_games: float
    fpts_avg: float
    # Games played this season and points per game in them; None before opening night.
    season_gp: int | None
    season_fpts_avg: float | None
    playoff: PlayoffGames | None
    market_delta: int | None
    fit_value: float | None
    fit_rank: int | None
    availability: str | None
    cap_blocked: bool
    room_rank: int | None
    room_score: float | None
    injury_status: str | None
    # Per game in basketball, and over his season in baseball.
    categories: dict[str, float | None] | None
    category_z: dict[str, float] | None
    score: float | None
    # What the live projection read about him, where it priced him.
    live_parts: NotRequired[Any]


class PlayoffGames(TypedDict):
    """His team's games inside the league's playoff weeks."""

    games: int
    # On light nights.
    light: int
    per_week: list[int]


class MarketOnlyOut(TypedDict):
    """A player ESPN ranks that no stat line can value."""

    player_id: int
    team: str | None
    playoff: PlayoffGames | None
    availability: str | None
    cap_blocked: bool
    injury_status: str | None


class PickCard(TypedDict):
    """One pick card: a candidate with the whole score taken apart."""

    player_id: int
    primary_position: str | None
    value: float
    season_value: float
    vorp: float
    score: float
    # What ordered the cards: cv | espn.
    source: str
    market_rank: int | None
    cv_rank: int
    components: list[PickCardComponent]
    # One sentence on what drove the pick; the backend puts his name in front.
    reason: str


class PickCardComponent(TypedDict):
    """One term of a pick card."""

    key: str
    label: str
    value: float
    in_score: bool
    detail: str


class FitOut(TypedDict):
    """Where the roster stands in each category, against an average team's pace."""

    needs: list[CategoryNeed]
    punts: list[str]
    pace_source: str
    seats_drafted: int


class CategoryNeed(TypedDict):
    """One category's standing on this roster, and what fit does about it."""

    key: str
    label: str
    # The summed score this roster holds in the category.
    mine: float
    # What an average team holds after the same number of picks.
    pace: float
    # `(pace - mine) / spread`, clamped: positive is behind pace.
    need: float
    # 0 when punted, else `1 + FIT_GAIN x need`.
    weight: float
    punted: bool
    # Where this roster stands among the seats, 1 = holds the most; None when they can't be read.
    my_rank: int | None
    seats: int | None


class DraftLineup(TypedDict):
    """My drafted players in the league's lineup."""

    # Every slot of the league, the most specific first and the bench last; empty when its lineup isn't known.
    seats: list[DraftSeat]
    # Players no slot is left for.
    overflow: list[DraftedPlayer]
    # The starting slots still empty.
    open: list[OpenSeats]
    # My players at each capped primary position.
    caps: list[PositionCap]


class DraftSeat(TypedDict):
    """One slot of the league's lineup, and who sits in it."""

    slot: str
    # None: the slot is open.
    holder: DraftedPlayer | None


class DraftedPlayer(TypedDict):
    """A drafted player: by his id, or by my pick that took him when the database doesn't know him yet."""

    player_id: int | None
    # The pick's number, only for a player with no id.
    pick: int | None


class OpenSeats(TypedDict):
    """The seats still empty at one starting slot."""

    slot: str
    count: int


class PositionCap(TypedDict):
    """How many of my players are at a capped position, and how many the league allows."""

    position: str
    count: int
    limit: int


class CongestionOut(TypedDict):
    """The roster's own lineup pressure."""

    benched_per_week: float
    benched_season: float
    sample_weeks: list[int]
    season_weeks: int
    slots: int
    stacks: list[StackOut]
    no_team: list[int]
    # How many candidates the room scored.
    evaluated: int


class StackOut(TypedDict):
    """The roster's players on one NBA team, who play the same nights."""

    team: str
    count: int
    player_ids: list[int]


class PlayoffsOut(TypedDict):
    """The league's playoff weeks and the games in them."""

    weeks: list[int]
    rounds: list[list[int]]
    label: str
    source: str
    weight: float
    weights: list[float]
    games_min: int
    games_max: int
    games_mean: float


class InSeasonOut(TypedDict):
    """What a board held in season valued differently."""

    # (YYYY-MM-DD)
    games_from: str
    # What built the values: the live projection's name, or the blend's.
    model: str
    # (YYYY-MM-DD)
    live_as_of: str | None
    live_version: str | None
    # Players the live projection values.
    live: int
    prior_games: int
    blended: int
    season_only: int
    # Flagged today and not priced for it: hurt since the projection was made.
    injured_since_projection: int


class DraftCounts(TypedDict):
    """Where the pool's lines came from, in players."""

    pool: int
    projection: int
    baseline: int


class RecapRequest(TypedDict):
    """`POST /v1/draft/recap`."""

    # The room's facts as its board reads them; `room.my_slot` is my seat.
    board: DraftRequest
    picks: list[RecapPickIn]
    # snake | auction: an auction's pick number is a nomination order, so nothing is priced by slot. Left out,
    # it reads as "snake".
    draft_type: NotRequired[str]
    # cv | espn: whose pricing grades the seats (the backend's rule about whose board the room is). Left out,
    # it reads as "cv".
    grade_basis: NotRequired[str]


class RecapPickIn(TypedDict):
    """One recorded pick."""

    overall_pick: int
    # The seat that made it; None in a room that never learned its pick order.
    slot: NotRequired[int | None]
    by_me: NotRequired[bool]
    # None for a pick whose player never resolved.
    player_id: NotRequired[int | None]
    espn_team_id: NotRequired[int | None]
    # What an auction paid.
    bid: NotRequired[float | None]


class RecapAnswer(TypedDict):
    """A finished draft graded: every pick, every seat, and the season the rosters project to."""

    # In pick order.
    picks: list[RecapPick]
    # One per seat that made a pick, by seat.
    seats: list[RecapSeat]
    standings: list[RecapStanding]
    # The quantity a seat's grade ranks on, by name.
    graded_by: str
    # The picks that nothing values.
    unscored: int
    # The picks that name no seat.
    unattributed: int
    # The morning of the live projection that priced the pool; None before opening night and on the blend.
    # (YYYY-MM-DD)
    live_as_of: str | None
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class RecapPick(TypedDict):
    """One pick, against the pool's board and the market's."""

    overall_pick: int
    player_id: int | None
    # The team the pool valued him on.
    team: str | None
    # What our board says he is worth: a game of his in basketball, and in baseball his season over that of
    # the last starter at his position. None when nothing values him.
    value: float | None
    cv_rank: int | None
    # ESPN's rank, on the list the room is priced on (`rank` as it was sent).
    market_rank: int | None
    adp: float | None
    # Our rank less the pick's number: below zero when he lasted past it.
    surplus_cv: int | None
    # The same of his ADP.
    surplus_market: float | None
    # His value less that of the player our board ranks at this pick. None in an auction.
    value_over_slot: float | None
    # ESPN's auction value for him.
    market_value: float | None
    # ESPN's rank less the pick's number.
    surplus_espn: int | None
    # ESPN's auction value for him less that of the player ESPN ranks at this pick. None in an auction.
    market_value_over_slot: float | None
    # ESPN's auction value for him less what was bid. Only in an auction.
    market_value_over_bid: float | None


class RecapSeat(TypedDict):
    """One seat's draft, summed over its picks."""

    slot: int
    espn_team_id: int | None
    is_me: bool
    picks: int
    # Its picks that nothing values.
    unscored: int
    total_value: float
    value_over_slot: float | None
    # A to F, on where the seat stands among this room's.
    grade: str | None
    # Its place on what it is graded by, best first; ties share the average place.
    position: float
    # The number of its best pick, by what it is graded by.
    best_pick: int | None
    worst_pick: int | None
    market_value_over_slot: float | None
    market_value_over_bid: float | None
    # Its picks that ESPN has no auction value for.
    unpriced: int


class RecapStanding(TypedDict):
    """Where one seat's roster stands among the others."""

    slot: int
    # Empty in a points league, as `h2h` is.
    categories: list[CategoryLine]
    roto_points: float | None
    roto_rank: float | None
    # What its players are worth over the season. Only in a points league, as `value_rank` is.
    season_value: float | None
    value_rank: float | None
    # The categories it wins in an average matchup; a tie counts half.
    expected_wins: float | None
    h2h: list[H2HCell]


class CategoryLine(TypedDict):
    """One category of a seat's roster, ranked among the seats."""

    key: str
    label: str
    z_sum: float
    rank: float
    roto_points: float


class H2HCell(TypedDict):
    """A seat's categories against one other seat."""

    opponent_slot: int
    won: int
    lost: int
    tied: int


class MockRequest(TypedDict):
    """`POST /v1/draft/mock`."""

    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    session_id: int
    # The picks to make, in order: from the front to where the run should stop, the spent ones (keepers, picks
    # already recorded) left out.
    turns: list[MockTurn]
    # Seat -> the players it already holds. Its keys are whole numbers, as text. Left out, it reads as {}.
    seats: NotRequired[dict[str, list[int]]]
    # Hard caps by primary position. Left out, it reads as {}.
    position_limits: NotRequired[dict[str, int]]
    # The league's lineup, its bench included. Read only in a sport where no slot takes everybody, for a seat
    # to draft a team that can fill it; the sport's usual one when it isn't sent. Left out, it reads as [].
    roster_slots: NotRequired[list[tuple[str, int]]]
    # Each player's primary and coarse position: what a cap counts. And his slots, where `roster_slots` is
    # read.
    people: NotRequired[list[PersonIn]]
    # The market's queue, everyone already drafted left out. None with no market snapshot: the queue is then
    # `board`'s pool in our own order.
    candidates: NotRequired[list[MockCandidateIn] | None]
    # Everyone already drafted: left out of our own board's queue. Left out, it reads as [].
    drafted: NotRequired[list[int]]
    # The room's board facts, sent only with no market snapshot.
    board: NotRequired[DraftRequest | None]


class MockTurn(TypedDict):
    """One pick to make: its number and the seat on the clock."""

    overall_pick: int
    seat: NotRequired[int | None]


class MockCandidateIn(TypedDict):
    """One draftable player as the seats see him: where the market expects him to go, lower sooner."""

    player_id: int
    order_key: float


class MockAnswer(TypedDict):
    """The picks the room's empty seats made."""

    picks: list[MockPick]
    # None when every turn was played.
    stopped: MockStopped | None
    # The seats drafted by our own board: there was no market to draft by.
    by_value: bool
    # The morning of the live projection that priced our own board, when it ordered the queue. (YYYY-MM-DD)
    live_as_of: str | None
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class MockPick(TypedDict):
    """One pick made."""

    overall_pick: int
    player_id: int


class MockStopped(TypedDict):
    """A run that stopped before its last turn."""

    # The first pick not made.
    at: int
    # cap_blocked | pool_exhausted
    reason: str
    # The seat a cap stop was for.
    seat: int | None


class StatsRequest(TypedDict):
    """A pool of stat lines to score by category."""

    categories: list[Category]
    rows: list[StatsRowIn]
    matchup: NotRequired[StatsMatchupIn | None]


class StatsRowIn(TypedDict):
    """One player of the pool: his line per game, and what orders him among equal scores."""

    id: int
    line: dict[str, float]
    tiebreak: NotRequired[float]


class StatsMatchupIn(TypedDict):
    """The matchup to lean the values toward: every scored category's projected totals, and the games one
    streamed spot plays over the days left.
    """

    margins: list[MarginIn]
    games: float


class MarginIn(TypedDict):
    """One category's projected totals in the matchup, yours and the opponent's."""

    key: str
    you: float
    opp: float


class StatsAnswer(TypedDict):
    """The pool scored by category."""

    # Best first.
    rows: list[StatsRow]
    # In the categories' order; None without a matchup.
    weights: list[CategoryWeight] | None
    # How long it took to work out, in milliseconds.
    ms: float


class StatsRow(TypedDict):
    """One player scored. `values` are what the desk shows beside the z-scores: a counting stat per game, a
    rate as a fraction (None with no attempts).
    """

    id: int
    values: dict[str, float | None]
    z: dict[str, float]
    score: float
    value: float
    matchup_value: float | None


class CategoryWeight(TypedDict):
    """One category's place in the matchup: the margin (positive when you lead) and its weight."""

    key: str
    margin: float
    weight: float


class StreamRequest(TypedDict):
    """The free agents of a matchup, to price and put in order."""

    mode: StreamMode
    # The matchup's first day: the game days count from it. (YYYY-MM-DD)
    start: str
    # The fantasy day: prices run from it. (YYYY-MM-DD)
    today: str
    # The day the list is for (`live_day` is his price on it). (YYYY-MM-DD)
    on_day: str
    # A day's list: its day index (the next one counts on a back-to-back).
    target_day: NotRequired[int | None]
    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # A points league's weights (empty for a category league).
    weights: dict[str, float]
    # Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out, it
    # reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]
    # A category league's categories.
    categories: NotRequired[list[Category] | None]
    players: list[StreamFreeAgent]
    swap: NotRequired[SwapAsk | None]
    # Your limit on a stat in the matchup, in a league that has one: a pitching staff's starts.
    limit: NotRequired[LimitAhead | None]
    # With a limit: the players whose starts it is kept for, yours. Left out, it reads as [].
    staff: NotRequired[list[StaffIn]]


class StreamFreeAgent(TypedDict):
    """A free agent as the backend reads him."""

    espn_id: int
    nba_id: NotRequired[int | None]
    # His team's game days left in the matchup, as day indexes from the matchup's first day (in football a day
    # is a lineup week).
    game_days: list[int]
    # Our stored average under the league's scoring; None when we have none.
    value: NotRequired[float | None]
    # ESPN lists him as a free agent (not on waivers): the swap may pick him up.
    free_agent: NotRequired[bool]
    default_position: NotRequired[int | None]


class SwapAsk(TypedDict):
    """The board's side of the day's swap."""

    # The roster has a seat for a pickup without a drop.
    open_seat: bool
    # Who may be dropped (idle today, unlocked, off IR and not headed there, not protected).
    drops: list[SwapDropIn]
    # Every ESPN id on the roster.
    roster: list[int]
    # ESPN's position limits (`rosterSettings.positionLimits`, those above 0), by default position. Its keys
    # are whole numbers, as text.
    limits: dict[str, int]
    # The roster's players by default position. Its keys are whole numbers, as text.
    held: dict[str, int]
    # A pickup is worth the drop at this share of the drop's value.
    ratio: float
    # The facts behind the drops were read (`games`, `projected`); without them the board's averages stand and
    # no rest-of-season price is read.
    evidence: bool
    # A recent average on fewer games counts at the higher of itself and the projection.
    min_games: int


class SwapDropIn(TypedDict):
    """A player the swap may drop, with what stands behind his board value."""

    espn_id: int
    nba_id: NotRequired[int | None]
    name: str
    # His value on the board (the stored average).
    value: float
    # Where that value comes from (`value_source`: "rolling", "baseline", ...); None = no value.
    source: NotRequired[str | None]
    # His games in the board's window (absent: none).
    games: NotRequired[int | None]
    # His season projection on the board's scale.
    projected: NotRequired[float | None]
    default_position: NotRequired[int | None]


class StaffIn(TypedDict):
    """One of your players, whose starts use up the league's limit."""

    nba_id: int
    # His game of the fantasy day has begun: a start in it is among those used.
    begun: NotRequired[bool]


class StreamAnswer(TypedDict):
    """The free agents priced, best pickup first, and the day's swap."""

    players: list[Streamer]
    # How many the engine priced.
    priced: int
    # The day's swap, when asked; None: no swap today.
    swap: Swap | None
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class Streamer(TypedDict):
    """A free agent priced, in the list's order."""

    espn_id: int
    # Priced by the engine (false: the stored average).
    projected: bool
    # Expected points on each of his game days, in `game_days`' order.
    live_values: list[float] | None
    live_week: float | None
    live_day: float | None
    # What one pickup is expected to score, to one decimal: over the games he has left in a week's list, and
    # that day (and the next on a back-to-back) in a day's. The list is in its order.
    score: float


class Swap(TypedDict):
    """One pickup worth making today, and who makes room for him."""

    pickup: int
    # None when a seat is open.
    drop: int | None
    drop_value: float | None
    drop_basis: SwapBasis | None


class SeasonRequest(TypedDict):
    """A board's players, for their rest-of-season prices."""

    # The fantasy day: the season runs from it. (YYYY-MM-DD)
    today: str
    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # A points league's weights (empty for a category league).
    weights: dict[str, float]
    # Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out, it
    # reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]
    # A category league's categories.
    categories: NotRequired[list[Category] | None]
    # NBA ids.
    players: list[int]
    # Days to price each player on (`nights` in the answer), in order; none leaves the nights out. Left out,
    # it reads as [].
    days: NotRequired[list[str]]


class SeasonAnswer(TypedDict):
    """What each player is worth over the rest of the season."""

    # In the request's order.
    players: list[SeasonPrice]
    # How many the engine priced.
    priced: int
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class SeasonPrice(TypedDict):
    """One player's price over the rest of the season."""

    nba_id: int
    # Expected points per game over his team's nights left; None: the engine doesn't price him.
    per_game: float | None
    # With the request's `days`: his expected points on each. Left out when no days were asked or the engine
    # doesn't price him.
    nights: NotRequired[list[float | None] | None]
    # In a sport whose players take turns: what he is on each of `nights`.
    nights_as: NotRequired[list[NightAs | None] | None]


class NightAs(TypedDict):
    """What a player is on a night, in a sport whose players take turns."""

    # The kind of player whose slots he is worth it in (`sport::slots::Slots::player_kind`): of baseball's, 0
    # for the hitters' and 1 for the pitchers'.
    kind: int
    # The chance that he starts the game, for a pitcher who is there to start.
    starts: float


class MatchupRequest(TypedDict):
    """A matchup under way, and the roster moves to try on it."""

    # The matchup's first day: game days and move days count from it. (YYYY-MM-DD)
    start: str
    # The fantasy day: prices run from it. (YYYY-MM-DD)
    today: str
    # The matchup's last day, as a day index.
    last_day: int
    # The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # A points league's weights (empty for a category league).
    weights: dict[str, float]
    # Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out, it
    # reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]
    # A category league's categories.
    categories: NotRequired[list[Category] | None]
    # A category league: each side's totals so far, yours and the opponent's.
    base: NotRequired[list[SideTotals] | None]
    # The scores so far: yours, the opponent's.
    current: list[float]
    you: list[SidePlayer]
    opponent: list[SidePlayer]
    # The players the moves add, by NBA id. Left out, it reads as [].
    adds: NotRequired[list[SidePlayer]]
    # Left out, it reads as [].
    moves: NotRequired[list[WhatifMoveIn]]
    # Each side's limit on a stat, yours and the opponent's, in a league that has one: a pitching staff's
    # starts.
    limit: NotRequired[list[StatLimit] | None]
    # A category league's least of a stat, where it has one: its innings.
    minimum: NotRequired[StatMinimum | None]


class SideTotals(TypedDict):
    """A side's totals so far, as the matchup read holds them."""

    # Each category's total so far (a rate as a fraction).
    totals: dict[str, float]
    # The makes and attempts behind the rates, when the read carries them.
    raw: NotRequired[dict[str, float] | None]


class SidePlayer(TypedDict):
    """A player as the projection sees him."""

    # NBA id; None when the provider's player is unmapped (never priced, never moved).
    player_id: NotRequired[int | None]
    name: str
    # Our stored average per game under the league's scoring.
    value: float
    # The matchup days (0-based from `start`, each a week in football), today on, that his team plays.
    game_days: list[int]
    # Off IR and not injured: counts toward the projection. Left out, it reads as true.
    counts: NotRequired[bool]
    # A category league: our stored line per game (stat key -> per game), what each of his games adds when the
    # engine doesn't price them. None adds nothing. With a `limit` it says in any league how much of the
    # limited stat they use.
    line: NotRequired[dict[str, float] | None]
    # His game on the fantasy day is in progress: the share of it still to play (0 to 1). That game counts for
    # this share of it (what he has scored so far is in the score). None: it counts in full.
    tonight_left: NotRequired[float | None]


class WhatifMoveIn(TypedDict):
    """One roster move: from `day` on, `add` (one of the request's `adds`) is on the roster and `drop` is
    off it. Either may be absent.
    """

    day: int
    add: NotRequired[int | None]
    drop: NotRequired[int | None]


class StatMinimum(TypedDict):
    """The least of a stat a side has to reach in a matchup."""

    # The stat, as a player's line names it: a pitcher's outs.
    stat: str
    least: float
    # What each side has so far: yours, the opponent's.
    so_far: list[float]
    # The categories a side that ends short of it loses.
    loses: list[str]


class MatchupAnswer(TypedDict):
    """Both sides' projected finals and the chance of winning, with and without the moves."""

    you: YourFinal
    # The opponent's projected final.
    opponent: float
    win_chance: WinChance
    # In day order, as applied.
    moves: list[WhatifMove]
    # How many players (both sides and the adds) the engine priced.
    priced: int
    players: int
    # A category league's totals and records; None in a points league.
    categories: CategoryFigures | None
    # What each side is projected to use of the limited stat, when the request has a limit.
    limit: NotRequired[CategoryRow | None]
    # What each side is projected to end with of the stat it needs the least of, when the request has a
    # minimum.
    minimum: NotRequired[CategoryRow | None]
    # The engine state it was priced from.
    engine: EngineState | None
    # How long it took to work out, in milliseconds.
    ms: float


class YourFinal(TypedDict):
    """Your side's projected final, before and after the moves."""

    before: float
    after: float


class WinChance(TypedDict):
    """The chance the matchup is won; None with nothing scored or projected yet."""

    before: float | None
    after: float | None


class WhatifMove(TypedDict):
    """A move as applied: who came in and went out, the games that changed hands and what they are expected
    to score.
    """

    day: int
    add: int | None
    # The games the add counts for (0 when he does not count).
    add_games: int
    add_points: float
    drop: int | None
    # The games the drop stops counting for.
    drop_games: int
    # What those games were expected to score for you (0 when he does not count: off the projection already,
    # so dropping him takes nothing from it).
    drop_points: float


class CategoryFigures(TypedDict):
    """A category league's projected totals and records."""

    # In the request's order.
    rows: list[CategoryRow]
    # Your record against the opponent's projected totals, before and after the moves.
    before: CategoryRecord
    after: CategoryRecord


class CategoryRow(TypedDict):
    """One category's projected totals: yours before and after the moves, the opponent's."""

    key: str
    you_before: float
    you_after: float
    opponent: float


class CategoryRecord(TypedDict):
    """Categories won, lost and level."""

    wins: int
    losses: int
    ties: int


class ChanceRequest(TypedDict):
    """One NBA game: both teams' records and the scores along the way."""

    home: GameSide
    away: GameSide
    moments: NotRequired[list[ScoreMoment]]


class GameSide(TypedDict):
    """A side's record this season before the game, and last season's."""

    season: GameRecord
    last_season: NotRequired[GameRecord | None]


class GameRecord(TypedDict):
    """Games played and the points scored minus allowed over them, summed."""

    games: int
    margin: float


class ScoreMoment(TypedDict):
    """One score snapshot: the period (1-4, then overtimes), the clock as the league's feed has it
    (`PT05M12.00S`), the score, and the status (1 scheduled, 2 in play, 3 final).
    """

    period: NotRequired[int | None]
    clock: NotRequired[str | None]
    home_score: int
    away_score: int
    status: int


class ChanceAnswer(TypedDict):
    """The home side's chance of winning, before the tip and at each moment."""

    # The home side's expected margin before the tip.
    expected_margin: float
    # The home side's chance before the tip.
    pregame: float
    # The home side's chance at each moment, in the request's order; null where its clock can't be read.
    chances: list[float | None]
    # How long it took to work out, in milliseconds.
    ms: float


class LinesRequest(TypedDict):
    """Players to price over a run of nights."""

    # NBA player ids.
    players: list[int]
    # The first and last night, both included. (YYYY-MM-DD)
    start: str
    # (YYYY-MM-DD)
    end: str
    # One number per stat of a line (`pts`, `reb`, ...); with them each night carries a value, without them
    # the line itself.
    weights: NotRequired[dict[str, float] | None]
    # Left out, it reads as "projection".
    view: NotRequired[LinesView]
    # Each night also names the minutes each absent teammate's expected absence adds to his (`owed` on the
    # night) and his minutes with every regular available.
    owed: NotRequired[bool]


class LinesResponse(TypedDict):
    """What each player is expected to do on each night."""

    state: StateRef
    # In the order asked.
    players: list[PlayerLines]


class StateRef(TypedDict):
    """The state an answer was priced against."""

    version: int
    # (YYYY-MM-DD)
    as_of: str
    built_at: str
    # The stored snapshot it was built beside.
    stored_run: str | None
    basis: StateBasis
    # The morning it stands on, and whether that matched the stored snapshot.
    morning: MorningRef | None


class MorningRef(TypedDict):
    """The stored morning a state stands on."""

    # The state built as it came in.
    version: int
    # The stored morning's day (a state can be on a later one: the day turns before it is stored).
    # (YYYY-MM-DD)
    as_of: str
    # The stored snapshot it was built beside.
    stored_run: str | None
    # Every player's row the same as the stored one, built on the same day: the engine's build is the data
    # platform's. A check on the port, not a gate.
    matched: bool


class PlayerLines(TypedDict):
    """One player over the range."""

    player_id: int
    # Why he could not be estimated; when set, nothing else is.
    absent: NotRequired[str | None]
    team: str | None
    # Each of his team's game nights in the range.
    nights: list[ProjectedNight]
    window: ProjectedWindow | None


class ProjectedNight(TypedDict):
    """One of his team's games."""

    # (YYYY-MM-DD)
    date: str
    opponent: str | None
    # The injury status standing on the night, as a source states it; none when he carries no tag. From the
    # availability feed and the notes today (`out`); the other statuses arrive with the verdict reads.
    status: str | None
    # The chance he plays.
    chance: float
    # His minutes if he plays.
    minutes: float
    # His line if he plays (no weights on the request).
    line: NotRequired[StatLine | None]
    # The line weighted (weights on the request).
    value: NotRequired[float | None]
    # `chance` times `line`, or times `value`.
    expected_line: NotRequired[StatLine | None]
    expected_value: NotRequired[float | None]
    # With `owed` on the request: the minutes each teammate's expected absence adds to his that night, largest
    # first. They sum to `minutes` less `available_minutes`. A night the morning's projection does not hold
    # (one added since) owes nothing.
    owed: NotRequired[list[OwedMinutes] | None]
    # With `owed` on the request: his minutes that night were every regular of his team available.
    available_minutes: NotRequired[float | None]


class StatLine(TypedDict):
    """A line by stat name, as stored and as served."""

    pts: float
    reb: float
    ast: float
    stl: float
    blk: float
    tov: float
    fgm: float
    fga: float
    fg3m: float
    fg3a: float
    ftm: float
    fta: float


class OwedMinutes(TypedDict):
    """One teammate's share of the minutes his absence leaves to a player."""

    player_id: int
    minutes: float


class ProjectedWindow(TypedDict):
    """The range's totals."""

    # His team's games in the range.
    team_games: int
    # The games he is expected to play in it.
    games: float
    # The expected line summed, or the expected value summed.
    line: NotRequired[StatLine | None]
    value: NotRequired[float | None]


class MorningRequest(TypedDict):
    """A morning to build."""

    season: str
    # The day to price from: its games count as played once their lines are in the game log. (YYYY-MM-DD)
    as_of: str
    # The builds to answer with, each at most once. Left out, it reads as ["hand"].
    notes: NotRequired[list[NotesRead]]
    # Whether to answer with the season as the model reads it.
    reading: NotRequired[bool]
    # Whether to answer with everything the build read, to be stored beside its rows.
    inputs: NotRequired[bool]


class MorningAnswer(TypedDict):
    """A morning, built."""

    season: str
    # (YYYY-MM-DD)
    as_of: str
    # What every row's `raw.version` says: the coefficients, and the status table read.
    version: str
    coefficients: str
    read: MorningRead
    # The season as the model reads it, when asked for.
    reading: NotRequired[MorningReading | None]
    builds: MorningBuilds
    # Everything the builds read, when asked for: the engine's own document, to be stored whole and handed
    # back to a replay (`replay::saved`).
    inputs: NotRequired[Any]
    # How long reading the tables took, in milliseconds.
    read_ms: float
    # How long the build took, in milliseconds.
    build_ms: float


class MorningRead(TypedDict):
    """What the build read, whichever notes it was asked with."""

    # This season's box-score lines through the day, and the newest one's date.
    lines: int
    # (YYYY-MM-DD)
    newest_line: str | None
    # Players with a preseason projection, and the source it came from.
    projected: int
    prior: str | None
    # Players with a standing verdict that carries a chance, and the adopted status table the chances were
    # read from (none: the hand-set ones).
    statuses: int
    status_table: int | None
    # Teams with a game left from the day on.
    teams_ahead: int


class MorningReading(TypedDict):
    """The season as the model reads it on the morning, before any note: the same whichever builds are
    asked for.
    """

    # Every player the model holds, in its order: first appearance in the box scores, then the projected
    # players still waiting for a first game.
    players: list[PlayerRead]
    # Each team's regulars, the ones who played its last game first.
    regulars: dict[str, list[TeamRegular]]
    # The games each team has left from the day on, the day's own included unless it is over.
    games_left: dict[str, int]


class PlayerRead(TypedDict):
    """One player as the model reads him on the morning."""

    player_id: int
    # The team the model projects him under.
    team: str | None
    # His games this season.
    games_played: int
    # His established minutes a game: this season's, with his preseason projection counted as five games more.
    # What makes a regular, and what a teammate's absence is weighed by.
    usual_minutes: float
    # The minutes of his last games this season, five at most, oldest first.
    last_minutes: list[float]
    # His team's games he has missed in a row (0: he played its last one).
    missed_in_a_row: int
    # Projected, and yet to play this season.
    not_yet_played: bool


class TeamRegular(TypedDict):
    """One of a team's regulars: a player established at twenty minutes a game or more. He is one of the
    reading's `players`, read under this team, and says of him what that record says: the data platform
    refuses a reading where the two differ.
    """

    player_id: int
    usual_minutes: float
    missed_in_a_row: int
    not_yet_played: bool


class MorningBuilds(TypedDict):
    """The builds asked for."""

    hand: NotRequired[MorningBuild | None]
    analyst: NotRequired[MorningBuild | None]


class MorningBuild(TypedDict):
    """One build of the morning."""

    # Every projected player's row, in the order the model holds its players.
    rows: list[ProjectionRow]
    # The season notes read, how many of them are in force, and how many are the analyst's.
    notes: int
    notes_in_force: int
    analyst_notes: int
    # Players with something known about an absence, the notes' games parts laid over the feed.
    known_absences: int


class ProjectionRow(TypedDict):
    """One player's projection as his `nba.player_projections` row (less `pipeline_run_id`)."""

    player: int
    season: str
    source: str
    # (YYYY-MM-DD)
    as_of_date: str
    pts: float
    reb: float
    ast: float
    stl: float
    blk: float
    tov: float
    fgm: float
    fga: float
    fg3m: float
    fg3a: float
    ftm: float
    fta: float
    min: float
    projected_gp: int
    raw: ProjectionRaw


class ProjectionRaw(TypedDict):
    """What the row keeps in `raw`."""

    version: str
    games: float
    team: str | None
    # Per minute over the rest of the season.
    rates: StatLine
    # Per minute now, when the coefficients have it.
    near: NotRequired[StoredNear | None]
    # The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage.
    timeline: list[tuple[str, str, int, float, float, float]]
    parts: ProjectionParts
    prior: str | None


class StoredNear(TypedDict):
    """What he does per minute on the row's own day, counting half as much every `half_life_days` after it,
    where the season's rates take over.
    """

    rates: StatLine
    half_life_days: float


class ProjectionParts(TypedDict):
    """What each part of the model read, kept on the stored row for the reasons shown later."""

    games_played: int
    season_minutes: float | None
    recent_minutes: float | None
    prior_minutes: float | None
    prior_games: float | None
    missing_so_far: float | None
    missing_ahead: float | None
    slope: float | None
    streak: int
    not_yet_played: bool
    team_games_left: int
    note: NotRequired[NotePart | None]
    known: NotRequired[KnownPart | None]


class NotePart(TypedDict):
    """The season note whose role part was priced."""

    id: int
    kind: str
    minutes: float | None
    usage: float | None
    # (YYYY-MM-DD)
    until: str | None
    depends_on: int | None
    # His team's games it covers.
    games: float
    # The last day it is more likely than not still holding. (YYYY-MM-DD)
    through: str | None


class KnownPart(TypedDict):
    """What was known about his absence, and the note it was read from."""

    out_next: bool
    out_for_season: bool
    # (YYYY-MM-DD)
    return_date: str | None
    note: NotRequired[int | None]


class TryRequest(TypedDict):
    """One player, and the note to try on him."""

    season: str
    # (YYYY-MM-DD)
    as_of: str
    # Whether "as he stands" reads the analyst's notes under the ones written by hand, as the projection
    # everybody is shown does once the analyst is live.
    analyst_notes: NotRequired[bool]
    player_id: int
    # Left out: he is priced with no note at all.
    note: NotRequired[TriedNote | None]


class TriedNote(TypedDict):
    """A season note as the data platform stores it, or as the projections editor would save it."""

    # When it was saved, or would be, Eastern wall-clock time.
    written: str
    # (YYYY-MM-DD)
    review_date: str
    # Minutes a game while its role part holds.
    minutes: NotRequired[float | None]
    # His share of the offense against his usual one while it holds.
    usage: NotRequired[float | None]
    # The season is written off.
    out_for_season: NotRequired[bool]
    # The likely first game back: out until then. (YYYY-MM-DD)
    return_date: NotRequired[str | None]
    # The minutes and usage hold through this day... (YYYY-MM-DD)
    until_date: NotRequired[str | None]
    # ... or until this teammate plays again, whichever comes first.
    depends_on: NotRequired[int | None]


class TryAnswer(TypedDict):
    """One player before and after a note."""

    player_id: int
    # (YYYY-MM-DD)
    as_of: str
    # As he stands this morning. None: the model does not project him (no game this season and no preseason
    # projection).
    before: PreviewSide | None
    # With the note in the request, or with none at all.
    after: PreviewSide | None
    # How the tried note stands this morning. None: no note was tried.
    standing: NoteStanding | None
    # How long reading the tables took, in milliseconds.
    read_ms: float
    # How long the build took, in milliseconds.
    build_ms: float


class PreviewSide(TypedDict):
    """One side of a preview: the line in a game he plays, the games he is expected to play from the day on
    (unrounded), and the runs of alike games the two are averaged over.
    """

    # Per game over the rest of the season.
    line: StoredLine
    # The games he is expected to play.
    games: float
    # The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage.
    timeline: list[tuple[str, str, int, float, float, float]]


class StoredLine(TypedDict):
    """The stored line: per game when he plays, minutes included."""

    pts: float
    reb: float
    ast: float
    stl: float
    blk: float
    tov: float
    fgm: float
    fga: float
    fg3m: float
    fg3a: float
    ftm: float
    fta: float
    min: float


class NoteStanding(TypedDict):
    """How a note stands on a morning, as the editor shows it."""

    # `in_force`, `review_due` or `ended`.
    state: str
    # Its return date, or written-off season, still applies.
    games: bool
    # Its minutes and usage still apply.
    role: bool
    # Why a part, or all of it, no longer does.
    reasons: list[str]


class ScoreRequest(TypedDict):
    """A night to score, on the rows of one morning."""

    # The morning the rows were stored on. (YYYY-MM-DD)
    as_of: str
    # The night to judge them on: that day or a later one. (YYYY-MM-DD)
    game_date: str
    # What a stat is worth in points.
    weights: dict[str, float]
    players: list[ScoredPlayer]
    # Sent: the steps of every line are worked out too, which takes the morning's build seven times over.
    steps: NotRequired[StepsOf | None]


class ScoredPlayer(TypedDict):
    """One player whose team played that night: his stored row, and what he did."""

    player_id: int
    line: StoredLine
    raw: ScoredRow
    age: NotRequired[float | None]
    average: NotRequired[SeasonAverage | None]
    # His box score. Left out: he did not play.
    had: NotRequired[StoredLine | None]


class ScoredRow(TypedDict):
    """The parts of a row's `raw` that price a day, and what it says of the morning he was priced on. A
    stored row holds more, and older ones less: only the first three are always there.
    """

    version: str
    rates: StatLine
    # The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage.
    timeline: list[tuple[str, str, int, float, float, float]]
    near: NotRequired[StoredNear | None]
    parts: NotRequired[ScoredParts]


class ScoredParts(TypedDict):
    """How he stood that morning, from the row's `parts`."""

    # His games this season.
    games_played: NotRequired[int | None]
    # His team's games he had missed in a row.
    streak: NotRequired[int | None]


class SeasonAverage(TypedDict):
    """His average so far this season, as of that morning."""

    games: int
    line: StoredLine


class StepsOf(TypedDict):
    """Which season's tables a morning is put together from when its inputs were not saved."""

    season: str


class ScoreAnswer(TypedDict):
    """How the morning's projections did on the night."""

    # (YYYY-MM-DD)
    as_of: str
    # (YYYY-MM-DD)
    game_date: str
    # What the rows were built with (`raw.version`): one, unless a morning was stored in parts.
    versions: list[str]
    players: int
    played: int
    score: NightScore
    # What the lists of a line hold, in order.
    figures: list[str]
    # Null when they were not asked for, or could not be worked out (`no_steps` says why).
    steps: NightSteps | None
    no_steps: str | None
    # Every player sent, in the request's order.
    nights: list[ScoredNight]


class NightScore(TypedDict):
    """A night's score."""

    points: Misses
    minutes: Misses
    # The line at the minutes he turned out to play: what it misses by per minute.
    points_at_his_minutes: Misses
    stats: dict[str, Misses]
    against_average: dict[str, AgainstAverage]
    chance: ChanceTotals
    chance_bins: list[ChanceBin]
    groups: list[ScoreGroup]


class Misses(TypedDict):
    """A measure summed over the lines it was read on: what was said, what happened, the size of each miss
    and its square.
    """

    n: int
    said: float
    had: float
    off: float
    squared: float


class AgainstAverage(TypedDict):
    """The line and his season's average, over the same players."""

    said: Misses
    average: Misses


class ChanceTotals(TypedDict):
    """The chance to play summed: what was said, how many played, and the squared gaps."""

    n: int
    said: float
    played: int
    squared: float


# The chances said from `from` up to the next bin's.
ChanceBin = TypedDict("ChanceBin", {
    "from": "float",
    "n": "int",
    "said": "float",
    "played": "int",
    "squared": "float",
})


class ScoreGroup(TypedDict):
    """The players alike in one way, and how the engine did on them."""

    # `minutes` (said), `age`, `games` (played this season) or `missed` (in a row, that morning).
    by: str
    key: str
    points: Misses
    minutes: Misses
    chance: ChanceTotals


class NightSteps(TypedDict):
    """The night's lines after each step, summed over the players who played, a list of `figures` a step.
    Where the last step ends is today's model on that morning: what was said that day can differ.
    """

    steps: list[LineStep]
    said: list[list[float]]
    # The squares of the misses left after it.
    squared: list[list[float]]


class ScoredNight(TypedDict):
    """One player's night, for the list of what was said and what happened."""

    player_id: int
    chance: float
    minutes: float
    points: float
    # Null: he did not play.
    had_minutes: float | None
    had_points: float | None
    # The whole line, and what he did, in the order of the answer's `figures`.
    line: list[float]
    had: list[float] | None
    # The line after each of the answer's `steps`. Null: not asked for, or the morning has none for him.
    steps: list[list[float]] | None


class StandingRequest(TypedDict):
    """How some season notes stand on a morning. The data platform stores the notes and sends the ones it
    asks about; when each player last played is read here.
    """

    season: str
    # The morning they are read on: a game of that day counts as played once it is over. (YYYY-MM-DD)
    as_of: str
    notes: list[AskedNote]


class AskedNote(TypedDict):
    """A stored note to be told how it stands."""

    player_id: int
    note: TriedNote


class StandingAnswer(TypedDict):
    """How the notes asked about stand, in the order they were asked about."""

    # (YYYY-MM-DD)
    as_of: str
    standings: list[NoteStanding]


class StatusFitRequest(TypedDict):
    """The samples of the last weeks to fit the chance behind each injury status on."""

    samples: list[StatusSample]


class StatusSample(TypedDict):
    """One player on one game date: the status he had that morning, and whether he played."""

    player_id: int
    # (YYYY-MM-DD)
    game_date: str
    status: str
    played: bool


class StatusFit(TypedDict):
    """The chance behind each status, by role (`regular` and `other`), and how it did against the hand-set
    ones.
    """

    # Role, then status, to the chance he plays. A status that too few had is not in it.
    chances: dict[str, dict[str, float]]
    # Role, then every status seen.
    samples: dict[str, dict[str, StatusSeen]]
    # The players it was scored on, and both scores on them: how far off the hand-set chances were, and these.
    # None: there was nobody to score it on.
    test_players: int
    brier_fixed: float | None
    brier_fitted: float | None
    # It beat the hand-set chances, and there is a number in it: mornings may price on it.
    adopted: bool


class StatusSeen(TypedDict):
    """How many players had a status, and how many of them played."""

    players: int
    played: int


class RefitRequest(TypedDict):
    """What a refit is asked with (`POST /v1/refit`): the facts of the seasons are in the tables."""

    # The seasons to fit on (`2023-24`), two or more.
    seasons: list[str]
    # What each stat is worth in points: the scoreboard's points are counted in them. The fit itself counts
    # every stat alike.
    weights: dict[str, float]
    # The preseason projection's own coefficients: a past season's is made again on them.
    preseason: CoefficientsDoc


class CoefficientsDoc(TypedDict):
    """Everything fitted or chosen, as the data platform's coefficients file names it."""

    version: str
    # Bucket (`exp1`..`exp3`, `age22`..`age37`) -> a factor per stat and the minutes delta under `MPG`.
    # Anything else a step carries (the fit's sample size) is not read.
    curve: dict[str, dict[str, float]]
    gp_beta: list[float]
    weights: list[float]
    reg_minutes: float
    reg_games: float
    gp_mean: float
    gp_shrink: float
    espn_weight: float
    rookie_gp_mean: float


class Refit(TypedDict):
    """The model's numbers fitted again, and how they did on seasons they had not seen."""

    # The coefficients this build of the engine carries. The version is worth something only as long as the
    # engine still carries these.
    base: str
    # The coefficients that were live, which it started from and was held to.
    held_to: str
    # The coefficients it comes to, whole: the engine's own document, to be stored as it is.
    weights: Any
    # Every number that moved, the furthest first.
    moved: list[MovedNumber]
    seasons: list[str]
    # The nights priced on their own morning, and the lines of players who played on them.
    nights: int
    lines: int
    verdict: IdeaVerdict
    # Whether it may go live: better at something, and worse at nothing and for no group of players by more
    # than 0.2%.
    passes: bool
    # Each season on the numbers the other seasons ask for, held to the live ones.
    board: list[BoardMark]
    groups: list[GroupMark]


class MovedNumber(TypedDict):
    """One number of the model that a refit moved."""

    # Where it sits in the coefficients: `minutes.half_life`.
    name: str
    # In the coefficients it was held to.
    was: float
    # In the ones it comes to.
    now: float
    # How far that is, in steps: 1 is as far as the number could reasonably have been off by.
    steps: float


class BoardMark(TypedDict):
    """One line of the board: an idea held to the model it was tried on."""

    when: BoardWhen
    figure: BoardFigure
    # How the base and the idea read.
    base: float
    idea: float
    # How much better the idea reads, as a share of the base: below 0 is worse.
    gain: float
    # How far luck alone moves that share: one standard error.
    noise: float
    # The seasons it is better in.
    better: int
    # The seasons it is worse in. In one where it changes nothing it is neither.
    worse: int
    # How many seasons both were scored on.
    seasons: int
    reads: BoardReads


class GroupMark(TypedDict):
    """The morning's points again, for the players alike in one way (`scorecard::Group`)."""

    by: str
    key: str
    # How the base and the idea read.
    base: float
    idea: float
    # How much better the idea reads, as a share of the base: below 0 is worse.
    gain: float
    # How far luck alone moves that share: one standard error.
    noise: float
    # The seasons it is better in.
    better: int
    # The seasons it is worse in. In one where it changes nothing it is neither.
    worse: int
    # How many seasons both were scored on.
    seasons: int
    reads: BoardReads


class TrialRequest(TypedDict):
    """What a trial is asked with (`POST /v1/refit/trial`): the facts of the nights are in the tables."""

    # The refit's number in `nba.model_versions`.
    version: int
    # The season of the nights (`2026-27`).
    season: str
    # The nights since it was made that are over. One whose morning was not saved is passed over.
    nights: list[str]
    # What each stat is worth in points: the points are counted in them.
    weights: dict[str, float]


class Trial(TypedDict):
    """How a refit did beside the numbers in force."""

    # The refit's coefficients, as the engine names them once they are in force.
    version: str
    # The coefficients in force, which it was held to.
    held_to: str
    # The nights both were scored on, and how many it takes.
    nights: list[str]
    takes: int
    # The lines of players who played on them.
    lines: int
    # Points, minutes and the chance to play, each priced that morning. Empty after one night, which says
    # nothing of how far luck moves them.
    board: list[BoardMark]
    outcome: TrialOutcome


class RerunRequest(TypedDict):
    """Why the engine is asked to price again. gofer's event bus sends the events it is for, and a durable
    flow says only that it asks. Every call is answered alike (a new stored morning is built and
    compared, anything else reruns on the day as it stands), so what is sent is only counted and named
    in the log.
    """

    # Whose prices: each sport has its own tables and its own state. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    trigger: NotRequired[str | None]
    events: NotRequired[list[RerunEvent]]


class RerunEvent(TypedDict):
    """An event a rerun is for, by its kind."""

    kind: NotRequired[str | None]


class RerunAnswer(TypedDict):
    """What came of asking the engine to price again."""

    # Whether the engine has new prices to answer from. gofer has the night's kept when it does.
    new_prices: bool
    # Why nothing was done: the engine is off.
    skipped: NotRequired[str | None]
    refreshed: NotRequired[Refreshed | None]
    # The state the engine answers from now.
    state: NotRequired[StateRef | None]
    # How many events were sent.
    events: int
    ms: NotRequired[float | None]


class RefreshedMorning(TypedDict):
    """A newly stored morning, built beside it and compared (`matched` false when the day had already
    turned past it: nothing to compare).
    """

    outcome: Literal["morning"]
    matched: bool


class RefreshedRerun(TypedDict):
    """Rebuilt from what the tables hold now: `players` rows moved, `teams` had nights or opponents change,
    or the day turned (`as_of`).
    """

    outcome: Literal["rerun"]
    players: int
    teams: list[str]
    # (YYYY-MM-DD)
    as_of: str


class RefreshedUnchanged(TypedDict):
    """Rebuilt, and nothing moved: no new state."""

    outcome: Literal["unchanged"]


class RefreshedReplaced(TypedDict):
    """The stored snapshot was being replaced while it was read: nothing built (ask again)."""

    outcome: Literal["replaced"]


class RefreshedNoSnapshot(TypedDict):
    """No snapshot stored yet, so nothing to build on."""

    outcome: Literal["no_snapshot"]


class ExperimentsRequest(TypedDict):
    """Nothing to say: the whole list is the answer."""


class ExperimentsAnswer(TypedDict):
    """Every idea and every run."""

    # The coefficients this build prices on.
    model: str
    # In the order of the file.
    ideas: list[ListedIdea]
    earlier: list[EarlierIdea]


class ListedIdea(TypedDict):
    """One idea as the route tells it."""

    id: str
    name: str
    # What a live part is called inside its step, the step, and the piece of the coefficients' version that
    # changed when it was adopted (`near` for `near-2026-12-20`).
    short: str | None
    why: str
    kind: IdeaKind
    step: LineStep | None
    part: str | None
    # (YYYY-MM-DD)
    since: str | None
    aim: IdeaAim
    needs: str | None
    # The sets of values a run tries.
    variants: int
    # The newest first.
    runs: list[IdeaRun]


class IdeaRun(TypedDict):
    """One run of an idea."""

    idea: str
    # (YYYY-MM-DD)
    on: str
    # The coefficients it was held to.
    model: str
    seasons: list[str]
    # The nights priced on their own morning, and the lines of players who played on them.
    nights: int
    lines: int
    # The sets of values it was tried with.
    variants: int
    # The best of them over every season: what would go live.
    values: dict[str, float]
    # The seasons whose values, picked on all the others, were those too.
    agreed: int
    verdict: IdeaVerdict
    # Each season on the values the other seasons picked.
    board: list[BoardMark]
    groups: list[GroupMark]


class EarlierIdea(TypedDict):
    """An idea measured before the scoreboard: a correction to the next game's line, sized on the seasons
    before the one it was scored on.
    """

    group: str
    name: str
    # How much smaller the typical miss was with it, as a share, and the range luck leaves.
    gain: float
    low: float
    high: float


class PreseasonRequest(TypedDict):
    """The whole question: the season ahead by the year it starts in, and every fact the model reads. The
    order of `history` is kept: players as they first appear, each one's seasons as sent.
    """

    target: int
    coefficients: CoefficientsDoc
    history: list[HistoryRow]
    espn: list[EspnLine]
    adjustments: list[Adjustment]
    # Who is in the league now. A retired player keeps his history and gets no projection.
    roster: list[int]


class HistoryRow(TypedDict):
    """One regular season's totals for a player (`nba.player_history`), as sent."""

    player_id: int
    # The year the season starts in.
    season: int
    gp: int
    minutes: float
    # The line's stats plus `dd2` and `td3`; one left out is 0.
    totals: dict[str, float]
    age: NotRequired[float | None]
    # The year he entered the league.
    from_year: NotRequired[int | None]


class EspnLine(TypedDict):
    """ESPN's projection for the target season, per game."""

    player_id: int
    # The twelve stats of a stored line; one left out is 0.
    per_game: dict[str, float]
    minutes: NotRequired[float | None]
    games: NotRequired[float | None]


class Adjustment(TypedDict):
    """A curated change, already resolved to numbers by the caller."""

    player_id: int
    # The stored row's id; none for a change being tried.
    id: NotRequired[int | None]
    minutes: NotRequired[float | None]
    games: NotRequired[float | None]
    # The games his team plays on or after his return date, when one is set.
    games_available: NotRequired[float | None]
    usage: NotRequired[float | None]
    # Multipliers on single stats of the line. Left out, it reads as {}.
    rates: NotRequired[dict[str, float]]


class PreseasonAnswer(TypedDict):
    """The whole answer. `players` and `skipped` are, between them, the roster asked about, each player
    once: a caller can tell a whole answer from a part of one without the model.
    """

    target: int
    # The coefficients' version: every stored row carries it.
    version: str
    players: list[PreseasonPlayer]
    skipped: list[int]
    # How long it took to work out, in milliseconds.
    ms: float


class PreseasonPlayer(TypedDict):
    """One player of the answer: his three stages, and what the published one was built from."""

    player_id: int
    statistical: PreseasonLine | None
    blended: PreseasonLine
    final: PreseasonLine
    age: float | None
    seasons: list[int] | None
    espn_weight: float | None
    adjustment_id: int | None


class PreseasonLine(TypedDict):
    """A stage as it is answered: the figures unrounded, the line's stats under their names."""

    minutes: float
    games: float
    # Each stat a game, by its name.
    per_game: dict[str, float]
    # Double-doubles a game.
    dd_rate: float
    # Triple-doubles a game.
    td_rate: float


class WeekRequest(TypedDict):
    """One team's week: its facts and the what-ifs asked of them."""

    # Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null}, "live":
    # null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
    facts: NotRequired[WeekFacts]
    # Left out, it reads as {"view_day": null, "mode": "espn", "staged": {}, "dropping": [], "incoming": [],
    # "held": []}.
    ask: NotRequired[WeekAsk]
    # Also lay the week out for the terminal.
    terminal: NotRequired[TerminalAsk | None]
    # The market's free agents for the week: with `market`, the terminal's layout names them among its players
    # (`marketReady`), for an `add` to name. Left out, it reads as [].
    pool: NotRequired[list[MarketFreeAgent]]
    market: NotRequired[bool]


class WeekFacts(TypedDict):
    """Everything the week reads: the matchup's days, tonight's live overlay (or the plain matchup when
    live could not answer), ESPN's board for today and for each later day, and our verdicts.
    """

    # The sport the league plays; basketball when it isn't said. Read for a week with no board: a board says
    # its own. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # `GET /matchups/week/{team}`: every day of the period for both sides. Left out, it reads as
    # {"matchup_period": 0, "days": [], "final": null}.
    week: NotRequired[WeeklyMatchup]
    # `GET /matchups/live/{team}`: both rosters with tonight's box scores and the official score.
    live: NotRequired[Matchup | None]
    # `GET /matchups/current/{team}`: the same rosters without the live overlay, read only when live failed.
    matchup: NotRequired[Matchup | None]
    # ESPN's board for each day by day index (`GET /teams/{team}/lineup`, today's and the later days'); None
    # for a day not read. Omitted (Yahoo, the demo): today's roster stands for every day.
    boards: NotRequired[list[LineupState | None] | None]
    # The day index of ESPN's today, when it falls in this week: its board anchors the lineup (slots,
    # eligibility). Without it, the first day read does.
    today_day: NotRequired[int | None]
    # Our availability verdicts on both rosters over the days left. Left out, it reads as [].
    verdicts: NotRequired[list[Verdict]]


class WeeklyMatchup(TypedDict):
    """Every day of the matchup period, for both sides."""

    matchup_period: NotRequired[int]
    # Left out, it reads as [].
    days: NotRequired[list[DailyMatchup]]
    # How a finished week ended: its names, scores and categories, with no live or current matchup.
    final: NotRequired[WeekFinal | None]


class DailyMatchup(TypedDict):
    """One day of the matchup, for both sides."""

    # YYYY-MM-DD
    date: NotRequired[str]
    # "past", "today" or "future".
    day_type: NotRequired[str]
    # "Mon"
    day_of_week: NotRequired[str]
    day_index: NotRequired[int]
    # Left out, it reads as {"team_name": "", "total_fpts": null, "roster": [], "roster_source": null}.
    your_team: NotRequired[DailyTeam]
    # Left out, it reads as {"team_name": "", "total_fpts": null, "roster": [], "roster_source": null}.
    opponent_team: NotRequired[DailyTeam]


class DailyTeam(TypedDict):
    """One side's day."""

    team_name: NotRequired[str]
    total_fpts: NotRequired[float | None]
    # Left out, it reads as [].
    roster: NotRequired[list[DayEntry]]
    # "snapshot", "provider_history" or "current".
    roster_source: NotRequired[str | None]


class DayEntry(TypedDict):
    """One player on one side's day: a finished day's box score (`had_game`) or a later day's schedule
    (`has_game`). Both kinds share this one shape; `had_game` tells them apart.
    """

    player_id: NotRequired[int]
    # The id our own tables know him by: his NBA id, or in football his ESPN one.
    nba_player_id: NotRequired[int | None]
    name: NotRequired[str]
    team: NotRequired[str]
    position: NotRequired[str]
    # Set on a finished day's entry only.
    had_game: NotRequired[bool | None]
    lineup_slot_id: NotRequired[int | None]
    injury_status: NotRequired[str | None]
    fpts: NotRequired[float | None]
    pts: NotRequired[float | None]
    reb: NotRequired[float | None]
    ast: NotRequired[float | None]
    stl: NotRequired[float | None]
    blk: NotRequired[float | None]
    tov: NotRequired[float | None]
    min: NotRequired[float | None]
    fgm: NotRequired[float | None]
    fga: NotRequired[float | None]
    fg3m: NotRequired[float | None]
    fg3a: NotRequired[float | None]
    ftm: NotRequired[float | None]
    fta: NotRequired[float | None]
    # His box score in a sport other than basketball: "pass_yds", "rush_td".
    stats: NotRequired[dict[str, float]]
    # Set on a later day's entry only.
    has_game: NotRequired[bool | None]
    opponent: NotRequired[str | None]
    game_time_et: NotRequired[str | None]
    # YYYY-MM-DD: the date his game is on, where a day covers more than one. None: the day's own.
    game_date: NotRequired[str | None]
    # What the day holds for him in a slot for each kind of player, from an asker whose players no model
    # knows: the sample week's. Empty: the sport's model is asked.
    holds: NotRequired[list[DayHeld]]


class DayHeld(TypedDict):
    """What a day holds for a player in a slot for one kind of player."""

    # The kind of player the slot is for, by its place among his sport's: 0 a hitter, 1 a pitcher.
    kind: NotRequired[int]
    # What a game of his is worth there, and how many he is expected to play.
    value: NotRequired[float]
    chance: NotRequired[float]
    # The chance that he starts, for a pitcher.
    starts: NotRequired[float]


class WeekFinal(TypedDict):
    """A finished week's result."""

    your_team_name: NotRequired[str]
    opponent_team_name: NotRequired[str]
    your_score: NotRequired[float]
    opponent_score: NotRequired[float]
    # "points" or "categories".
    scoring_format: NotRequired[str]
    category_comparison: NotRequired[CategoryComparison | None]


class CategoryComparison(TypedDict):
    """The matchup's categories, side against side."""

    # Left out, it reads as [].
    items: NotRequired[list[CategoryItem]]


class CategoryItem(TypedDict):
    """One category, side against side."""

    key: NotRequired[str]
    label: NotRequired[str]
    you: NotRequired[float]
    opp: NotRequired[float]
    higher_is_better: NotRequired[bool]
    is_rate: NotRequired[bool]


class Matchup(TypedDict):
    """`/matchups/live` or `/matchups/current`: both rosters, live's rows carrying tonight's box score."""

    # Left out, it reads as {"team_name": "", "current_score": null, "roster": []}.
    your_team: NotRequired[MatchupTeam]
    # Left out, it reads as {"team_name": "", "current_score": null, "roster": []}.
    opponent_team: NotRequired[MatchupTeam]
    # Live only: the one day its box scores are from, or in football any date of their week.
    game_date: NotRequired[str | None]
    scoring_format: NotRequired[str | None]
    category_comparison: NotRequired[CategoryComparison | None]
    # The most of a stat a side may use in it, and the least of one it has to reach: a baseball league's
    # starts and innings. None where the league has none.
    limit: NotRequired[MatchupLimit | None]
    minimum: NotRequired[MatchupMinimum | None]


class MatchupTeam(TypedDict):
    """One side of the matchup."""

    team_name: NotRequired[str]
    current_score: NotRequired[float | None]
    # Left out, it reads as [].
    roster: NotRequired[list[MatchupPlayer]]
    # A category league: its totals so far.
    categories: NotRequired[SideTotals | None]


class MatchupPlayer(TypedDict):
    """A player on a side's roster."""

    player_id: NotRequired[int]
    nba_player_id: NotRequired[int | None]
    name: NotRequired[str]
    team: NotRequired[str]
    position: NotRequired[str]
    lineup_slot: NotRequired[str | None]
    avg_points: NotRequired[float | None]
    injury_status: NotRequired[str | None]
    live: NotRequired[LiveStats | None]


class LiveStats(TypedDict):
    """A player's box score tonight."""

    live_fpts: NotRequired[float]
    live_pts: NotRequired[float]
    live_reb: NotRequired[float]
    live_ast: NotRequired[float]
    live_stl: NotRequired[float]
    live_blk: NotRequired[float]
    live_tov: NotRequired[float]
    live_min: NotRequired[float]
    live_fgm: NotRequired[float]
    live_fga: NotRequired[float]
    live_fg3m: NotRequired[float]
    live_fg3a: NotRequired[float | None]
    live_ftm: NotRequired[float]
    live_fta: NotRequired[float]
    # His box score in a sport other than basketball, as `DayEntry` has it.
    stats: NotRequired[dict[str, float]]
    # 1 scheduled, 2 in progress, 3 final.
    game_status: NotRequired[int]
    period: NotRequired[int | None]
    game_clock: NotRequired[str | None]
    # On the court when his game was last read.
    on_court: NotRequired[bool]


class MatchupLimit(TypedDict):
    """The most of a stat each side may use in the matchup (`limits::Limit`)."""

    stat: NotRequired[str]
    label: NotRequired[str]
    most: NotRequired[float]
    # Left out, it reads as {"before": 0.0, "today": 0.0}.
    you: NotRequired[StatUse]
    # Left out, it reads as {"before": 0.0, "today": 0.0}.
    opponent: NotRequired[StatUse]


class StatUse(TypedDict):
    """What a side has used of a stat its league limits."""

    # On the matchup's days before today.
    before: NotRequired[float]
    today: NotRequired[float]


class MatchupMinimum(TypedDict):
    """The least of a stat each side has to reach in the matchup (`limits::Minimum`)."""

    stat: NotRequired[str]
    label: NotRequired[str]
    least: NotRequired[float]
    # What each side has so far.
    you: NotRequired[float]
    opponent: NotRequired[float]
    # The categories a side that ends short of it loses. Left out, it reads as [].
    loses: NotRequired[list[str]]


class LineupState(TypedDict):
    """ESPN's lineup for one day."""

    # The sport whose slot ids it is in; basketball when it isn't said. Left out, it reads as "nba".
    sport: NotRequired[Sport]
    # The ESPN day this board is for.
    nba_date: NotRequired[str | None]
    scoring_period_id: NotRequired[int | None]
    # The first tip on the whole slate that day ("19:00", Eastern).
    first_game_time_et: NotRequired[str | None]
    # YYYY-MM-DD: the date that tip is on, where a day covers more than one. None: the board's own.
    first_game_date: NotRequired[str | None]
    # Whether ESPN takes changes for this team now, and why it doesn't.
    can_write: NotRequired[bool]
    write_blocked_reason: NotRequired[str | None]
    # Id-keyed ("11": 3). Left out, it reads as {}.
    slot_counts: NotRequired[dict[str, int]]
    # Ordered rows for rendering. Left out, it reads as [].
    slots: NotRequired[list[LineupSlotDef]]
    # Left out, it reads as [].
    players: NotRequired[list[LineupPlayer]]
    # ESPN's version of the board's seating: a write made on it names it, and ESPN refuses one made on a board
    # that moved since. Absent from the desk's sample and from boards made in tests.
    roster_version: NotRequired[str | None]


class LineupSlotDef(TypedDict):
    """One kind of lineup slot, and how many there are."""

    slot_id: NotRequired[int]
    slot: NotRequired[str]
    count: NotRequired[int]


class LineupPlayer(TypedDict):
    """A player on the board, and the slot he is in."""

    player_id: NotRequired[int]
    nba_player_id: NotRequired[int | None]
    name: NotRequired[str]
    team: NotRequired[str]
    lineup_slot_id: NotRequired[int]
    # Left out, it reads as [].
    eligible_slot_ids: NotRequired[list[int]]
    injured: NotRequired[bool]
    injury_status: NotRequired[str | None]
    has_game_today: NotRequired[bool]
    opponent: NotRequired[str | None]
    game_time_et: NotRequired[str | None]
    # YYYY-MM-DD: the date his game is on, where a day covers more than one. None: the board's own.
    game_date: NotRequired[str | None]
    game_started: NotRequired[bool]
    # He can't be moved: his game has started, or ESPN locked him.
    locked: NotRequired[bool]
    avg_points: NotRequired[float]
    live_season: NotRequired[float | None]
    live_night: NotRequired[float | None]


class Verdict(TypedDict):
    """Our verdict on one player's game (`schemas/availability.py`)."""

    nba_player_id: NotRequired[int]
    # YYYY-MM-DD: the game's own date, or the lineup day it falls in.
    game_date: NotRequired[str]
    # out, doubtful, questionable, day_to_day, probable or available.
    verdict: NotRequired[str]
    decided_by: NotRequired[str | None]
    reason: NotRequired[str | None]
    expected_return: NotRequired[str | None]
    # ISO instant.
    changed_at: NotRequired[str | None]


class WeekAsk(TypedDict):
    """The desk's what-ifs, kept apart from the facts so a caller holding the facts can ask again with new
    ones. All empty: the week as ESPN holds it.
    """

    # The day the roster column describes; default: today (the last day once the period is over).
    view_day: NotRequired[int | None]
    # Left out, it reads as "espn".
    mode: NotRequired[LineupMode]
    # Each day's staged moves (day index -> player id -> slot id), on that day's board as it stands once the
    # staged drops have gone. Its keys are whole numbers, as text. Left out, it reads as {}.
    staged: NotRequired[dict[str, dict[str, int]]]
    # Players staged to drop, each gone from his day on. Left out, it reads as [].
    dropping: NotRequired[list[StagedDrop]]
    # A previewed add, or a stream lane's chain of them (every stretch replaces the same player). Left out, it
    # reads as [].
    incoming: NotRequired[list[PreviewedAdd]]
    # Days autoslot planned whole. Left out, it reads as [].
    held: NotRequired[list[int]]


# A player staged to drop, gone from `from` (a day index) on.
StagedDrop = TypedDict("StagedDrop", {
    "id": "int",
    "from": "int",
})


# A free agent previewed in place of a rostered player (one stretch of a stream lane's chain).
PreviewedAdd = TypedDict("PreviewedAdd", {
    "player": "SourcePlayerIn",
    # The rostered player he would replace.
    "replaces": "int",
    # The first day the swap applies (a pickup scheduled ahead); None: an add made now.
    "from": "NotRequired[int | None]",
    # The day he leaves again (exclusive), for one stretch of a lane; None: he stays.
    "until": "NotRequired[int | None]",
    # Left out, it reads as "best".
    "takes": "NotRequired[PreviewedSeat]",
})


class SourcePlayerIn(TypedDict):
    """One player over the week."""

    # The provider's id (ESPN's).
    id: int
    name: str
    team: str
    nbaId: NotRequired[int | None]
    # Projected points per game.
    avg: float
    # His price on each day index where the engine has one (off that day's board); a day without one reads
    # `avg`.
    dayAvg: NotRequired[list[float | None] | None]
    # His rest-of-season price, when priced.
    season: NotRequired[float | None]
    injury: NotRequired[str | None]
    # Active slot ids he may fill (used when there is no board).
    eligible: list[int]
    # One entry per day index; None = no game.
    games: list[DayGameIn | None]


class DayGameIn(TypedDict):
    """A player's game on one day."""

    # "@ LAL" / "vs HOU", when known.
    opp: NotRequired[str | None]
    # "19:30" ET, when known.
    time: NotRequired[str | None]
    # YYYY-MM-DD: the date it is on, where a lineup day covers more than one. None: the day's own.
    date: NotRequired[str | None]
    status: GameStatus
    # Final or in-progress fantasy points; None before tip.
    fpts: NotRequired[float | None]
    # In progress: "Q3 4:12".
    clock: NotRequired[str | None]
    # In progress: he is on the court, as of the last read of his game. Left out when he isn't.
    onCourt: NotRequired[bool]
    # Share of the game still to play: 1 before tip, 0 at the final.
    remaining: float
    # Ruled out for this game: our verdict when we hold one, else ESPN's status.
    out: bool
    line: NotRequired[BoxScoreIn | None]
    # A category league, a game that isn't over: what he is expected to record in all of it
    # (`week::expected`).
    expected: NotRequired[BoxScoreIn | None]
    # The chance that he starts it, for a pitcher in line to.
    starts: NotRequired[float | None]
    # His team plays, and he isn't expected to: a starting pitcher between two turns.
    rests: NotRequired[bool]
    ruling: NotRequired[RulingIn | None]


class BoxScoreIn(TypedDict):
    """One game's box score (final or so far). The columns are basketball's: in any other sport they are 0
    and the score is in `stats`.
    """

    min: NotRequired[float | None]
    pts: float
    reb: float
    ast: float
    stl: float
    blk: float
    tov: float
    fgm: float
    fga: float
    ftm: float
    fta: float
    fg3m: float
    # By the sport's stat keys: "pass_yds", "rush_td". Basketball's has only what a category league scores
    # that has no column: the threes tried ("fg3a") behind its 3P%.
    stats: NotRequired[dict[str, float]]


class RulingIn(TypedDict):
    """Our verdict on a player's game, with what decided it."""

    verdict: str
    decidedBy: NotRequired[str | None]
    reason: NotRequired[str | None]
    expectedReturn: NotRequired[str | None]
    changedAt: NotRequired[str | None]


class TerminalAsk(TypedDict):
    """Who the layout is for: the team as our app names it, and the reader's time zone."""

    team_id: NotRequired[int]
    team_name: NotRequired[str]
    # IANA zone ("America/Chicago"); ET when missing or unknown.
    tz: NotRequired[str | None]


class MarketFreeAgent(TypedDict):
    """A free agent as the backend's search gives him (`StreamerPlayerResp`)."""

    player_id: NotRequired[int]
    nba_player_id: NotRequired[int | None]
    name: NotRequired[str]
    team: NotRequired[str]
    # Left out, it reads as [].
    valid_positions: NotRequired[list[str]]
    injury_status: NotRequired[str | None]
    # "free_agent" or "waivers".
    acquisition_status: NotRequired[str | None]
    avg_points_last_n: NotRequired[float | None]
    avg_points_season: NotRequired[float]
    # The days left in the period he plays, by day index. Left out, it reads as [].
    game_days: NotRequired[list[int]]
    # His expected points on each of `game_days`, where the engine prices him.
    live_values: NotRequired[list[float] | None]
    games_remaining: NotRequired[int]
    # What each of `game_days` holds for him, where the asker knows it better than the sport's model does.
    holds: NotRequired[list[list[DayHeld]]]


class WeekAnswer(TypedDict):
    """The matchup's week, worked out."""

    source: WeekSource
    grid: WeekGrid
    terminal: NotRequired[TeamWeek | None]
    # How long it took to work out, in milliseconds.
    ms: float


class WeekSource(TypedDict):
    """The week's players and days: who is on each roster each day, and each player's game each day."""

    # The sport whose slot ids it is in; left out when it is basketball's.
    sport: NotRequired[Sport]
    period: int
    days: list[WeekDay]
    todayIndex: int | None
    you: SourceSide
    opp: SourceSide
    # Your roster as it stands now.
    mine: list[SourcePlayer]
    # The opponent's roster as it stands now.
    opponents: list[SourceOpponent]
    # The API's totals for finished days.
    pastTotals: DailyPointsPerSide
    # Each finished day's lineup as it stood, per side, when on record.
    pastLineups: DailyLineupsPerSide
    # Players on a finished day's lineup who have left the roster since.
    gone: GonePlayers
    # Players on a later day's ESPN roster who aren't on today's.
    arriving: list[SourcePlayer]
    # Who is on the roster each day as ESPN holds it (None: a day played or not read). Omitted: today's roster
    # stands for every day.
    onRoster: list[list[int] | None] | None
    # Active lineup spots, for teams with no board.
    activeSlotCount: int
    # "points" or "categories".
    format: str
    categories: list[MatchupCategory]
    weekCategories: list[WeekCategory] | None


class WeekDay(TypedDict):
    """One day of the week."""

    index: int
    # YYYY-MM-DD
    date: str
    # "Tue"
    dow: str
    kind: DayKind


class SourceSide(TypedDict):
    """A side's name and its score so far."""

    name: str
    current: float | None


class SourcePlayer(TypedDict):
    """One player over the week."""

    # The provider's id (ESPN's).
    id: int
    name: str
    team: str
    nbaId: int | None
    # Projected points per game.
    avg: float
    # His price on each day index where the engine has one (off that day's board); a day without one reads
    # `avg`.
    dayAvg: NotRequired[list[float | None] | None]
    # His rest-of-season price, when priced.
    season: float | None
    injury: str | None
    # Active slot ids he may fill (used when there is no board).
    eligible: list[int]
    # One entry per day index; None = no game.
    games: list[DayGame | None]


class DayGame(TypedDict):
    """A player's game on one day."""

    # "@ LAL" / "vs HOU", when known.
    opp: str | None
    # "19:30" ET, when known.
    time: str | None
    # YYYY-MM-DD: the date it is on, where a lineup day covers more than one. None: the day's own.
    date: NotRequired[str | None]
    status: GameStatus
    # Final or in-progress fantasy points; None before tip.
    fpts: float | None
    # In progress: "Q3 4:12".
    clock: str | None
    # In progress: he is on the court, as of the last read of his game. Left out when he isn't.
    onCourt: NotRequired[bool]
    # Share of the game still to play: 1 before tip, 0 at the final.
    remaining: float
    # Ruled out for this game: our verdict when we hold one, else ESPN's status.
    out: bool
    line: NotRequired[BoxScore | None]
    # A category league, a game that isn't over: what he is expected to record in all of it
    # (`week::expected`).
    expected: NotRequired[BoxScore | None]
    # The chance that he starts it, for a pitcher in line to.
    starts: NotRequired[float | None]
    # His team plays, and he isn't expected to: a starting pitcher between two turns.
    rests: NotRequired[bool]
    ruling: NotRequired[Ruling | None]


class BoxScore(TypedDict):
    """One game's box score (final or so far). The columns are basketball's: in any other sport they are 0
    and the score is in `stats`.
    """

    min: float | None
    pts: float
    reb: float
    ast: float
    stl: float
    blk: float
    tov: float
    fgm: float
    fga: float
    ftm: float
    fta: float
    fg3m: float
    # By the sport's stat keys: "pass_yds", "rush_td". Basketball's has only what a category league scores
    # that has no column: the threes tried ("fg3a") behind its 3P%.
    stats: NotRequired[dict[str, float]]


class Ruling(TypedDict):
    """Our verdict on a player's game, with what decided it."""

    verdict: str
    decidedBy: str | None
    reason: str | None
    expectedReturn: str | None
    changedAt: str | None


class SourceOpponent(TypedDict):
    """One of the opponent's players over the week."""

    id: int
    name: str
    avg: float
    # In an active slot on the opponent's board today.
    active: bool
    games: list[DayGame | None]
    team: str
    nbaId: int | None
    # Today's lineup slot ("PG", "UT", "BE", "IR").
    slot: str
    injury: str | None


class DailyPointsPerSide(TypedDict):
    """One thing for each side of the matchup: yours and your opponent's."""

    you: list[float | None]
    opp: list[float | None]


class DailyLineupsPerSide(TypedDict):
    """One thing for each side of the matchup: yours and your opponent's."""

    you: list[list[tuple[int, int]] | None]
    opp: list[list[tuple[int, int]] | None]


class GonePlayers(TypedDict):
    """Players on a finished day's lineup who have left the roster since, by side."""

    mine: list[SourcePlayer]
    opp: list[SourceOpponent]


class MatchupCategory(TypedDict):
    """One of the league's categories."""

    key: str
    label: str
    higherIsBetter: bool
    isRate: bool


class WeekCategory(TypedDict):
    """One category's totals in the matchup so far."""

    key: str
    you: float
    opp: float


class WeekGrid(TypedDict):
    """The week laid out: a row per player, a cell per day, and each day's totals."""

    days: list[WeekDay]
    viewDay: int
    rows: list[GridRow]
    lineups: DailyLineups
    you: list[DayTotal]
    opp: list[DayTotal]
    now: PointsPerSide
    projected: PointsPerSide
    startsLeft: CountPerSide
    limit: NotRequired[WeekLimit | None]
    minimum: NotRequired[WeekMinimum | None]


class GridRow(TypedDict):
    """One row of the grid."""

    key: str
    kind: RowKind
    # Slot on the selected day: "PG", "UT", "BE", "IR", "—" or "DROP".
    slot: str
    slotId: int | None
    playerId: int | None
    cells: list[GridCell]
    total: float
    # A category league: his games that count, added up as a day's are (`DayTotal::line`).
    line: NotRequired[BoxScore | None]
    staged: bool
    outgoing: bool
    dropped: NotRequired[bool | None]
    later: NotRequired[bool | None]


class GridCell(TypedDict):
    """One player's day."""

    state: CellState
    line: NotRequired[BoxScore | None]
    # A category league, a game to come: what he is expected to record in it.
    expected: NotRequired[BoxScore | None]
    # Points (final / live) or the projection (upcoming).
    value: float | None
    opp: str | None
    # Tip time ("19:30" ET) or the game clock.
    note: str | None
    # His game is on and he is on the court, as of the last read of it. Left out when he isn't.
    onCourt: NotRequired[bool]
    # The day the tip is on: the game's own date where it says one, else the lineup day's.
    date: NotRequired[str | None]
    # A game to come: the chance that he starts it, for a pitcher in line to. `value` is at that chance.
    starts: NotRequired[float | None]
    counts: bool
    tag: CellTag | None
    ruling: NotRequired[Ruling | None]


class DailyLineups(TypedDict):
    """Every day's lineup, spot by spot: `seats[day][row]` is who sits in `slots[row]` that day."""

    slots: list[SlotRowDef]
    seats: list[list[GridSeat | None]]
    boardDay: int | None
    editable: list[bool]
    asItStood: list[bool]


class SlotRowDef(TypedDict):
    """One lineup spot: a slot instance (UT has three), a bench spot or an IR spot."""

    key: str
    slotId: int
    slot: str
    group: SeatGroup


class GridSeat(TypedDict):
    """Who sits in a spot on one day."""

    playerId: int
    cell: GridCell
    staged: bool
    incoming: bool
    shifted: NotRequired[bool | None]
    outgoing: NotRequired[bool | None]
    dropped: NotRequired[bool | None]


class DayTotal(TypedDict):
    """One side's day, in points and starts."""

    actual: float | None
    projected: float | None
    starts: int
    # A category league: what the day comes to stat by stat, its box scores with what is expected of the games
    # still to finish.
    line: NotRequired[BoxScore | None]
    # How many of the league's categories the side leads on that line, the day taken by itself.
    led: NotRequired[int | None]


class PointsPerSide(TypedDict):
    """One thing for each side of the matchup: yours and your opponent's."""

    you: float
    opp: float


class CountPerSide(TypedDict):
    """One thing for each side of the matchup: yours and your opponent's."""

    you: int
    opp: int


class WeekLimit(TypedDict):
    """A stat the league limits over the matchup, as a side's lineups stand: a baseball league's starts."""

    stat: str
    # A day that begins with this many used counts no more of it.
    most: float
    # What each side has used so far, and what its lineups are expected to use of it from here.
    used: PointsPerSide
    toCome: PointsPerSide


class WeekMinimum(TypedDict):
    """The least of a stat the league asks of a side over the matchup, or it loses categories: a baseball
    league's outs.
    """

    stat: str
    least: float
    # What each side has so far, and what is expected of its lineups from here.
    soFar: PointsPerSide
    toCome: PointsPerSide


class TeamWeek(TypedDict):
    """The week laid out for the terminal."""

    teamId: int
    failed: str | None
    label: str
    period: int
    range: str | None
    you: TerminalSide
    opp: TerminalSide
    projected: TerminalPair
    days: list[TerminalDay]
    players: list[ShellPlayer]
    # The free agents are named once the market is read (the terminal's macros read it).
    marketReady: bool
    tonight: list[TerminalTonight]
    dime: str | None


class TerminalSide(TypedDict):
    """A side's name and its score now."""

    name: str
    now: float | None


class TerminalPair(TypedDict):
    """Both sides' projected finals."""

    you: float | None
    opp: float | None


class TerminalDay(TypedDict):
    """One day: both sides' points and your lineup."""

    key: str
    label: str
    index: int
    today: bool
    date: str
    kind: DayKind
    starts: int
    you: TerminalPoints
    opp: TerminalPoints
    lineup: list[TerminalSeat]
    dime: str | None


class TerminalPoints(TypedDict):
    """One side's points on a day."""

    actual: float | None
    projected: float | None


class TerminalSeat(TypedDict):
    """One lineup spot on a day."""

    slot: str
    active: bool
    player: TerminalPlayer | None
    game: TerminalGame | None
    value: float | None
    played: bool
    notes: list[str]


class TerminalPlayer(TypedDict):
    """A player, by name and id."""

    name: str
    nbaId: int | None
    espnId: int | None


class TerminalGame(TypedDict):
    """A player's game, in words."""

    # none, out, dnp, live, final or pre.
    state: str
    text: str


class ShellPlayer(TypedDict):
    """A player the terminal can look up by name."""

    name: str
    team: str | None
    # "PG/SG"
    pos: str | None
    nbaId: int | None
    espnId: int | None
    # roster, opp or fa.
    where: str


class TerminalTonight(TypedDict):
    """A player's game tonight, on either side."""

    espnId: int
    line: BoxScore | None
    fpts: float | None
    label: str


class DeskRequest(TypedDict):
    """One press on the Week desk: what the backend read, what is staged so far, and what to change."""

    # Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null}, "live":
    # null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
    week: NotRequired[WeekFacts]
    desk: NotRequired[DeskFacts]
    # Left out, it reads as {"staged": {}, "held": [], "drops": [], "add": null, "mode": "espn", "view_day":
    # null}.
    choices: NotRequired[ChoicesIn]
    act: NotRequired[DeskAct | None]
    look: NotRequired[DeskLook]


class DeskFacts(TypedDict):
    """What the desk reads beside the week's own facts."""

    # The time now, Eastern: after today's first tip an add made now counts from tomorrow.
    now: NotRequired[str | None]
    # A week opened after it ended: nothing moves, and its race is what it finished at.
    finished: NotRequired[bool]
    # The sample desk: nothing it stages is ever sent, so ESPN's own gates don't hold it.
    sample: NotRequired[bool]
    # The free agents the choices and the look name, and the open lanes' projections. Left out, it reads as
    # [].
    free_agents: NotRequired[list[MarketFreeAgent]]
    # Each named free agent's team's games, by team, for who he plays. Left out, it reads as {}.
    schedules: NotRequired[dict[str, list[TeamGame]]]
    # The team's open stream lanes, and its pickups still to be made. Left out, it reads as [].
    lanes: NotRequired[list[StreamLane]]
    # Left out, it reads as [].
    pickups: NotRequired[list[PendingPickup]]
    # The players the user protected. Left out, it reads as [].
    protected: NotRequired[list[int]]
    # The league's add limits and what the team has used of them.
    adds: NotRequired[Acquisitions | None]
    # Today's moves, as the backend suggests them.
    moves: NotRequired[list[TodayRow]]
    # The matchup's stored scores, one a morning. Left out, it reads as [].
    history: NotRequired[list[ScoreSnapshot]]
    # A category league's categories, with what each rate is made of: what a day and the week come to is
    # worked out stat by stat from them. Without them only his value is shown. Left out, it reads as [].
    categories: NotRequired[list[Category]]
    # A points league's weights by the sport's stat keys, and those of one position only: what a day holds for
    # a player is priced with them, in a sport whose players take turns (`week::worth`). Left out, it reads as
    # {}.
    weights: NotRequired[dict[str, float]]
    # Left out, it reads as {}.
    position_weights: NotRequired[dict[str, dict[str, float]]]


class TeamGame(TypedDict):
    """One game of a free agent's team (`ScheduleGame`)."""

    # YYYY-MM-DD, a time after it ignored.
    date: NotRequired[str]
    home: NotRequired[bool]
    opponent: NotRequired[str]
    status: NotRequired[str]


class StreamLane(TypedDict):
    """One lane as the backend stores it: the fields its row and its preview read."""

    id: NotRequired[int]
    # "active", "paused" or "ended".
    status: NotRequired[str]
    # Who holds the spot now, and who held it when the lane started. Left out, it reads as {"player_id": 0,
    # "name": "", "team": null, "nba_player_id": null}.
    holder: NotRequired[LanePlayerIn]
    # Left out, it reads as {"player_id": 0, "name": "", "team": null, "nba_player_id": null}.
    original: NotRequired[LanePlayerIn]
    # Left out, it reads as [].
    events: NotRequired[list[LaneEvent]]
    projection: NotRequired[LaneProjection | None]


class LanePlayerIn(TypedDict):
    """A player in a lane."""

    player_id: NotRequired[int]
    name: NotRequired[str]
    team: NotRequired[str | None]
    nba_player_id: NotRequired[int | None]


class LaneEvent(TypedDict):
    """What a lane did on one day."""

    id: NotRequired[int]
    action: NotRequired[str]
    nba_date: NotRequired[str | None]
    add: NotRequired[LanePlayerIn | None]
    pickup_status: NotRequired[str | None]
    reason: NotRequired[str | None]
    detail: NotRequired[str | None]


class LaneProjection(TypedDict):
    """What a lane plans for the days ahead."""

    # Left out, it reads as [].
    days: NotRequired[list[LaneDay]]


class LaneDay(TypedDict):
    """Who a lane plans to hold on one day."""

    nba_date: NotRequired[str]
    # Left out, it reads as {"player_id": 0, "name": "", "team": null, "nba_player_id": null}.
    player: NotRequired[LanePlayerIn]
    switch: NotRequired[bool]
    # What he adds to the day's lineup.
    value: NotRequired[float]


class PendingPickup(TypedDict):
    """A pickup still to be made."""

    add: NamedPlayer
    drop: NotRequired[int | None]
    # (YYYY-MM-DD)
    date: str
    # What the backend stores it as, for calling it off.
    id: NotRequired[int | None]
    # A stream lane's: the lane made it and calls it off.
    lane: NotRequired[bool]


class NamedPlayer(TypedDict):
    """A player a move names."""

    id: int
    name: str


class Acquisitions(TypedDict):
    """ESPN's limits on adds and the team's use of them, as the backend reads them."""

    per: AddsPer
    # The matchup's total, once known.
    limit: NotRequired[int | None]
    per_game_day: NotRequired[int | None]
    game_days: NotRequired[int | None]
    # (YYYY-MM-DD)
    matchup_start: NotRequired[str | None]
    # (YYYY-MM-DD)
    matchup_end: NotRequired[str | None]
    matchup_used: NotRequired[int]
    season_limit: NotRequired[int | None]
    season_used: NotRequired[int]


class TodayRow(TypedDict):
    """One of today's moves as the backend gives it (`DailyAction`), the fields staging reads."""

    id: NotRequired[str]
    # "scratch", "start", "ir_in", "ir_out", "add" or "add_drop".
    kind: NotRequired[str]
    # The lineup moves it stages, its subject's first.
    moves: NotRequired[list[TodayRowMove]]
    # The pickup an "add" or "add_drop" stages instead.
    transaction: NotRequired[TodayRowAdd | None]
    blocked_reason: NotRequired[str | None]


class TodayRowMove(TypedDict):
    """A player and the slot he goes to."""

    player_id: NotRequired[int]
    to_slot_id: NotRequired[int]


class TodayRowAdd(TypedDict):
    """Who is picked up, and who is dropped for him."""

    pickup: NotRequired[TodayRowPlayer]
    drop_player_id: NotRequired[int | None]


class TodayRowPlayer(TypedDict):
    """The player picked up."""

    player_id: NotRequired[int]


class ScoreSnapshot(TypedDict):
    """One morning's stored score (`DailyScorePoint`)."""

    # The day of the matchup it was taken on, before that day's games.
    day_of_matchup: NotRequired[int]
    your_score: NotRequired[float]
    opponent_score: NotRequired[float]
    your_categories: NotRequired[dict[str, float] | None]
    opponent_categories: NotRequired[dict[str, float] | None]


class ChoicesIn(TypedDict):
    """Everything staged on the desk, none of it on ESPN yet."""

    # Each day's staged moves (day index -> player -> slot). A held day's names every player. Its keys are
    # whole numbers, as text. Left out, it reads as {}.
    staged: NotRequired[dict[str, dict[str, int]]]
    # The days autoslot planned whole: each keeps its plan, whatever an earlier day's edit carries in. Left
    # out, it reads as [].
    held: NotRequired[list[int]]
    # The places held days' plans had for the players whom an earlier day's IR move puts elsewhere (day index
    # -> player -> slot). They have them back once that move is taken back. Its keys are whole numbers, as
    # text.
    before_ir: NotRequired[dict[str, dict[str, int]]]
    # The players staged to drop now, in the order they were. Left out, it reads as [].
    drops: NotRequired[list[int]]
    # The add (and the drop it makes) kept in the tray.
    add: NotRequired[AddPickIn | None]
    # The lineups on screen: as set on ESPN, or each day's best. Left out, it reads as "espn".
    mode: NotRequired[LineupMode]
    # The player view's day; the desk's own when none is picked.
    view_day: NotRequired[int | None]


# A free agent picked up: kept in the tray, or previewed under the pointer.
AddPickIn = TypedDict("AddPickIn", {
    "player": "NotRequired[int]",
    # Who leaves for him; none into an open spot.
    "drop": "NotRequired[int | None]",
    # The day it is scheduled for; none made now.
    "from": "NotRequired[int | None]",
    # Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no game.
    "bench": "NotRequired[bool]",
    # The staged drop it took over by dropping the same player, given back when it is let go.
    "took": "NotRequired[int | None]",
})


class DeskActMove(TypedDict):
    """Lineup moves on a day: a drag, the move menu."""

    do: Literal["move"]
    day: int
    moves: list[tuple[int, int]]


class DeskActUnmove(TypedDict):
    """One player's move taken back."""

    do: Literal["unmove"]
    day: int
    player: int


class DeskActClear(TypedDict):
    """Everything staged on a day let go."""

    do: Literal["clear"]
    day: int


class DeskActRow(TypedDict):
    """One of today's moves staged, by its row's id."""

    do: Literal["row"]
    id: str


class DeskActUnrow(TypedDict):
    """One of today's moves taken back."""

    do: Literal["unrow"]
    id: str


class DeskActRows(TypedDict):
    """Every one of today's moves that fits staged together."""

    do: Literal["rows"]


class DeskActAutoslot(TypedDict):
    """Plan these days, and hold them. `today` is the backend's own fill of today's lineup, which knows
    ESPN's locks; without it today is left alone.
    """

    do: Literal["autoslot"]
    days: list[int]
    today: NotRequired[list[tuple[int, int]] | None]


class DeskActDrop(TypedDict):
    """A drop staged."""

    do: Literal["drop"]
    player: int


class DeskActUndrop(TypedDict):
    """A staged drop taken back."""

    do: Literal["undrop"]
    player: int


class DeskActAdd(TypedDict):
    """Keep an add in the tray, or let the one there go."""

    do: Literal["add"]
    pick: NotRequired[AddPickIn | None]


class DeskActSent(TypedDict):
    """What a send made: those days' moves, those drops (the one an add rode on among them), the add."""

    do: Literal["sent"]
    days: list[int]
    drops: list[int]
    add: bool


class DeskActReset(TypedDict):
    """Let go of everything."""

    do: Literal["reset"]


class DeskLook(TypedDict):
    """What the user is looking at: it changes what is previewed, never what is staged."""

    # The free agent under the pointer, previewed over the one kept in the tray.
    add: NotRequired[AddPickIn | None]
    # The stream lane whose plan is previewed, with no free agent.
    lane: NotRequired[int | None]
    # The matchup view is open.
    matchup: NotRequired[bool]
    # A free agent whose stats are open, laid out over the week's days.
    stats: NotRequired[int | None]


class DeskView(TypedDict):
    """The Week desk after the press."""

    # The choices after the act, for the browser to keep and send with the next ask.
    choices: Choices
    # The days autoslot changed: none, and there was nothing to change.
    changed: list[int]
    source: WeekSource
    # The week on screen, its preview included, and the free agents that preview seats.
    grid: WeekGrid
    previewed: list[SourcePlayer]
    stats: SourcePlayer | None
    gains: Gains
    # The first day an add made now counts, once that is no longer today.
    addsFrom: int | None
    # Today's first tip, Eastern: past it, the desk asks again.
    firstTip: str | None
    # Each day still open to moves -> each player who can move -> where to, and what it does. Its keys are
    # whole numbers, as text.
    moves: dict[str, dict[str, list[MoveTarget]]]
    roster: list[RosterMove]
    tray: list[TrayDay]
    # Why nothing staged can be sent, when ESPN takes no changes for the team.
    blocked: str | None
    rows: StagedRows
    lanes: list[LaneDays]
    adds: MatchupAdds | None
    race: Race
    # A category league: how the week on screen is projected to end. `grid.projected` there is the categories
    # won so far plus the values of the games ahead, which is only good for telling two lineups apart.
    finish: NotRequired[CategoryFinish | None]
    # The matchup view, when it is open.
    matchup: DeskMatchup | None
    # How long it took to work out, in milliseconds.
    ms: float


class Choices(TypedDict):
    """Everything staged on the desk, none of it on ESPN yet."""

    # Each day's staged moves (day index -> player -> slot). A held day's names every player. Its keys are
    # whole numbers, as text.
    staged: dict[str, dict[str, int]]
    # The days autoslot planned whole: each keeps its plan, whatever an earlier day's edit carries in.
    held: list[int]
    # The places held days' plans had for the players whom an earlier day's IR move puts elsewhere (day index
    # -> player -> slot). They have them back once that move is taken back. Its keys are whole numbers, as
    # text.
    before_ir: NotRequired[dict[str, dict[str, int]]]
    # The players staged to drop now, in the order they were.
    drops: list[int]
    # The add (and the drop it makes) kept in the tray.
    add: AddPick | None
    # The lineups on screen: as set on ESPN, or each day's best.
    mode: LineupMode
    # The player view's day; the desk's own when none is picked.
    view_day: int | None


# A free agent picked up: kept in the tray, or previewed under the pointer.
AddPick = TypedDict("AddPick", {
    "player": "int",
    # Who leaves for him; none into an open spot.
    "drop": "int | None",
    # The day it is scheduled for; none made now.
    "from": "int | None",
    # Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no game.
    "bench": "bool",
    # The staged drop it took over by dropping the same player, given back when it is let go.
    "took": "int | None",
})


class Gains(TypedDict):
    """What the desk's changes do to the projected week."""

    # Everything staged.
    staged: float
    # Every day at its best, over the lineups as set.
    best: float
    # What is previewed.
    preview: float | None


# One place a player can go.
MoveTarget = TypedDict("MoveTarget", {
    "slot": "int",
    # Who he trades places with; none into a spare spot.
    "with": "int | None",
    "moves": "list[tuple[int, int]]",
    "gain": "float",
})


class RosterMove(TypedDict):
    """What can be done with a roster player as a whole."""

    id: int
    # Why he can't be dropped now; none when he can, or is staged to.
    dropRefusal: str | None
    # What dropping him now does.
    dropGain: float | None
    # Why his spot can't be streamed.
    streamRefusal: str | None


class TrayDay(TypedDict):
    """One column of the tray: what is staged for a day, sent together."""

    # None: made now, with today not on the board.
    day: int | None
    moves: list[TrayMove]
    drops: list[NamedPlayer]
    add: TrayAdd | None
    gain: float
    # Why it can't be sent as it stands.
    problems: list[str]


# A lineup move in the tray.
TrayMove = TypedDict("TrayMove", {
    "player": "NamedPlayer",
    "from": "int",
    "to": "int",
    "role": "LineupMoveRole",
})


# An add in the tray, and what it does to the week.
TrayAdd = TypedDict("TrayAdd", {
    "player": "NamedPlayer",
    # Who leaves for him, and whether that is a staged drop he rides on.
    "drop": "NamedPlayer | None",
    "rides": "bool",
    "from": "int | None",
    # The day he joins, when that isn't today, and the games of his left from then.
    "lands": "int | None",
    "games": "int",
    # How often he is expected to play from then, in a sport whose players take turns.
    "turns": "NotRequired[FreeAgentTurns | None]",
    # When a scheduled one is made, in words.
    "timing": "str | None",
    # The lineup is full on a scheduled one's day, and he can start all the same: `AddPick::bench` says
    # whether he does.
    "choice": "bool",
    # The starter with no game who sits if he starts; none when others only shift to make room.
    "over": "NamedPlayer | None",
    # He joins the bench on his day, and nobody sits for him.
    "benched": "bool",
    "gain": "float",
    # Made now, then on each later day he plays.
    "timings": "list[AddTiming]",
    # Why it can't be made as it stands: one of its day's `problems`.
    "refusal": "str | None",
})


class FreeAgentTurns(TypedDict):
    """How often a free agent is expected to play on the days a pickup reaches, in a sport whose players
    take turns.
    """

    # The games he is expected to play.
    games: float
    # The starts he is expected to make as a pitcher: as many as his games for one who only starts.
    starts: float
    # The chance that he plays, day by day: 0 on a day that isn't his.
    days: list[float]


class AddTiming(TypedDict):
    """What an add gains made on one day."""

    day: int | None
    gain: float


class StagedRows(TypedDict):
    """Today's moves: the rows staged, and those one press would stage together."""

    staged: list[str]
    together: list[str]


class LaneDays(TypedDict):
    """One lane's week, a cell per day."""

    id: int
    cells: list[LaneCell | None]


class LaneCell(TypedDict):
    """One day of a lane in the week."""

    # Who holds the spot that day.
    player: LanePlayer
    state: LaneState
    # A new player takes the spot this day.
    switch: bool
    # What he adds to the day's lineup, as projected.
    value: float | None
    # Who a failed switch would have brought in, and what became of it: a pickup's status or a lane's reason,
    # for the desk to put in words.
    failed: LaneFailure | None
    # What the lane wrote about a day it missed.
    detail: str | None


class LanePlayer(TypedDict):
    """A player in a lane."""

    player_id: int
    name: str
    team: str | None
    nba_player_id: int | None


class LaneFailure(TypedDict):
    """A switch that didn't go through."""

    add: str | None
    status: str | None
    reason: str | None


class MatchupAdds(TypedDict):
    """The matchup's adds: what is used, waiting and staged, and what that leaves."""

    # ESPN's count of the team's adds this matchup.
    used: int
    kind: AddsLimitKind
    # The matchup's total, when `kind` is `total`.
    total: int | None
    perGameDay: int | None
    gameDays: int | None
    # (YYYY-MM-DD)
    start: str | None
    # (YYYY-MM-DD)
    end: str | None
    # Pickups waiting on this matchup's days; none when its dates are unknown.
    scheduled: int | None
    # Adds staged on the desk that count this matchup.
    staged: int
    # The total less what is used, scheduled and staged.
    left: int | None
    # What a season cap leaves after every pickup waiting and every add staged, a later matchup's too.
    seasonLeft: int | None
    seasonUsed: int
    seasonLimit: int | None
    # What can still be added this matchup: the tighter of the matchup's room and the season's. None when
    # neither caps it, and while the matchup's total isn't counted (the season's room alone could promise more
    # than the matchup allows).
    room: int | None


class Race(TypedDict):
    """The matchup's score over the week, and where it is heading."""

    points: list[RacePoint]
    days: list[RaceDay]
    changes: list[LeadChange]
    best: WidestLeads
    # Where the race ends: the projected finish (points), or where it stands now (categories).
    end: RacePoint
    # Finished days whose totals are ESPN's own snapshots.
    fromEspn: int
    # A category league's days: each category's standing at the end of the day.
    columns: list[CategoryColumn]


# The score at one point of the week.
RacePoint = TypedDict("RacePoint", {
    # On the week's axis: 0 before the first day, i + 1 the end of day i; now sits halfway through today.
    "x": "float",
    "you": "float",
    "opp": "float",
    "margin": "float",
    "kind": "RacePointKind",
    "from": "DayTotalsFrom | None",
})


class RaceDay(TypedDict):
    """One day of the race."""

    index: int
    # YYYY-MM-DD
    date: str
    # "Tue"
    dow: str
    kind: DayKind
    # The day's own points: the final, or what today and the days ahead are expected to finish at.
    you: float
    opp: float
    # The running margin at the day's end.
    margin: float
    projected: bool


class LeadChange(TypedDict):
    """A lead that changed hands."""

    # Where on the week's axis the margin crossed zero, and the day it happened in.
    x: float
    day: int
    to: Leader
    projected: bool


class WidestLeads(TypedDict):
    """The widest lead each side has held; the projection doesn't count."""

    you: RacePoint | None
    opp: RacePoint | None


class CategoryColumn(TypedDict):
    """Every category's standing at the end of a finished day, or today so far."""

    day: int
    x: float
    kind: RacePointKind
    cells: dict[str, CategoryCell]
    won: int
    lost: int
    tied: int


class CategoryCell(TypedDict):
    """One category's standing at the end of a day."""

    you: float | None
    opp: float | None
    leader: Leader | None


class CategoryFinish(TypedDict):
    """Where a category league's week is heading."""

    # The categories you are projected to win, lose and tie. Fewer than the league has when one can't be
    # projected.
    record: CategoryRecord
    # Both sides' projected totals. A category that can't be projected, or that one side has no total in, is
    # left out.
    categories: list[WeekCategory]


class DeskMatchup(TypedDict):
    """The matchup, day by day and stat by stat."""

    days: list[DuelDay]
    # The week so far, as ESPN holds it, with the score it stands at and the one it is heading for.
    week: WeekSummary
    now: PointsPerSide
    projected: PointsPerSide
    # A category league: how the week as ESPN holds it is projected to end.
    finish: NotRequired[CategoryFinish | None]
    bars: list[StatBar]


class DuelDay(TypedDict):
    """One day of the matchup."""

    day: int
    kind: DayKind
    rows: list[DuelRow]
    you: DuelSideDay
    opp: DuelSideDay
    # The spots are today's, not the day's own: a finished day with no record, and the opponent's days ahead.
    spotsAsToday: FlagPerSide
    # The day, stat by stat.
    bars: list[StatBar]


class DuelRow(TypedDict):
    """One spot on a day, side against side."""

    key: str
    slot: str
    group: SeatGroup
    you: DuelPlayer | None
    opp: DuelPlayer | None
    # Who leads the spot, by the points that count.
    edge: Leader | None


class DuelPlayer(TypedDict):
    """One player in a day's duel."""

    id: int
    name: str
    team: str
    nbaId: int | None
    injury: str | None
    # That day's game, with its box score once it has one.
    game: DayGame | None
    # Counts toward the team's day: an active spot, a game, not ruled out.
    counts: bool
    # Points scored (final or live), else what he is expected to score.
    fpts: float | None
    projected: bool
    # What he is expected to finish a game that is on with: what he has, and what the rest of it is worth.
    finishFpts: NotRequired[float | None]
    # Your side only: put there by a staged move; the free agent a previewed add brings in; moved to another
    # spot to make room for him; the player that add drops, in a row of his own.
    staged: bool
    incoming: bool
    shifted: bool
    outgoing: bool


class DuelSideDay(TypedDict):
    """One side's day in the matchup."""

    # Points so far today, the final of a finished day, none ahead.
    actual: float | None
    # What today and the days ahead are expected to finish at; a finished day's final.
    projected: float | None
    # The box scores of the players who count, added up.
    line: BoxScore
    hasLine: bool
    # A category league: that with what is expected of the games still to finish (`DayTotal::line`).
    expected: NotRequired[BoxScore | None]
    live: int
    done: int
    toPlay: int


class FlagPerSide(TypedDict):
    """One thing for each side of the matchup: yours and your opponent's."""

    you: bool
    opp: bool


class StatBar(TypedDict):
    """One stat, side against side."""

    key: str
    label: str
    you: float
    opp: float
    lowerIsBetter: bool
    isRate: bool
    leader: Leader | None
    # The headline: fantasy points.
    headline: bool
    # A projection, not a result.
    projected: bool
    # The sides with no number in it, which is sent as a 0: an ERA before the first out. Nobody leads it. Left
    # out where both have one.
    without: NotRequired[FlagPerSide | None]


class WeekSummary(TypedDict):
    """The matchup so far, player by player."""

    you: WeekSide
    opp: WeekSide
    # Some day has been played or is under way.
    started: bool
    # Finished days whose spots are today's, so who counted there is approximate.
    approximate: list[int]


class WeekSide(TypedDict):
    """One side's players over the matchup so far."""

    # Best first: counted points, then bench points, then name.
    players: list[WeekScorer]
    counted: float
    benched: float


class WeekScorer(TypedDict):
    """What one player has scored for his side this week."""

    id: int
    name: str
    team: str
    nbaId: int | None
    # Points scored in an active spot, a game under way included, and how many games.
    counted: float
    games: int
    # A category league: the box scores of those games, added up.
    line: NotRequired[BoxScore | None]
    # Points scored on the bench or IR: shown, never counted.
    benched: float
    benchGames: int
    # A game that counts is under way.
    live: bool
    # Off the roster since.
    gone: bool


class PoolRequest(TypedDict):
    """Free agents to weigh against what is staged on the Week desk."""

    # Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null}, "live":
    # null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
    week: NotRequired[WeekFacts]
    desk: NotRequired[DeskFacts]
    # Left out, it reads as {"staged": {}, "held": [], "drops": [], "add": null, "mode": "espn", "view_day":
    # null}.
    choices: NotRequired[ChoicesIn]
    # The free agents to weigh, as the backend's search ranks them. Left out, it reads as [].
    pool: NotRequired[list[MarketFreeAgent]]
    ask: NotRequired[PoolAsk]


class PoolAskWeek(TypedDict):
    """Everyone, by what he adds to the week."""

    ask: Literal["week"]


class PoolAskDay(TypedDict):
    """Everyone, by what he adds on a day."""

    ask: Literal["day"]
    day: int


# Everyone he could replace, from the day his add counts. `day` when the list is one day's.
PoolAskDrops = TypedDict("PoolAskDrops", {
    "ask": "Literal[\"drops\"]",
    "player": "int",
    "day": "NotRequired[int | None]",
    "from": "NotRequired[int | None]",
})


# Everyone who could take a roster player's place from a day on.
PoolAskReplace = TypedDict("PoolAskReplace", {
    "ask": "Literal[\"replace\"]",
    "player": "int",
    "from": "NotRequired[int | None]",
})


class PoolAnswer(TypedDict):
    """The free agents weighed, and what each does to the week."""

    # The day searched, when one was asked for: never one already played.
    day: int | None
    # Open roster spots: an add needs no drop.
    room: int
    # Each day's active spots no game fills.
    open: list[int]
    # The same by the kind of player a spot is for, in a sport with more than one: baseball's hitters, then
    # its pitchers.
    open_by_kind: NotRequired[list[list[int]]]
    # The roster is priced over the rest of the season, so a row assumes the cheapest player to lose.
    priced: bool
    # Best first.
    rows: list[PoolRow]
    # When asked for one player's `drops`: each player he could replace.
    drops: list[Gain]
    # How long it took to work out, in milliseconds.
    ms: float


class PoolRow(TypedDict):
    """One free agent weighed."""

    player: int
    worth: FreeAgentWorth
    # How often he is expected to play, in a sport whose players take turns. `worth` is then a game he plays.
    turns: NotRequired[FreeAgentTurns | None]
    strip: list[FreeAgentDay]
    # What he does to the week, and who leaves for him.
    best: Gain | None


class FreeAgentWorth(TypedDict):
    """What a free agent is worth a game, and by whose figure."""

    # Points a game.
    value: float
    # From the engine's prices (expected points), not his recent average.
    live: bool


class Gain(TypedDict):
    """What a move does to your projected week: with one player given up, or none into an open spot."""

    drop: int | None
    week: float
    # The same change, day by day.
    byDay: list[float]


class MacroRequest(TypedDict):
    """One macro asked of a team's week, with the facts the desk reads for it."""

    # The team's week, as `/v1/week` takes it.
    week: WeekFacts
    # The stream lanes, pickups still to be made and protections a drop is checked against, and the pool's
    # teams' games.
    desk: NotRequired[DeskFacts]
    # The free agents `@fa` weighs, as the backend's search ranks them for the week. Left out, it reads as [].
    pool: NotRequired[list[MarketFreeAgent]]
    # The macro, and what it was asked with.
    ask: MacroAsk


class MacroAsk(TypedDict):
    """The macro that was typed, and where."""

    # Which macro.
    name: MacroName
    # `@fa:N`'s N; `FA_DEFAULT` when none.
    n: NotRequired[int | None]
    # The day the prompt is in, by index; none: today.
    day: NotRequired[int | None]
    # The reader's IANA zone, for tip times; ET when none or unknown.
    tz: NotRequired[str | None]


class MacroAnswer(TypedDict):
    """Who a macro names, or why it names nobody: `picks` with `about`, or `error` alone."""

    # The players it names, the best answer first. There may be none of them: nobody is out tonight.
    picks: NotRequired[list[MacroPick] | None]
    # What the list is ("your players ruled out for Tue 12/22").
    about: NotRequired[str | None]
    # Why it can't name anyone here, for the person who typed it.
    error: NotRequired[str | None]
    # How long it took to work out, in milliseconds.
    ms: float


class MacroPick(TypedDict):
    """A player a macro names, with why."""

    # The player, as the terminal names him.
    player: ShellPlayer
    # Why he is named ("BE · LAL 6:30P").
    note: str


class TerminalReadRequest(TypedDict):
    """One ask, with the facts the backend read for it: only those the ask needs."""

    # The team's week. No days for the night's games asked outside a team. Left out, it reads as {"sport":
    # "nba", "week": {"matchup_period": 0, "days": [], "final": null}, "live": null, "matchup": null,
    # "boards": null, "today_day": null, "verdicts": []}.
    week: NotRequired[WeekFacts]
    # The stream lanes, pickups still to be made, protections and add limits, and the pool's teams' games.
    desk: NotRequired[DeskFacts]
    # For `free_agents`: the week's free agents, as the backend's search ranks them. Left out, it reads as [].
    pool: NotRequired[list[MarketFreeAgent]]
    # For `games`: the night's games.
    games: NotRequired[list[NbaGame]]
    # For `pickups`: those still to be made, soonest first, then the last week's, newest first.
    pickups: NotRequired[list[StoredPickup]]
    # What to read; the pickups when none is named.
    ask: NotRequired[ReadAsk]
    # The reader's IANA zone, for times; ET when none or unknown.
    tz: NotRequired[str | None]


class NbaGame(TypedDict):
    """One NBA game as the backend reads it (`GameInfo`)."""

    game_id: NotRequired[str | None]
    home_team: NotRequired[str]
    away_team: NotRequired[str]
    home_score: NotRequired[int | None]
    away_score: NotRequired[int | None]
    # "scheduled", "in_progress" or "final".
    status: NotRequired[str]
    period: NotRequired[int | None]
    # "PT04M12.00S"
    game_clock: NotRequired[str | None]
    # "19:30"
    start_time_et: NotRequired[str | None]
    # YYYY-MM-DD: the date it is on, where the asked one stands for a week of games.
    game_date: NotRequired[str | None]


class StoredPickup(TypedDict):
    """One pickup as the backend stores it (`ScheduledPickup`)."""

    id: int
    nba_date: str
    # "pending", "executed", "skipped", "failed", "cancelled" or "expired".
    status: str
    reason: NotRequired[str | None]
    detail: NotRequired[str | None]
    add: PickupPlayer
    drop: NotRequired[PickupPlayer | None]
    # When it is first tried, and when a deferred one is tried again. (RFC 3339)
    not_before_at: str
    # (RFC 3339)
    next_attempt_at: NotRequired[str | None]
    # (RFC 3339)
    executed_at: NotRequired[str | None]
    seated_slot: NotRequired[str | None]
    lane_id: NotRequired[int | None]


class PickupPlayer(TypedDict):
    """A player of a stored pickup."""

    player_id: int
    name: str
    team: NotRequired[str | None]
    nba_player_id: NotRequired[int | None]


class ReadAskPickups(TypedDict):
    """The pickups scheduled, and what became of the last week's."""

    what: Literal["pickups"]


class ReadAskMatchup(TypedDict):
    """The score, and one day of it spot against spot (none: today's)."""

    what: Literal["matchup"]
    day: NotRequired[int | None]


class ReadAskFreeAgents(TypedDict):
    """The free agents, by what each adds."""

    what: Literal["free_agents"]
    # The day he has to play, by index; none: anyone, by the week.
    day: NotRequired[int | None]
    # "C", "G", "PG/SF": any of the positions named.
    pos: NotRequired[str | None]
    n: NotRequired[int | None]
    status: NotRequired[WaiverStatus | None]


class ReadAskRoster(TypedDict):
    """A roster over the week."""

    what: Literal["roster"]
    # The opponent's.
    them: NotRequired[bool]


class ReadAskGames(TypedDict):
    """A night's games, and who of the matchup plays in each."""

    what: Literal["games"]
    # YYYY-MM-DD.
    date: str


class TerminalReadMatchup(TypedDict):
    """The score, and one day of it spot against spot."""

    what: Literal["matchup"]
    week: WeekTag
    # "points" or "categories".
    format: str
    you: SideScore
    opp: SideScore
    # A category league: the categories each side leads now.
    record: MatchupRecord | None
    categories: list[StatBar]
    day: MatchDay | None
    # How long it took to work out, in milliseconds.
    ms: float


class WeekTag(TypedDict):
    """The week a team's answer is about."""

    period: int
    # "Dec 14 – 20"
    range: str | None


class SideScore(TypedDict):
    """One side of the matchup."""

    name: str
    # Points so far and the projected finish; none in a category league, which `record` scores.
    now: float | None
    projected: float | None
    # Starts still to play this week.
    left: int


class MatchupRecord(TypedDict):
    """A category league's score."""

    won: int
    lost: int
    tied: int


class MatchDay(TypedDict):
    """One day, spot against spot."""

    index: int
    # Its folder: "tue", or "tue-12-15" when a week has two Tuesdays.
    key: str
    # "Tue 12/15"
    label: str
    kind: DayKind
    you: MatchDaySide
    opp: MatchDaySide
    rows: list[MatchDayRow]
    # The spots are today's, not the day's own: how the opponent stands on a day ahead, and either side on a
    # finished day nobody recorded.
    asToday: FlagPerSide


class MatchDaySide(TypedDict):
    """One side's day: its points, and how many of its players are live, done and still to play."""

    actual: float | None
    projected: float | None
    live: int
    done: int
    toPlay: int


class MatchDayRow(TypedDict):
    """One lineup spot, and who is in it on each side."""

    slot: str
    group: SeatGroup
    you: MatchDayPlayer | None
    opp: MatchDayPlayer | None
    # Who leads the spot, by the points that count.
    edge: Leader | None


class MatchDayPlayer(TypedDict):
    """A player in a spot, with his night."""

    player: TerminalPlayer
    game: TerminalGame | None
    # Scored, or expected (`projected`).
    points: float | None
    projected: bool
    counts: bool
    health: str | None


class TerminalReadFreeAgents(TypedDict):
    """The free agents, by what each adds."""

    what: Literal["free_agents"]
    week: WeekTag
    # The day they play, when the ask is a day's.
    day: DayTag | None
    # The first day an add made now counts, once that is no longer today.
    addsFrom: DayTag | None
    # The gains are a pickup's made for `day`, not now.
    scheduled: bool
    # The active spots of `day` no game fills: a game there benches nobody.
    open: int | None
    # Open roster spots: an add needs no drop.
    room: int
    # The player every row gives up, when they all give up the same one.
    drop: TerminalPlayer | None
    adds: MatchupAdds | None
    # How many fit the ask; `rows` are the best of them.
    found: int
    rows: list[FreeAgentRow]
    # How long it took to work out, in milliseconds.
    ms: float


class DayTag(TypedDict):
    """A day of the week as the shell names it."""

    index: int
    # Its folder: "tue", or "tue-12-15" when a week has two Tuesdays.
    key: str
    # "Tue 12/15"
    label: str
    kind: DayKind


class FreeAgentRow(TypedDict):
    """A free agent, and what he adds."""

    player: ShellPlayer
    # Who he plays on `day`: "@LAL".
    opp: str | None
    # What he adds to `day`, and to the week.
    day: float | None
    week: float
    # Points a game: over `day` or the games left where the engine prices him, else his recent average.
    worth: float
    season: float
    # The days left he plays, by index.
    plays: list[int]
    health: str | None
    waivers: bool
    # Who is given up for him, when the rows don't all give up the same player.
    drop: TerminalPlayer | None


class TerminalReadRoster(TypedDict):
    """A side's players, in lineup order."""

    what: Literal["roster"]
    week: WeekTag
    team: str
    # The opponent's.
    them: bool
    days: list[DayTag]
    # The day the spots are from.
    spots: DayTag | None
    rows: list[RosterRow]
    # How long it took to work out, in milliseconds.
    ms: float


class RosterRow(TypedDict):
    """A roster spot, and who is in it."""

    slot: str
    group: SeatGroup
    # None: an open spot.
    player: ShellPlayer | None
    # Each day's game, none on a day without one.
    days: list[RosterCell | None]
    # His games still to finish, those he is ruled out of left out.
    left: int
    # Expected points a game this week, and over the rest of the season.
    worth: float | None
    season: float | None
    health: str | None
    # Why he is out, or may be.
    reason: str | None
    notes: list[str]


class RosterCell(TypedDict):
    """A player's game on a day."""

    state: CellState
    opp: str | None
    # Scored, or expected.
    points: float | None
    counts: bool


class TerminalReadGames(TypedDict):
    """A night's games."""

    what: Literal["games"]
    # YYYY-MM-DD, and "Tue 12/22".
    date: str
    label: str
    # The night's day of the team's week; none outside a team, and on a night of another week.
    day: DayTag | None
    games: list[NightGame]
    # How long it took to work out, in milliseconds.
    ms: float


class NightGame(TypedDict):
    """One of them, and who of the matchup plays in it."""

    id: str | None
    away: str
    home: str
    awayScore: int | None
    homeScore: int | None
    state: NightGameState
    # "7:30P", "Q3 4:12", "final".
    when: str
    # Who of the matchup plays in it, those in the lineup first.
    you: list[NightGamePlayer]
    opp: list[NightGamePlayer]


class NightGamePlayer(TypedDict):
    """A player of the matchup who plays in it."""

    player: TerminalPlayer
    # Scored so far; none before the tip.
    points: float | None
    # In the lineup, so his points count.
    counts: bool
    health: str | None


class TerminalReadPickups(TypedDict):
    """The pickups scheduled, what became of the last week's, and the adds left."""

    what: Literal["pickups"]
    week: WeekTag
    adds: MatchupAdds | None
    # Still to be made, soonest first.
    waiting: list[PickupRow]
    # The last week's, newest first.
    done: list[PickupRow]
    # How long it took to work out, in milliseconds.
    ms: float


class PickupRow(TypedDict):
    """A pickup, as the shell prints it."""

    id: int
    # The day it is for: "Thu 12/24".
    day: str
    add: TerminalPlayer
    team: str | None
    drop: TerminalPlayer | None
    status: str
    # When it is tried, or was made, on the reader's clock: "Wed 12/23 7:05P". None once it is due.
    at: str | None
    # Why it waits, where he went, or why it didn't go through.
    note: str | None
    # A stream lane's: the lane made it and cancels it.
    lane: bool


class WritePlanRequest(TypedDict):
    """One write asked of a team's week, with the facts the desk reads for it."""

    # The team's week, as `/v1/week` takes it.
    week: WeekFacts
    # The stream lanes, pickups still to be made, protections and add limits a write is checked against, and
    # the pool's teams' games.
    desk: NotRequired[DeskFacts]
    # The free agents the market's search lists for the week: an `add` names one of them. Left out, it reads
    # as [].
    pool: NotRequired[list[MarketFreeAgent]]
    # The write, and where it was typed.
    ask: WriteAsk


class WriteAsk(TypedDict):
    """The write that was typed, and where."""

    # The team's name, as the plan prints it.
    team: str
    # The day the prompt is in, by index; none: today (a lineup write) or now (an add or a drop).
    day: NotRequired[int | None]
    op: WriteOp
    # The reader's IANA zone, for tip times; ET when none or unknown.
    tz: NotRequired[str | None]
    # `auto` on today: today's lineup as the lineup editor fills it, which knows ESPN's locks and Dime's pins;
    # the slot of each player it moves.
    today: NotRequired[list[tuple[int, int]] | None]


class WriteOpSwap(TypedDict):
    """Each takes the other's spot."""

    kind: Literal["swap"]
    a: int
    b: int


class WriteOpStart(TypedDict):
    """Into the first open spot he can play, or in place of a starter with no game."""

    kind: Literal["start"]
    p: int


class WriteOpBench(TypedDict):
    """To the bench."""

    kind: Literal["bench"]
    p: int


class WriteOpDrop(TypedDict):
    """Off the roster, now."""

    kind: Literal["drop"]
    p: int


class WriteOpAdd(TypedDict):
    """A free agent picked up, into an open spot (`drop` none) or in place of one of yours; on a later day
    the prompt is in, a pickup scheduled for that day.
    """

    kind: Literal["add"]
    fa: int
    drop: NotRequired[int | None]
    # Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no game.
    bench: NotRequired[bool]


class WriteOpIr(TypedDict):
    """An injured player to an IR spot."""

    kind: Literal["ir"]
    p: int


class WriteOpAuto(TypedDict):
    """The best lineup for the day, or for every day left in the week."""

    kind: Literal["auto"]
    week: NotRequired[bool]


class WriteOpCancel(TypedDict):
    """A pickup scheduled for a later day, called off."""

    kind: Literal["cancel"]
    pickup: int


class WriteOpSet(TypedDict):
    """Each `[player, slot]` into that slot on the day, as one lineup write: a lineup Dime proposed (a
    chip), checked as ESPN checks any lineup.
    """

    kind: Literal["set"]
    moves: list[list[int]]


class WritePlanAnswer(TypedDict):
    """What a write will do and the write that makes it: `plan` with `write`, or `error` alone."""

    plan: NotRequired[WritePlan | None]
    write: NotRequired[PlannedWrite | None]
    # Why it can't be made, for the person who typed it.
    error: NotRequired[str | None]
    # How long it took to work out, in milliseconds.
    ms: float


class WritePlan(TypedDict):
    """What a write will do, as the shell prints it. Its `id`, which names the kept plan to its send, is
    the backend's to give.
    """

    # `lineup`, `add`, `drop` or `cancel`.
    kind: str
    team: str
    # "Tue 12/22": the lineup's day, or the day a pickup is scheduled for.
    day: str | None
    moves: list[WritePlanMove]
    # The lineups of a plan for several days, soonest first; `day` and `moves` are a single day's.
    days: NotRequired[list[WritePlanDay]]
    # The days after it that ESPN carries the lineup into ("Wed–Sun").
    carries: str | None
    add: WritePlanPlayer | None
    # The free agent's games from the day he counts (`lands`).
    games: int | None
    # The day he counts from ("Wed"); "then" for a day the week doesn't name.
    lands: str | None
    drop: WritePlanPlayer | None
    # "Made now, counts today".
    timing: str | None
    # The day a drop made after today's first tip leaves the roster.
    leaves: str | None
    # Scheduled for a later day, not made now.
    scheduled: bool
    # The lineup is full on a scheduled pickup's day, and he can start all the same; `benched` says whether he
    # does.
    choice: bool
    # The starter with no game who sits if he starts; none when others only shift to make room.
    over: WritePlanPlayer | None
    # He joins the bench on his day, and nobody sits for him.
    benched: bool
    # What it does to the week, as projected.
    gain: float | None
    # Adds left this matchup before this one.
    addsLeft: int | None


# One move of a lineup plan.
WritePlanMove = TypedDict("WritePlanMove", {
    "who": "TerminalPlayer",
    # "start", "bench" or "move".
    "role": "str",
    "from": "str",
    "to": "str",
    # "@LAL 7:30P".
    "game": "str | None",
    # "out", "day to day".
    "status": "str | None",
    "proj": "float | None",
    "hasGame": "bool",
})


class WritePlanDay(TypedDict):
    """One day's lineup in a plan for several."""

    # "Tue 12/22"
    day: str
    moves: list[WritePlanMove]


class WritePlanPlayer(TypedDict):
    """A player in a plan."""

    who: TerminalPlayer
    # "SAS", "PF/C · SAS".
    team: str | None
    # His rest-of-season value a game (none: his average stands in).
    ros: float | None
    avg: float | None


class PlannedWriteLineup(TypedDict):
    """Lineup moves on one ESPN day (`LineupEditorService.apply_manual`)."""

    kind: Literal["lineup"]
    day: int
    scoring_period_id: int
    roster_version: str
    moves: list[LineupMove]


class LineupMove(TypedDict):
    """One slot change: from the slot ESPN's board shows to the one asked for."""

    player_id: int
    from_slot_id: int
    to_slot_id: int


class PlannedWriteLineups(TypedDict):
    """Several days' lineups, made in turn, soonest first: ESPN carries each into the days after it."""

    kind: Literal["lineups"]
    days: list[PlannedDayLineup]


class PlannedDayLineup(TypedDict):
    """A day's whole lineup."""

    day: int
    scoring_period_id: int
    # Every player's slot, so what is sent is the plan whatever an earlier day's write carried in.
    lineup: list[tuple[int, int]]
    # Its moves from the lineup it will find, as the plan prints them.
    moves: list[LineupMove]


class PlannedWriteTransact(TypedDict):
    """An add, a drop or both, made now on today's board (`RosterTransactionService.apply`)."""

    kind: Literal["transact"]
    add: int | None
    drop: int | None
    scoring_period_id: int
    roster_version: str


class PlannedWriteSchedule(TypedDict):
    """A pickup for a later day, made before that day's games (`ScheduledPickupService.schedule`).
    `start_over_idle`: on a full lineup he starts over a starter with no game, which the plan has to
    have said (`Plan::choice`).
    """

    kind: Literal["schedule"]
    add: int
    drop: int | None
    day: int
    scoring_period_id: int
    start_over_idle: bool


class PlannedWriteCancel(TypedDict):
    """A pickup still to be made, called off (`ScheduledPickupService.cancel`)."""

    kind: Literal["cancel"]
    pickup: int


STREAM_PLAN: Route[PlanRequest, StreamPlan] = Route(
    "stream_plan", "POST", "/v1/stream/plan", PlanRequest, StreamPlan)

LEAGUE_PROJECTION: Route[LeagueRequest, LeagueProjection] = Route(
    "league_projection", "POST", "/v1/league/projection", LeagueRequest, LeagueProjection)

LEAGUE_VALUES: Route[ValuesRequest, LeagueValues] = Route(
    "league_values", "POST", "/v1/league/values", ValuesRequest, LeagueValues)

LEAGUE_MOVE: Route[MoveRequest, MoveTest] = Route(
    "league_move", "POST", "/v1/league/move", MoveRequest, MoveTest)

LEAGUE_LINE: Route[LineAsk, LeagueLine] = Route(
    "league_line", "POST", "/v1/league/line", LineAsk, LeagueLine)

LEAGUE_TRADES: Route[TradesRequest, FoundTrades] = Route(
    "league_trades", "POST", "/v1/league/trades", TradesRequest, FoundTrades)

BOARDS_DAILY: Route[DailyRequest, DailyAnswer] = Route(
    "boards_daily", "POST", "/v1/boards/daily", DailyRequest, DailyAnswer)

BOARDS_STANDARD: Route[StandardRequest, StandardAnswer] = Route(
    "boards_standard", "POST", "/v1/boards/standard", StandardRequest, StandardAnswer)

LEDGER_SCORE: Route[LedgerRequest, LedgerAnswer] = Route(
    "ledger_score", "POST", "/v1/ledger/score", LedgerRequest, LedgerAnswer)

DAY_PLAN: Route[DayRequest, DayAnswer] = Route(
    "day_plan", "POST", "/v1/day/plan", DayRequest, DayAnswer)

DRAFT_BOARD: Route[DraftRequest, DraftAnswer] = Route(
    "draft_board", "POST", "/v1/draft/board", DraftRequest, DraftAnswer)

DRAFT_RECAP: Route[RecapRequest, RecapAnswer] = Route(
    "draft_recap", "POST", "/v1/draft/recap", RecapRequest, RecapAnswer)

DRAFT_MOCK: Route[MockRequest, MockAnswer] = Route(
    "draft_mock", "POST", "/v1/draft/mock", MockRequest, MockAnswer)

STATS_CATEGORIES: Route[StatsRequest, StatsAnswer] = Route(
    "stats_categories", "POST", "/v1/stats/categories", StatsRequest, StatsAnswer)

STREAMERS_RANK: Route[StreamRequest, StreamAnswer] = Route(
    "streamers_rank", "POST", "/v1/streamers/rank", StreamRequest, StreamAnswer)

PLAYERS_SEASON: Route[SeasonRequest, SeasonAnswer] = Route(
    "players_season", "POST", "/v1/players/season", SeasonRequest, SeasonAnswer)

MATCHUP_WHATIF: Route[MatchupRequest, MatchupAnswer] = Route(
    "matchup_whatif", "POST", "/v1/matchup/whatif", MatchupRequest, MatchupAnswer)

GAMES_CHANCE: Route[ChanceRequest, ChanceAnswer] = Route(
    "games_chance", "POST", "/v1/games/chance", ChanceRequest, ChanceAnswer)

LINES: Route[LinesRequest, LinesResponse] = Route(
    "lines", "POST", "/v1/lines", LinesRequest, LinesResponse)

MORNING: Route[MorningRequest, MorningAnswer] = Route(
    "morning", "POST", "/v1/morning", MorningRequest, MorningAnswer)

MORNING_TRY: Route[TryRequest, TryAnswer] = Route(
    "morning_try", "POST", "/v1/morning/try", TryRequest, TryAnswer)

MORNING_SCORE: Route[ScoreRequest, ScoreAnswer] = Route(
    "morning_score", "POST", "/v1/morning/score", ScoreRequest, ScoreAnswer)

NOTES_STANDING: Route[StandingRequest, StandingAnswer] = Route(
    "notes_standing", "POST", "/v1/notes/standing", StandingRequest, StandingAnswer)

STATUS_FIT: Route[StatusFitRequest, StatusFit] = Route(
    "status_fit", "POST", "/v1/status/fit", StatusFitRequest, StatusFit)

REFIT: Route[RefitRequest, Refit] = Route(
    "refit", "POST", "/v1/refit", RefitRequest, Refit)

REFIT_TRIAL: Route[TrialRequest, Trial] = Route(
    "refit_trial", "POST", "/v1/refit/trial", TrialRequest, Trial)

RERUN: Route[RerunRequest, RerunAnswer] = Route(
    "rerun", "POST", "/v1/rerun", RerunRequest, RerunAnswer)

EXPERIMENTS: Route[ExperimentsRequest, ExperimentsAnswer] = Route(
    "experiments", "POST", "/v1/experiments", ExperimentsRequest, ExperimentsAnswer)

PRESEASON: Route[PreseasonRequest, PreseasonAnswer] = Route(
    "preseason", "POST", "/v1/preseason", PreseasonRequest, PreseasonAnswer)

TEAM_WEEK: Route[WeekRequest, WeekAnswer] = Route(
    "team_week", "POST", "/v1/week", WeekRequest, WeekAnswer)

WEEK_DESK: Route[DeskRequest, DeskView] = Route(
    "week_desk", "POST", "/v1/desk", DeskRequest, DeskView)

WEEK_DESK_MARKET: Route[PoolRequest, PoolAnswer] = Route(
    "week_desk_market", "POST", "/v1/desk/pool", PoolRequest, PoolAnswer)

TERMINAL_MACRO: Route[MacroRequest, MacroAnswer] = Route(
    "terminal_macro", "POST", "/v1/terminal/macro", MacroRequest, MacroAnswer)

TERMINAL_READ: Route[TerminalReadRequest, TerminalRead] = Route(
    "terminal_read", "POST", "/v1/terminal/read", TerminalReadRequest, TerminalRead)

TERMINAL_PLAN: Route[WritePlanRequest, WritePlanAnswer] = Route(
    "terminal_plan", "POST", "/v1/terminal/plan", WritePlanRequest, WritePlanAnswer)
