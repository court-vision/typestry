// Generated from schemas/features.json by python -m gen. Do not edit.

/** The contract of the features service. The league math, the optimizers and the pricing engine. */

/**
 * The sports a league can play. A request that names none is basketball's, as every request was before
 * there was a second one.
 */
export type Sport =
  | "nba"
  | "nfl"
  /** An answer names it only to a caller that asked about baseball, so nobody meets the word first. */
  | "mlb";

/** Where a matchup stands. */
export type MatchupStatus =
  | "final"
  | "current"
  | "upcoming";

/** How a finished matchup went for your team. */
export type MatchupResult =
  | "W"
  | "L"
  | "T";

/** How a league scores. */
export type ScoringFormat =
  | "points"
  | "categories";

/** Which status a board reads: ESPN's alone, or our verdicts where we have one. */
export type Statuses =
  | "espn"
  | "verdicts";

/** What a streamer list is for: the rest of the week, or one day. */
export type StreamMode =
  | "week"
  | "daily";

/** What the dropped player was valued by. */
export type SwapBasis =
  /** His rest-of-season price per game. */
  | "season"
  /** The season projection, not the board's average. */
  | "projection"
  /** The board's average. */
  | "average";

/** Which estimate a `lines` call reads. */
export type LinesView =
  /** The model: skill, role and games. */
  | "projection"
  /** Recent form alone, as the stored averages have it. Refused until it is built. */
  | "recent_form";

/** How a state came to be. */
export type StateBasis =
  /** Built as the data platform's stored morning came in, beside it and compared with it. */
  | "morning"
  /**
   * Rebuilt from what the tables hold then: a verdict, a note, the schedule, a player's team, a game's
   * box score at its final, or the day turning.
   */
  | "rerun";

/** Whose notes a build reads. */
export type NotesRead =
  /** The notes written by hand alone. */
  | "hand"
  /**
   * The analyst's notes laid under the ones written by hand: a player whose note by hand is in force
   * is read off that one alone.
   */
  | "analyst";

/** What a part of the model does to a night. */
export type LineStep =
  /** His season so far, every game alike, and a few games of his preseason projection. */
  | "usual"
  /** His newest games count for more. */
  | "recent"
  /** Who of his teammates is out, held to who was in the games he has played. */
  | "teammates"
  /** The first games after an absence. */
  | "back"
  /** How the league scores against what was projected of it, and how the young get better. */
  | "league"
  /** A note on his minutes or his share of the ball, by hand or the analyst's. */
  | "note"
  /** Who the game is against, and where. */
  | "opponent"
  /** Whether he plays: no step of his line. */
  | "chance";

/** What a run came to, over the whole board. */
export type IdeaVerdict =
  | "worse"
  /** Better at something, and worse at nothing by more than `TOLERATED`. */
  | "better"
  /** Better at one thing and worse at another, and neither is small beside the other. */
  | "mixed"
  /** Nothing that could be told from luck, or that mattered. */
  | "same";

/** When a night was priced, or what was, for a figure of the board. */
export type BoardWhen =
  /** That morning, on the injury report of the evening before. */
  | "tonight"
  /** The same nights as the lineups lock, on the day's own report: who is out is mostly known. */
  | "tipoff"
  /** Seven days ahead. */
  | "week"
  /** Twenty-eight days ahead. */
  | "month"
  /** All the games left. */
  | "rest_of_season";

/** What the board judges. */
export type BoardFigure =
  | "minutes"
  /** The typical miss of a line, in points. */
  | "points"
  /** The typical miss in points had his minutes been known. */
  | "points_at_his_minutes"
  /** Brier's score of the chance to play. */
  | "chance"
  /** The typical miss in games played. */
  | "games"
  /** The points a night's three best pickups came to, each. Higher is better. */
  | "pickups"
  /** The share of close start-or-sit calls it had right. Higher is better. */
  | "close_calls";

/** What a comparison comes to. */
export type BoardReads =
  | "better"
  | "same"
  | "maybe_worse"
  | "worse"
  /** More than luck usually does, and not enough to act on: one in twenty of these is luck. */
  | "maybe_better";

/** Where a trial stands. */
export type TrialOutcome =
  /** Fewer nights than a trial takes, so far. */
  | "running"
  /** Worse at nothing, as far as the nights can tell: it may go live. */
  | "held"
  /** Worse at something, by more than 0.2% and by more than luck usually does. */
  | "harmed";

/** Whether an idea adds to the live model or takes a part of it away. */
export type IdeaKind =
  /** Something the live model does not do. */
  | "new"
  /** Something it does, taken away. */
  | "live";

/** What an idea is meant to move. Its values are picked on this, and it is judged on the whole board. */
export type IdeaAim =
  | "points"
  | "minutes"
  | "chance";

/** How days ahead are lined up: as set on ESPN (carried forward) or the best fit for each day's games. */
export type LineupMode =
  | "espn"
  | "best";

/** Where a game stands. */
export type GameStatus =
  | "scheduled"
  | "live"
  | "final";

/** Whose spot a previewed free agent may have on a day whose lineup is set. */
export type PreviewedSeat =
  /** Whichever is worth most: the user sets the lineup around him himself. */
  | "best"
  /**
   * An open one, else that of a starter with no game: how a pickup scheduled to start is seated when
   * it is made. A starter who plays never sits for him, and he stays on the bench when a better player
   * of yours there would have the spot.
   */
  | "idle"
  /** An open one only: nobody moves for him. */
  | "open";

/** Whether a day is over, today, or still to come. */
export type DayKind =
  | "past"
  | "today"
  | "future";

/** What a row holds: a player, an open spot, or a previewed add. */
export type RowKind =
  | "player"
  | "open"
  | "incoming";

/** How a player's day stands. */
export type CellState =
  | "none"
  | "final"
  | "live"
  | "upcoming"
  | "out"
  | "dnp"
  /**
   * His team plays and he isn't expected to: a starting pitcher between two turns. Said only of a
   * sport whose players take turns.
   */
  | "rests";

/** Why a game doesn't count. */
export type CellTag =
  | "BENCH"
  | "SITS"
  | "IR"
  | "DROP"
  /** A start the league's limit has no room for by then. Said only in a league with one. */
  | "LIMIT";

/** Which part of the lineup a spot is in. */
export type SeatGroup =
  | "active"
  | "bench"
  | "ir"
  | "drop";

/** What the league's limit is counted over. */
export type AddsPer =
  | "matchup"
  | "game_day";

/**
 * What a move does: bench to a starting slot, anything to the bench, or the rest (one starting slot to
 * another, and IR). In the order moves are sent.
 */
export type LineupMoveRole =
  | "start"
  | "shift"
  | "bench";

/** How a lane's day went, or is planned to. */
export type LaneState =
  /** A switch that went through. */
  | "made"
  /** A switch whose pickup is pending. */
  | "scheduled"
  /** A switch that didn't go through: the spot's player stayed. */
  | "failed"
  /** The lane decided to keep him. */
  | "kept"
  /** No decision was made in time. */
  | "missed"
  /** The plan ahead, which can change. */
  | "projected";

/**
 * How the league sets the matchup's adds: a known total, one whose days aren't counted yet, or no
 * limit.
 */
export type AddsLimitKind =
  | "total"
  | "uncounted"
  | "none";

/** What a point of the race is: its start, a finished day, now, or a day ahead. */
export type RacePointKind =
  | "start"
  | "final"
  | "now"
  | "projected";

/** Where a finished day's totals came from: ESPN's nightly snapshot, or the week's own day totals. */
export type DayTotalsFrom =
  | "espn"
  | "week";

/** Who is ahead. */
export type Leader =
  | "you"
  | "opp"
  | "tie";

/**
 * A free agent's day at a glance: a game that lands in an open spot, one that benches somebody, one
 * too soon to count, or none.
 */
export type FreeAgentDay =
  | "none"
  | "past"
  | "open"
  | "busy";

/** A macro, without its `@`. */
export type MacroName =
  /** The top free agents, by what each adds to the week. */
  | "fa"
  /** The cheapest player to give up that can be dropped now. */
  | "worst"
  /** Your players ruled out on the day. */
  | "out"
  /** Your starters with no game on the day. */
  | "idle"
  /** Your bench players with a game on the day, none of them ruled out. */
  | "bench"
  /** The opponent's roster. */
  | "opp";

/** Only those on waivers, or only those free to add now. */
export type WaiverStatus =
  | "waivers"
  | "free";

/** Where a game stands. */
export type NightGameState =
  | "pre"
  | "live"
  | "final";

/** What one refresh did. */
export type Refreshed = RefreshedMorning | RefreshedRerun | RefreshedUnchanged | RefreshedReplaced | RefreshedNoSnapshot;

/** One press on the desk. */
export type DeskAct = DeskActMove | DeskActUnmove | DeskActClear | DeskActRow | DeskActUnrow | DeskActRows | DeskActAutoslot | DeskActDrop | DeskActUndrop | DeskActAdd | DeskActSent | DeskActReset;

/** What to weigh the free agents for. */
export type PoolAsk = PoolAskWeek | PoolAskDay | PoolAskDrops | PoolAskReplace;

/** What to read. */
export type ReadAsk = ReadAskPickups | ReadAskMatchup | ReadAskFreeAgents | ReadAskRoster | ReadAskGames;

/** What was read, under the ask's own word. */
export type TerminalRead = TerminalReadMatchup | TerminalReadFreeAgents | TerminalReadRoster | TerminalReadGames | TerminalReadPickups;

/** A write, its players by ESPN id. */
export type WriteOp = WriteOpSwap | WriteOpStart | WriteOpBench | WriteOpDrop | WriteOpAdd | WriteOpIr | WriteOpAuto | WriteOpCancel | WriteOpSet;

/** The write that makes a plan, as the backend's write paths take it. */
export type PlannedWrite = PlannedWriteLineup | PlannedWriteLineups | PlannedWriteTransact | PlannedWriteSchedule | PlannedWriteCancel;

/**
 * Several streamed roster spots to plan together over the days left. Mappings travel as lists of
 * pairs, because their order sets the order of the model's rows.
 */
export interface PlanRequest {
  /** Each spot's player now. */
  holders: PlanStreamer[];
  /** The free agents who could take one. */
  candidates: PlanStreamer[];
  /** The rest of the roster on each day. */
  rest_by_day: RestPlayer[][];
  /** The sport whose slots these are; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /** Each lineup slot and how many the league has. */
  slot_counts: [number, number][];
  /** The adds left; None: no limit. */
  adds?: number | null;
  /**
   * How many more starts the league's limit has room for when the first day begins (`stream_limit`);
   * None: no limit.
   */
  starts_left?: number | null;
  /** The adds each day allows; None: no limit. */
  day_limits?: (number | null)[] | null;
  /** Days before a player the plan drops can hold a spot again. Left out, it reads as 2. */
  rehold_after?: number;
  /** For each position with a limit, the players the spots may hold at it on each day. */
  position_room?: [number, number[]][] | null;
  /** Seconds before a plan is returned as found. Left out, it reads as 10.0. */
  time_limit?: number;
}

/** A player who could hold a spot. */
export interface PlanStreamer {
  player_id: number;
  /** What he is worth on each day if he plays: 0 with no game, or out. */
  values: number[];
  /** The active slots he may fill. */
  eligible: number[];
  /** The first day he can take a spot (waivers clearing); 0 for a spot's player now. */
  available_from?: number;
  /** His default position, for the position limits. */
  position?: number | null;
  /** The days he may not be added. Left out, it reads as []. */
  no_add?: number[];
  /** The days he may not leave his spot; a free agent's are ignored. Left out, it reads as []. */
  kept?: number[];
  /**
   * The chance that he starts on each day, for a pitcher in a league that limits starts
   * (`starts_left`); none without. Left out, it reads as [].
   */
  starts?: number[];
}

/** A player in the rest of the roster on one day. */
export interface RestPlayer {
  player_id: number;
  value: number;
  eligible: number[];
  /** The chance that he starts that day, as a spot's player has it (`PlanStreamer`). */
  starts?: number;
}

/** Who should hold each streamed spot on each day. */
export interface StreamPlan {
  /** Each spot's player now. */
  holder_ids: number[];
  /** `spots[k][d]`: who holds spot k on day d. */
  spots: number[][];
  /** Per spot, its players as runs in day order. */
  stretches: PlanStretch[][];
  /** What the spots' players add to each day's best lineup. */
  day_values: number[];
  /** Their sum. */
  value: number;
  /** The same with the spots' players now kept every day. */
  hold_value: number;
  adds: number;
  /** In day order. */
  switches: PlanSwitch[];
  /** Proven best; false is the best found in the time limit. */
  optimal: boolean;
  /** `marginals[k][d]`: the stretches' values, day by day. */
  marginals: number[][];
  /** Per spot, what its player now would add if kept every day, the other spots as planned. */
  hold_values: number[];
  /** The free agents who could add to a day in a spot, by id. */
  considered: number[];
}

/** One player holding a spot, from day `start` up to `end` (not included). */
export interface PlanStretch {
  player_id: number;
  start: number;
  end: number;
  /**
   * What he adds to each day's best lineup with the other spots' players in it, summed. Two spots
   * competing for one seat can each be worth less than their players are together.
   */
  value: number;
}

/** A spot changing hands: `drop_id` out, `add_id` in, from `day` on. */
export interface PlanSwitch {
  day: number;
  spot: number;
  drop_id: number;
  add_id: number;
}

/** One league, as the backend read it. */
export interface LeagueRequest {
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /**
   * The lineup day we are in (ESPN's, from 3 AM Eastern; in football the Tuesday the week opened on):
   * the first day projected. (YYYY-MM-DD)
   */
  today: string;
  /**
   * The league's points per stat, by the sport's stat keys (basketball's are the engine's, and `min`,
   * `dd` and `td`).
   */
  weights: { [key: string]: number };
  /**
   * Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left
   * out, it reads as {}.
   */
  position_weights?: { [key: string]: { [key: string]: number } };
  /** Every week of the season calendar. */
  weeks: WeekSpan[];
  /**
   * Matchup period -> the calendar weeks it is played over (a two-week playoff round is two). Left
   * out, it reads as {}.
   */
  periods?: { [key: number]: number[] };
  current_matchup: number;
  regular_season_matchups: number;
  playoff_teams: number;
  /** The survivors of each playoff round are paired again by seed. */
  reseed?: boolean;
  /** The league team that is the user's; None when the backend could not tell. */
  mine?: number | null;
  /** ESPN slot name -> count, bench and IR included. */
  roster_slots: { [key: string]: number };
  /**
   * Each NBA team whose game today has started -> the share of it still to play (1 at the tip, 0 once
   * final). None: the current matchup's score is ESPN's settled one, and today counts whole.
   */
  today_left?: { [key: string]: number } | null;
  /** Left out, it reads as []. */
  standings?: Standing[];
  /** Left out, it reads as []. */
  schedule?: Pairing[];
  rosters: RosterIn[];
  /** The free agents read (values and moves price them too). Left out, it reads as []. */
  free_agents?: PlayerIn[];
  /** The seed of the season's runs: the same league on the same day plays the same runs. */
  seed?: number;
  /** Left out, it reads as 10000. */
  runs?: number;
}

/**
 * One week of the season calendar: its number, first day and length in lineup days (basketball's
 * All-Star week is longer; a football week is one, its Tuesday). Which teams play each day comes from
 * the model's schedule, not the calendar.
 */
export interface WeekSpan {
  number: number;
  /** (YYYY-MM-DD) */
  start: string;
  days: number;
}

/** A team's record before the current matchup, as ESPN reports it. */
export interface Standing {
  league_team_id: number;
  team_name: string;
  rank: number;
  wins: number;
  losses: number;
  ties: number;
  points_for: number;
  points_against: number;
}

/**
 * One matchup of the league's schedule: its teams and, once scored, their scores. The current matchup
 * carries the live score (ESPN's settled score plus tonight's so far) when the backend could read it,
 * else the settled score.
 */
export interface Pairing {
  matchup: number;
  home: number;
  /** None: a bye. */
  away?: number | null;
  home_score?: number | null;
  away_score?: number | null;
  /** `home`, `away` or `tie`, once final. */
  winner?: string | null;
}

/** One team's roster. */
export interface RosterIn {
  league_team_id: number;
  team_name: string;
  players: PlayerIn[];
}

/** One player on a roster or among the free agents. */
export interface PlayerIn {
  name: string;
  espn_id?: number | null;
  /** NBA id: how the engine knows him. */
  player_id?: number | null;
  /** His NBA team's tricode as ESPN lists it; the engine's own team wins where it has one. */
  team?: string | null;
  /** The ESPN lineup slots he can start in, by name. Left out, it reads as []. */
  slots?: string[];
  /** The ESPN lineup slot he is in now; None when not known (a free agent). */
  slot?: string | null;
  fallback?: Fallback | null;
}

/**
 * What the backend values a player at when the engine has no projection of him: his stored-stats
 * points per game under the league's scoring, and his chance per game (0 when ESPN lists him OUT or he
 * hasn't played this season, else 1).
 */
export interface Fallback {
  value: number;
  chance: number;
  /** He hasn't played this season, so he plays no games until he does. */
  unplayed?: boolean;
}

/** A league projected: every roster's weeks ahead, the benchmarks, the matchups and the odds. */
export interface LeagueProjection {
  current_matchup: number;
  regular_season_matchups: number;
  playoff_matchups: number[];
  /** The calendar weeks the playoffs are played over. */
  playoff_weeks: number[];
  /** Weeks with games the NBA hasn't set yet. */
  incomplete_weeks: number[];
  /** The median roster's points in a whole week. */
  typical_week: number;
  /** The seasons played out for the odds; 0 once the playoffs are on. */
  simulations: number;
  in_playoffs: boolean;
  benchmarks: Benchmarks;
  /** Best place in the standings first. */
  teams: TeamProjection[];
  matchups: MatchupProjection[];
  /** The engine state it was priced from. */
  engine: EngineState;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** An average week still to come, across the league. */
export interface Benchmarks {
  regular_season: Benchmark;
  playoffs: Benchmark;
}

/**
 * One measure across the league, and where your team stands in it. Null where there is nothing to
 * measure.
 */
export interface Benchmark {
  you: number | null;
  /** 1 is best. */
  rank: number | null;
  median: number | null;
  /** The 25th percentile. */
  low: number | null;
  /** The 75th percentile. */
  high: number | null;
  /** The playoff line: the last playoff place's value. */
  line: number | null;
  best: number | null;
  worst: number | null;
  average: number | null;
  /** The teams measured. */
  teams: number;
}

/** A roster's weeks ahead and its odds. The odds are null once the playoffs are on. */
export interface TeamProjection {
  league_team_id: number;
  team_name: string;
  mine: boolean;
  /** Its place in the league's standings. */
  standing: number | null;
  wins: number;
  losses: number;
  ties: number;
  points_for: number | null;
  points_against: number | null;
  /** Its average whole week still to come in the regular season. */
  regular_season_week: number | null;
  regular_season_rank: number | null;
  /** Its average week in the playoffs. */
  playoff_week: number | null;
  playoff_rank: number | null;
  projected_wins: number | null;
  playoff_odds: number | null;
  title_odds: number | null;
  /** Its chance of each playoff seed, the first seed first. */
  seed_odds: number[];
  players_projected: number;
  /** The names of the players the engine carries no projection for. */
  players_unprojected: string[];
}

/** One matchup of the season: the league's scores once it is final, its projections until then. */
export interface MatchupProjection {
  matchup: number;
  /** The calendar weeks it is played over. */
  weeks: number[];
  /** (YYYY-MM-DD) */
  start: string | null;
  /** (YYYY-MM-DD) */
  end: string | null;
  status: MatchupStatus;
  playoffs: boolean;
  /** Whether one of its weeks has games the NBA hasn't set yet. */
  schedule_incomplete: boolean;
  you: number | null;
  /** 1 is best. */
  rank: number | null;
  median: number | null;
  /** The 25th percentile. */
  low: number | null;
  /** The 75th percentile. */
  high: number | null;
  /** The playoff line: the last playoff place's value. */
  line: number | null;
  best: number | null;
  worst: number | null;
  average: number | null;
  /** The teams measured. */
  teams: number;
  /** Your opponent's name; null when it isn't known yet. */
  opponent: string | null;
  opponent_league_team_id: number | null;
  opponent_score: number | null;
  /** Null until it is final. */
  result: MatchupResult | null;
  /** Your chance to win; null once it is final. */
  win_chance: number | null;
  /** What every roster has or is heading for, in the rosters' order: what the benchmark is of. */
  scores: TeamScore[];
}

/** A roster's points in one matchup. */
export interface TeamScore {
  league_team_id: number;
  /** Its score once it is final; before that, what it has and what the rest is expected to add. */
  score: number;
  /** What of that it has already. */
  so_far: number;
}

/** The engine state an answer was priced from. */
export interface EngineState {
  version: number;
  /** The fantasy day it prices from. (YYYY-MM-DD) */
  as_of: string;
  /** When it was built, in UTC. */
  built_at: string;
  /** The stored snapshot it sat beside. */
  stored_run: string | null;
}

/** Every player in a league priced over a window. */
export interface ValuesRequest {
  league: LeagueRequest;
  /** Left out, it reads as {"key": null, "first": null, "last": null}. */
  window?: WindowIn;
}

/**
 * A window: a preset (`this_week`, `next_4`, `to_playoffs`, `playoffs`, `rest_of_season`), or its
 * first and last matchup, which win over the preset.
 */
export interface WindowIn {
  key?: string | null;
  first?: number | null;
  last?: number | null;
}

/** Every player in the league priced over a window and the rest of the season. */
export interface LeagueValues {
  window: PricedWindow;
  /** The league's last matchup, playoffs included. */
  final_matchup: number;
  /** The last day of the fantasy season. (YYYY-MM-DD) */
  season_end: string | null;
  /** A list per roster, in the request's order, a price per player. */
  rostered: PlayerPrice[][];
  /** In the request's order. */
  free_agents: PlayerPrice[];
  /** How many starters the league seats. */
  starters: number;
  /**
   * Where your team's points come from, against every roster's. Empty when none of the rosters is
   * yours, or yours has nobody on it.
   */
  tracks: PointsTrack[];
  /** Null when none of your starters' tiers holds a player of yours. */
  edge: StartersEdge | null;
  /** Best players first. */
  tiers: Tier[];
  /**
   * The same by what each player adds to his own roster's lineup (`started`): one roster's come to
   * what its lineup scores, so what is ahead or behind here is of the teams' points.
   */
  lineup_tiers: Tier[];
  /** The engine state it was priced from. */
  engine: EngineState;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** The window that was priced, as the league's calendar has it. */
export interface PricedWindow {
  /** The preset that was asked for, if one was. */
  key: string | null;
  first_matchup: number;
  last_matchup: number;
  /** Its calendar weeks. */
  weeks: number[];
  /** Its first day from today on. (YYYY-MM-DD) */
  start: string | null;
  /** (YYYY-MM-DD) */
  end: string | null;
  days: number;
  /** Whether it reaches into the playoffs. */
  playoffs: boolean;
  schedule_incomplete: boolean;
  /** Its weeks with games the NBA hasn't set yet. */
  incomplete_weeks: number[];
}

/** One player priced over the window and the rest of the season. */
export interface PlayerPrice {
  per_game: number;
  team_games: number;
  games: number;
  value: number;
  season_games: number;
  season_value: number;
  /** In his own roster's lineup; None for a free agent. */
  started: number | null;
  window_rank: number;
  season_rank: number;
  projected: boolean;
  unplayed: boolean;
  /** His NBA team, as priced (the engine's where it has one). */
  team: string | null;
}

/** One place a team's points come from: your team's number among every roster's. */
export interface PointsTrack {
  /** `lineup`, `guards`, `forwards`, `centers`, `position`, `bench`, `depth` or `missed`. */
  id: string;
  /** The position a `position` track is about ("QB"), left out of every other one. */
  position?: string | null;
  /** More is better; false for the bench and missed games, where fewer is. */
  higher: boolean;
  you: number;
  median: number;
  /** The playoff line: the Nth best, N the league's playoff spots. */
  line: number;
  best: number;
  worst: number;
  /** 1 = best; teams level with each other share the better rank. */
  rank: number;
  teams: number;
}

/** Your starters' tiers against the league's average, added up. */
export interface StartersEdge {
  /** Your Nth best less the league's average Nth best, over the tiers. */
  total: number;
  /** Tiers where you beat the average, of `tiers`. */
  ahead: number;
  /** Your starters' tiers. */
  tiers: number;
  /** The tier you lead the league by most, when you lead at any. */
  best: number | null;
  /** The tier you trail the league by most, when you trail at any. */
  worst: number | null;
}

/** The league's Nth-best players: every roster's Nth-best window value, and yours among them. */
export interface Tier {
  /** N, from 1. */
  tier: number;
  /** Null when your roster has no Nth player. */
  you: number | null;
  rank: number | null;
  average: number;
  /** Yours less the league's average, as both are shown. */
  vs_average: number | null;
  median: number;
  best: number;
  worst: number;
  /** The rosters with an Nth player. */
  teams: number;
}

/** A move to test against a league. */
export interface MoveRequest {
  league: LeagueRequest;
  move: MoveIn;
}

/** A move named by ESPN ids. `partner` is the league team on the other side of a trade. */
export interface MoveIn {
  /** Left out, it reads as []. */
  give?: number[];
  /** Left out, it reads as []. */
  get?: number[];
  /** Left out, it reads as []. */
  add?: number[];
  /** Left out, it reads as []. */
  drop?: number[];
  partner?: number | null;
  /** The day it counts from; tomorrow when not given. (YYYY-MM-DD) */
  from_day?: string | null;
}

/** A move tested: the league with and without it, for both teams it touches. */
export interface MoveTest {
  /** The day the move counts from. (YYYY-MM-DD) */
  from_day: string;
  move: AppliedMove;
  you: MovedTeam;
  /** The other side of a trade. */
  partner: MovedTeam | null;
  /** Your matchups still to be decided. */
  matchups: MovedMatchup[];
  /** The seasons played out for the odds; 0 once the playoffs are on. */
  simulations: number;
  in_playoffs: boolean;
  /** Weeks with games the NBA hasn't set yet. */
  incomplete_weeks: number[];
  /** The engine state it was priced from. */
  engine: EngineState;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** The move as it was tested, with what the partner had to do to fit it. */
export interface AppliedMove {
  partner_league_team_id: number | null;
  partner_name: string | null;
  give: MovePlayer[];
  get: MovePlayer[];
  add: MovePlayer[];
  drop: MovePlayer[];
  /** Whom the partner drops to fit the trade. */
  partner_drops: MovePlayer[];
  /** Whom the partner picks up into a spot the trade opened. */
  partner_adds: MovePlayer[];
  /** Roster spots the move leaves you. */
  open_spots: number;
}

/** A player in a move. */
export interface MovePlayer {
  name: string;
  espn_id: number | null;
  /** His NBA id. */
  player_id: number | null;
  nba_team: string | null;
  positions: string[];
  /** The ESPN lineup slot he is in; null for a free agent. */
  slot: string | null;
  per_game: number;
  /** His worth over the rest of the fantasy season; null without an ESPN id. */
  season_value: number | null;
  /** His worth over the window searched; null in a move test, which has no window. */
  window_value: number | null;
  /** Whether the engine projects him. */
  projected: boolean;
}

/** A team before and after a move. */
export interface MovedTeam {
  league_team_id: number;
  team_name: string;
  before: Outlook;
  after: Outlook;
  change: OutlookChange;
}

/** A team's average weeks still to come and its odds. */
export interface Outlook {
  regular_season_week: number | null;
  regular_season_rank: number | null;
  playoff_week: number | null;
  playoff_rank: number | null;
  projected_wins: number | null;
  playoff_odds: number | null;
  title_odds: number | null;
}

/**
 * An outlook after a move less the one before it; null where either is. A rank that falls is an
 * improvement.
 */
export interface OutlookChange {
  regular_season_week: number | null;
  regular_season_rank: number | null;
  playoff_week: number | null;
  playoff_rank: number | null;
  projected_wins: number | null;
  playoff_odds: number | null;
  title_odds: number | null;
}

/** One of your matchups before and after a move. */
export interface MovedMatchup {
  matchup: number;
  status: MatchupStatus;
  playoffs: boolean;
  /** The calendar weeks it is played over. */
  weeks: number[];
  /** (YYYY-MM-DD) */
  start: string | null;
  /** (YYYY-MM-DD) */
  end: string | null;
  /** Whether one of its weeks has games the NBA hasn't set yet. */
  schedule_incomplete: boolean;
  /** Your opponent's name; null when it isn't known yet. */
  opponent: string | null;
  opponent_league_team_id: number | null;
  before: MatchupOutlook;
  after: MatchupOutlook;
}

/** How a matchup looks for you. */
export interface MatchupOutlook {
  /** Your projected score. */
  you: number | null;
  /** Its rank in the league; 1 is best. */
  rank: number | null;
  opponent_score: number | null;
  win_chance: number | null;
  /** The projected score of the team you trade with, whoever it plays; null without a trade. */
  partner: number | null;
}

/** The streaming line over a window of a league. */
export interface LineAsk {
  league: LeagueRequest;
  line: LineIn;
}

/**
 * What the line needs beside the league: `players` are your roster's, in the request's order, and
 * `free_agents` the request's free agents, in its order.
 */
export interface LineIn {
  matchups: LineMatchupIn[];
  /** (ESPN slot id, count) in the league's own order, which sets the order of the model's rows. */
  slot_counts: [number, number][];
  /** Left out, it reads as 2. */
  rehold_after?: number;
  max_lanes?: number | null;
  players: LinePlayerIn[];
  free_agents?: LineFreeAgentIn[];
}

/**
 * One matchup of the window: its days (consecutive, ascending) and the adds its lanes may use (None:
 * no limit).
 */
export interface LineMatchupIn {
  days: string[];
  adds?: number | null;
}

/**
 * One of your players, as the line needs him beside the league request's row: the active slots he may
 * fill (ESPN ids), and whether he is locked or on IR.
 */
export interface LinePlayerIn {
  espn_id: number;
  eligible: number[];
  protected?: boolean;
  on_ir?: boolean;
}

/**
 * A free agent a lane could take: his slots, and the first day he can hold a spot when waivers hold
 * him.
 */
export interface LineFreeAgentIn {
  espn_id: number;
  eligible: number[];
  /** (YYYY-MM-DD) */
  available_on?: string | null;
}

/** The streaming line of a window's matchups. */
export interface LeagueLine {
  matchups: MatchupLine[];
  /** The plans it took. */
  solves: number;
  /** Your players, in the roster's order. */
  players: ShownPlayer[];
  /** The engine state it was priced from. */
  engine: EngineState;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One matchup's streaming line: the points a game a pickup is worth to your lineup. */
export interface MatchupLine {
  /** The days planned. */
  days: number;
  /** The adds the lanes could use; None: no limit. */
  adds: number | null;
  /** The team's total with no lanes. */
  base: number;
  /** One per lane count tried, from 1. */
  lanes: LineLane[];
  /** The lanes worth running. */
  worth_running: number;
  /** The pickups' points per game; None with no adds, or nobody picked up. */
  line: number | null;
  /** The bottom of the band; None: no pickup left there. */
  line_low: number | null;
  /** The pickups' expected games behind `line`. */
  games: number;
  /** The same for `line_low`. */
  low_games: number;
  /** Your players whose spots the plan streams. */
  streamed: number[];
  /** Each player of yours and what he adds to your lineup over the rest of the roster. */
  worth: [number, number][];
}

/** The kth lane: who holds it now, what the plan with k lanes totals and what the kth adds to it. */
export interface LineLane {
  lane: number;
  holder: number;
  total: number;
  gain: number;
  /** The adds the plan with k lanes makes. */
  adds: number;
  optimal: boolean;
}

/** One of your players as the line's answer shows him. */
export interface ShownPlayer {
  espn_id: number | null;
  /** His NBA id. */
  player_id: number | null;
  nba_team: string | null;
  per_game: number;
  /** Whether the engine projects him. */
  projected: boolean;
}

/** A search for the trades both sides gain from. */
export interface TradesRequest {
  league: LeagueRequest;
  /** Left out, it reads as {"key": null, "first": null, "last": null}. */
  window?: WindowIn;
  search?: SearchIn;
}

/**
 * The search: your protected players by ESPN id (never offered or dropped), one partner to search
 * alone, the day the trade counts from, how many to keep and value in full. Left out of the body, it
 * is the same as `{}`.
 */
export interface SearchIn {
  /** Left out, it reads as []. */
  protected?: number[];
  partner?: number | null;
  /** (YYYY-MM-DD) */
  from_day?: string | null;
  /** Left out, it reads as 20. */
  kept?: number;
  /** Left out, it reads as 400. */
  valued?: number;
}

/** The trades both sides gain from over a window, best for you first, and each side's own pickups. */
export interface FoundTrades {
  /** The day a trade counts from. (YYYY-MM-DD) */
  from_day: string;
  /** The window's first and last day from then on. (YYYY-MM-DD) */
  start: string | null;
  /** (YYYY-MM-DD) */
  end: string | null;
  days: number;
  trades: FoundTrade[];
  /** The pickups that gain you the most without a trade. */
  free_agent_moves: FreeAgentMove[];
  /** The same for the teams searched. */
  partner_free_agent_moves: PartnerFreeAgentMove[];
  /** Trades looked at, those of them valued in full, and those both sides gain from. */
  tried: number;
  valued: number;
  both_gain: number;
  /** Whether every trade worth valuing was valued. */
  complete: boolean;
  lineups_valued: number;
  /** The engine state it was priced from. */
  engine: EngineState;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A trade both sides gain from. The gains are points over the window, and a week of it. */
export interface FoundTrade {
  /** The players each side gives, such as `2-for-1`. */
  kind: string;
  partner_league_team_id: number;
  partner_name: string;
  give: MovePlayer[];
  get: MovePlayer[];
  /** Whom you pick up into a spot the trade opens, and drop to fit it. */
  add: MovePlayer[];
  drop: MovePlayer[];
  /** The same for the partner. */
  partner_adds: MovePlayer[];
  partner_drops: MovePlayer[];
  you_gain: number;
  them_gain: number;
  you_gain_week: number;
  them_gain_week: number;
}

/** A pickup that gains a team points over the window. */
export interface FreeAgentMove {
  add: MovePlayer;
  /** Null when there is a spot open for him. */
  drop: MovePlayer | null;
  gain: number;
  gain_week: number;
}

/** A pickup another team would gain from. */
export interface PartnerFreeAgentMove {
  partner_league_team_id: number;
  partner_name: string;
  add: MovePlayer;
  /** Null when there is a spot open for him. */
  drop: MovePlayer | null;
  gain: number;
  gain_week: number;
}

/** `POST /v1/boards/daily`: both standard boards, as the Draft lab would show them right now. */
export interface DailyRequest {
  season: string;
  /** The fantasy day (ESPN's, 3 AM ET). (YYYY-MM-DD) */
  today: string;
  /**
   * Whether today is in the regular season: games are then counted from today on, and this season's
   * games fold into every line.
   */
  in_season: boolean;
  /** The whole season, every week, in order. */
  calendar: CalendarWeek[];
  scoring: StandardScoring;
  projections: ProjectionIn[];
  season_rows?: SeasonIn[];
  /** Where each player plays now (`nba.player_profiles`). Left out, it reads as {}. */
  current_team?: { [key: number]: string | null };
  /** The freshest live projection (no older than two days); None prices the board on the blend. */
  live?: LiveIn | null;
}

/**
 * One fantasy week of the season calendar: its number, its first day, and the teams that play on each
 * of its days (the All-Star week is two weeks long). In baseball a team with two games on a day is
 * named twice.
 */
export interface CalendarWeek {
  number: number;
  /** (YYYY-MM-DD) */
  start: string;
  days: string[][];
}

/** The standard league's scoring, from cv-core's vocabulary (`scoring_vocab`). */
export interface StandardScoring {
  /**
   * ESPN's default points weights, in cv-core's order: the points board, and the volume the category
   * board seeds its cohort on.
   */
  weights: [string, number][];
  /** The standard nine categories, each with the makes and attempts of a rate. */
  categories: Category[];
  /**
   * How many regular-season games one fantasy-playoff game counts as; snapped to the steps a drafter
   * can pick. None is the default.
   */
  playoff_weight?: number | null;
}

/**
 * One of a league's categories as the request names it: a counting stat, or a rate with the makes and
 * attempts it is made of.
 */
export interface Category {
  key: string;
  /** Left out, it reads as true. */
  higher_is_better?: boolean;
  numerator?: string | null;
  denominator?: string | null;
  /**
   * What a rate is counted per: 27 for an ERA, which is the earned runs of 27 outs. 1 when it isn't
   * said.
   */
  per?: number;
  /** A second rate that is added to it: slugging, where the first is on-base and the category OPS. */
  plus?: Ratio | null;
}

/** One stat over another, `per` times. */
export interface Ratio {
  numerator: string;
  denominator: string;
  per?: number;
}

/** One player's preseason projection (`nba.player_projections`, source `cv`). */
export interface ProjectionIn {
  player_id: number;
  /** Per game, by canonical key. */
  line: { [key: string]: number };
  projected_gp?: number | null;
  dd_rate?: number | null;
  td_rate?: number | null;
  /** The team of his last qualifying season (the board's stand-in where no profile says). */
  team?: string | null;
}

/** One player's season so far (his newest `nba.player_season_stats` row of the season). */
export interface SeasonIn {
  player_id: number;
  gp: number;
  /** Season totals, by canonical key. */
  totals: { [key: string]: number };
  /** Season fantasy points under the house weights (the stored `fpts`). */
  fpts?: number;
  team?: string | null;
}

/** The morning's live projection. */
export interface LiveIn {
  /** (YYYY-MM-DD) */
  as_of: string;
  rows: LiveRowIn[];
}

/** One player's row of the morning's live projection, as stored. */
export interface LiveRowIn {
  player_id: number;
  /** The team the projection placed him on (`raw.team`). */
  team?: string | null;
  /** His line in a game he plays, per game. */
  line: { [key: string]: number };
  /**
   * `raw.timeline`: `[first day, last day, games, chance, minutes, usage]` per run of his team's
   * games. Read leniently: an entry that can't be read is left out.
   */
  timeline?: unknown;
}

/** The standard league's two boards, points and nine categories, as of today. */
export interface DailyAnswer {
  season: string;
  /** The fantasy day games are counted from. (YYYY-MM-DD) */
  as_of: string;
  in_season: boolean;
  model: string;
  /** The morning of the live projection behind the board; None on the blend. (YYYY-MM-DD) */
  live_as_of: string | null;
  prior_games: number;
  league_size: number;
  rounds: number;
  playoff_weight: number;
  playoff_weeks: number[];
  counts: PoolCounts;
  /** In points-board order. */
  players: BoardRow[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** How the pool was built. */
export interface PoolCounts {
  pool: number;
  live: number;
  blended: number;
  season_only: number;
}

/** One player on both boards. */
export interface BoardRow {
  player_id: number;
  /** live | projection | season: where his line came from. */
  line_source: string;
  team: string | null;
  /** Games played this season; None before opening night. */
  season_gp: number | null;
  points: BoardPlace;
  categories: BoardPlace;
}

/** One player's place on one board. */
export interface BoardPlace {
  rank: number;
  /** The per-game number the board shows: fantasy points, or the 9-cat index. */
  value: number;
  /** What the rank is ordered by. */
  score: number;
  /** The games he is expected to play from here. */
  games: number;
}

/** `POST /v1/boards/standard`: the editor's pool on both standard boards. */
export interface StandardRequest {
  calendar: CalendarWeek[];
  scoring: StandardScoring;
  players: StandardIn[];
}

/** One player as the projections editor holds him. */
export interface StandardIn {
  player_id: number;
  line: { [key: string]: number };
  /** Expected games; None is "nobody projects them" (valued at 65). */
  games?: number | null;
  team?: string | null;
  dd_rate?: number | null;
  td_rate?: number | null;
}

/** Where each player sent ranks in the standard league, on both boards. */
export interface StandardAnswer {
  league_size: number;
  rounds: number;
  playoff_weight: number;
  playoff_weeks: number[];
  /** One per player sent, in the order sent. */
  players: StandardRank[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One projection's place in the standard league, both formats. */
export interface StandardRank {
  player_id: number;
  points_rank: number;
  points_value: number;
  points_season: number;
  category_rank: number;
  category_value: number;
  category_score: number;
  /** Effective games in the standard league. */
  games: number;
}

/** Roster moves to score, and the box scores to score them from. */
export interface LedgerRequest {
  scoring: LedgerScoring;
  /** The last day with box scores (None before the first). (YYYY-MM-DD) */
  stats_through?: string | null;
  games?: LedgerGameIn[];
  moves: LedgerMoveIn[];
}

/**
 * The league's scoring (`cv_core.league_scoring`): its points weights, and its categories when it
 * plays categories.
 */
export interface LedgerScoring {
  format: ScoringFormat;
  /**
   * The weights a points league scores, in the league's order, zeros and rate stats left out. Left
   * out, it reads as [].
   */
  point_weights?: [string, number][];
  /** Left out, it reads as []. */
  categories?: Category[];
}

/** One box score line of a player. */
export interface LedgerGameIn {
  player_id: number;
  /** (YYYY-MM-DD) */
  date: string;
  /** The stat table's columns, by name; the double-double flags are made here. */
  line: { [key: string]: number };
}

/** One move: the day it counted, the last day of that matchup, and its sides. */
export interface LedgerMoveIn {
  /** (YYYY-MM-DD) */
  day: string;
  /** (YYYY-MM-DD) */
  matchup_end?: string | null;
  add?: LedgerAddIn | null;
  drop?: LedgerDropIn | null;
}

/**
 * The added player: his NBA id (None when it isn't known: no games) and the days he sat in an active
 * slot on this team.
 */
export interface LedgerAddIn {
  player_id?: number | null;
  /** Left out, it reads as []. */
  active_days?: string[];
}

/** The dropped player: his NBA id (None when it isn't known: no games). */
export interface LedgerDropIn {
  player_id?: number | null;
}

/** What each move gained over its windows. */
export interface LedgerAnswer {
  /** One per move sent, in the order sent. */
  moves: LedgerWindows[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A move's three windows. */
export interface LedgerWindows {
  day: LedgerWindow;
  matchup: LedgerWindow;
  two_weeks: LedgerWindow;
}

/** One window's result. */
export interface LedgerWindow {
  /** (YYYY-MM-DD) */
  start: string;
  /** (YYYY-MM-DD) */
  end: string;
  complete: boolean;
  add: LedgerSide | null;
  drop: LedgerSide | null;
  net?: number | null;
  edge?: LedgerEdge | null;
}

/** One side of a window: its games and points (a points league) or category totals. */
export interface LedgerSide {
  games: number;
  points?: number | null;
  totals?: { [key: string]: number } | null;
  counted_games?: number | null;
  counted_points?: number | null;
  counted_totals?: { [key: string]: number } | null;
}

/** The categories the add won, lost and tied against the drop. */
export interface LedgerEdge {
  won: string[];
  lost: string[];
  tied: string[];
}

/** One board and the plans asked of it. */
export interface DayRequest {
  /** The board's fantasy day. (YYYY-MM-DD) */
  day: string;
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /** A points league's weights, by the sport's stat keys; none for a category league. */
  weights?: { [key: string]: number } | null;
  /**
   * Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left
   * out, it reads as {}.
   */
  position_weights?: { [key: string]: { [key: string]: number } };
  /** A category league's categories. With neither, every player keeps the backend's value. */
  categories?: Category[] | null;
  rules: BoardRules;
  /** Slot id -> how many the league has. */
  slot_counts: { [key: number]: number };
  players: DayPlayer[];
  /** Dime's pins for the day: locked for the fill. Left out, it reads as []. */
  pinned?: number[];
  /** Players Dime expects to miss the day: out for the fill. Left out, it reads as []. */
  sitting?: number[];
  /** Your limit on a stat in the day's matchup, in a league that has one: a pitching staff's starts. */
  limit?: LimitAhead | null;
  fill?: FillAsk | null;
  ir?: IrAsk | null;
  reaction?: ReactionAsk | null;
}

/**
 * The board's vocabulary, as cv-core spells it (`cv_core.espn_vocab`): the slot ids that score, the
 * bench's and IR's, the slots nothing edits, and which status words are out, may go to IR, and are
 * doubtful.
 */
export interface BoardRules {
  active: number[];
  bench: number;
  ir: number;
  /** Left out, it reads as []. */
  untouchable?: number[];
  out: string[];
  ir_statuses: string[];
  doubtful: string[];
}

/** One player on the board, as ESPN has him. */
export interface DayPlayer {
  /** ESPN id: how the board and its moves name him. */
  player_id: number;
  /** NBA id: how the engine knows him. */
  nba_id?: number | null;
  name: string;
  slot_id: number;
  /** Left out, it reads as []. */
  eligible_slot_ids?: number[];
  has_game: boolean;
  locked?: boolean;
  /** ESPN's `injured` flag: its IR rule. */
  injured?: boolean;
  /** "vs LAL · 7:30 PM", the note on a start. */
  game_note?: string | null;
  /** ESPN's status word. */
  status?: string | null;
  /** Our verdict, where the backend put one on him. */
  verdict?: StatusIn | null;
  /**
   * The backend's value for him (the stored average, or the category value): his worth wherever the
   * engine doesn't price him.
   */
  value?: number;
}

/** Our verdict as the planner's status word, and the one before it (out before doubtful is an upgrade). */
export interface StatusIn {
  status?: string | null;
  previous?: string | null;
}

/** Your side's limit in the matchup a day is in. */
export interface LimitAhead {
  limit: StatLimit;
  /** The matchup's last day: what isn't used by then is lost. (YYYY-MM-DD) */
  last_day: string;
}

/** The most of a stat a side may use in a matchup, and what it has used. */
export interface StatLimit {
  /** The stat, as a player's line names it: a pitcher's starts. */
  stat: string;
  /** The day that begins with this many used, or more, counts none of it. */
  most: number;
  /** Used on the days before today (before the board's day, on a day's board). */
  before: number;
  /** Used today so far: a start does once its game has begun. */
  today?: number;
}

/** Ask for the day's best lineup. */
export interface FillAsk {
  statuses: Statuses;
  /** Plan on `ir_first`'s board (needs the `ir` ask). */
  ir_first?: boolean;
}

/** Ask for the moves to and from IR. */
export interface IrAsk {
  /**
   * Whose statuses say who plays today (one expected to play stays off IR). IR's own moves read ESPN's
   * statuses, since ESPN enforces them.
   */
  playing: Statuses;
}

/** Ask how to cover one player who turned out not to play. */
export interface ReactionAsk {
  trigger_player_id: number;
  statuses: Statuses;
}

/** What was asked of the board, and each player's worth to it. A plan that wasn't asked for is null. */
export interface DayAnswer {
  values: DayValue[];
  fill: DayPlan | null;
  ir: IrAction[] | null;
  reaction: DayPlan | null;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** What a player is worth to the plans: on the board's day, and per game of his team ahead. */
export interface DayValue {
  player_id: number;
  day: number;
  ahead: number;
  /** Priced by the engine (false: the backend's value). */
  projected: boolean;
}

/** Lineup moves for the day, and the players it found no spot for. */
export interface DayPlan {
  moves: DayMove[];
  unfilled: Unfilled[];
  summary: string;
}

/** One player moved between two slots. */
export interface DayMove {
  player_id: number;
  from_slot_id: number;
  to_slot_id: number;
  /** start | bench | shift */
  role: string;
  note: string | null;
}

/** A player with a game the plan could not start. */
export interface Unfilled {
  player_id: number;
  name: string;
  slot_id: number;
  /** no_eligible_slot | slot_holder_locked */
  reason: string;
}

/** A player who should go to IR, or come back from it. */
export interface IrAction {
  /** ir_in (an active or bench slot -> IR) | ir_out (IR -> an open active slot or the bench) */
  kind: string;
  player_id: number;
  /** None when the roster has no spot for the player coming back. */
  move: DayMove | null;
  /** roster_full */
  blocked_reason: string | null;
}

/** `POST /v1/draft/board`. */
export interface DraftRequest {
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  season: string;
  /**
   * The day an in-season board counts from (the backend's rule: after opening night, and not an
   * imported room or one that started before it); None values the preseason. (YYYY-MM-DD)
   */
  first_day?: string | null;
  /** The whole season, every week, in order. Left out, it reads as []. */
  calendar?: CalendarWeek[];
  league: LeagueIn;
  /**
   * The pool before this season's games, in the backend's order. Basketball's only, like
   * `season_rows`: any other sport's players are priced here, and sending some is refused.
   */
  players?: PriorIn[];
  season_rows?: SeasonRowIn[];
  people?: PersonIn[];
  /** Today's injury report, in season: every player not cleared to play. None before it. */
  live_injury?: { [key: number]: string } | null;
  room?: RoomIn;
}

/** The league the room drafts for. */
export interface LeagueIn {
  /** points | categories | roto */
  format: string;
  /** A points league's own weights, in its order. Left out, it reads as []. */
  weights?: [string, number][];
  /**
   * What it pays a position in place of those, by the position's name. Basketball pays every position
   * alike. Left out, it reads as {}.
   */
  position_weights?: { [key: string]: { [key: string]: number } };
  /**
   * ESPN's default points weights: every row's points per game, and the volume a category board seeds
   * its cohort on.
   */
  default_weights: [string, number][];
  categories?: CategoryIn[];
  /** Teams in the draft (the room's pick order, else the league's); None when neither says. */
  league_size?: number | null;
  /** Draftable roster spots (the room's rounds, else the lineup's); None when neither says. */
  rounds?: number | null;
  /**
   * The lineup the room drafts for, in the league's order; empty for a league whose settings never
   * synced. Left out, it reads as [].
   */
  roster_slots?: [string, number][];
  /** Hard caps by primary position. Left out, it reads as {}. */
  position_limits?: { [key: string]: number };
  provider?: string | null;
  /** The league's matchup periods as synced: where its playoffs fall is read off them. */
  matchup_periods?: unknown;
  /** How many regular-season games one playoff-week game counts as; snapped to the steps offered. */
  playoff_weight?: number | null;
}

/** One of the league's categories, with the label the room shows. */
export interface CategoryIn {
  key: string;
  label?: string | null;
  /** Left out, it reads as true. */
  higher_is_better?: boolean;
  numerator?: string | null;
  denominator?: string | null;
  /** What a rate is counted per: 27 for an ERA. Basketball's are all 1. Left out, it reads as 1.0. */
  per?: number;
  /** A second rate that is added to it: slugging, where the category is OPS. Basketball has none. */
  plus?: Ratio | null;
}

/** One player of the pool before this season's games: a projection, else his last season. */
export interface PriorIn {
  player_id: number;
  /** Per game, by canonical key. */
  line: { [key: string]: number };
  /** projection | baseline */
  source: string;
  /** A projection's games; None where nothing projects them. */
  projected_gp?: number | null;
  /** A baseline row's stored points per game; None is worked out from the line. */
  fpts_avg?: number | null;
  dd_rate?: number | null;
  td_rate?: number | null;
  /** The team of his last qualifying season. */
  team?: string | null;
}

/** One player's season so far, per game. */
export interface SeasonRowIn {
  player_id: number;
  gp: number;
  line: { [key: string]: number };
  /** Fantasy points per game under the house weights, as stored. */
  fpts_avg?: number;
  team?: string | null;
}

/** What is on file about one player beside his line. */
export interface PersonIn {
  player_id: number;
  /** Where he plays now (`nba.player_profiles`). */
  current_team?: string | null;
  /** His coarse position in basketball (G, F-C): what a cap falls back to. */
  coarse?: string | null;
  /** ESPN's market snapshot carries him. */
  in_market?: boolean;
  /**
   * ESPN's rank on this league's board: this morning's in season, the snapshot's before. For a recap,
   * that of the day the room was drafted.
   */
  rank?: number | null;
  /**
   * The snapshot's rank. Nothing reads it any more: `rank` is the snapshot's before the season.
   * @deprecated It is going away.
   */
  snapshot_rank?: number | null;
  /** The preseason crowd's average draft position. In season it decides nothing. */
  adp?: number | null;
  /** ESPN's auction value on the same list as `rank`: what the recap prices a pick on. */
  auction?: number | null;
  /** His ESPN primary position (PG ... C, or his sport's own). */
  primary?: string | null;
  /** The lineup slots he can start in, by ESPN's names. */
  slots?: string[] | null;
  /** The market snapshot's injury flag; None is healthy. */
  injury?: string | null;
}

/** The room: who is drafted, by which seat, and whose pick is next. */
export interface RoomIn {
  my_slot?: number | null;
  /** Left out, it reads as []. */
  punts?: string[];
  /** cv | espn: what orders the pick cards. Left out, it reads as "cv". */
  rank_source?: string;
  /** ESPN ranks somebody: without it the cards are ordered by the room score whatever was asked. */
  has_market?: boolean;
  /** One past the last pick made on the clock. */
  front?: number | null;
  /** My next turn, counted from the front. */
  my_next_pick?: number | null;
  /** Drafted by anyone. Left out, it reads as []. */
  picked?: number[];
  /** Drafted by me. Left out, it reads as []. */
  mine?: number[];
  /**
   * My picks of players the database doesn't know yet, by pick number: they fill a slot too. Left out,
   * it reads as [].
   */
  unlisted?: number[];
  /** Seat -> the players it has drafted, every seat. Left out, it reads as {}. */
  seats?: { [key: number]: number[] };
}

/** The room's board: every player valued, the pick cards, and what they were scored on. */
export interface DraftAnswer {
  /** Every valued player, best first (the order `cv_rank` counts). */
  players: DraftPlayer[];
  /** In the order sent. */
  market_only: MarketOnlyOut[];
  recommendations: PickCard[];
  /** What ordered the cards (the room's ask, or cv with no market to order by). */
  rank_source: string;
  /** None in a points league. */
  fit: FitOut | null;
  /** My players in the league's lineup. */
  lineup: DraftLineup;
  congestion: CongestionOut;
  playoffs: PlayoffsOut | null;
  playoff_weight: number;
  in_season: InSeasonOut | null;
  counts: DraftCounts;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One valued player, in big-board order. */
export interface DraftPlayer {
  player_id: number;
  /** His place over the full pool, drafted players included. */
  cv_rank: number;
  /** Not drafted by anyone. */
  available: boolean;
  /** Points per game under the league's weights, or the category index. */
  value: number;
  season_value: number;
  /**
   * His season's value over that of the last starter the league has at his position, before anybody is
   * drafted: what the board is ordered by where no slot takes everybody. Left out in basketball, where
   * it goes by `season_value`.
   */
  over?: number | null;
  /** projection | baseline | season | live */
  value_source: string;
  team: string | null;
  /** Effective games behind the value. */
  season_games: number;
  fpts_avg: number;
  /** Games played this season and points per game in them; None before opening night. */
  season_gp: number | null;
  season_fpts_avg: number | null;
  playoff: PlayoffGames | null;
  market_delta: number | null;
  fit_value: number | null;
  fit_rank: number | null;
  availability: string | null;
  cap_blocked: boolean;
  room_rank: number | null;
  room_score: number | null;
  injury_status: string | null;
  /** Per game in basketball, and over his season in baseball. */
  categories: { [key: string]: number | null } | null;
  category_z: { [key: string]: number } | null;
  score: number | null;
  /** What the live projection read about him, where it priced him. */
  live_parts?: unknown;
}

/** His team's games inside the league's playoff weeks. */
export interface PlayoffGames {
  games: number;
  /** On light nights. */
  light: number;
  per_week: number[];
}

/** A player ESPN ranks that no stat line can value. */
export interface MarketOnlyOut {
  player_id: number;
  team: string | null;
  playoff: PlayoffGames | null;
  availability: string | null;
  cap_blocked: boolean;
  injury_status: string | null;
}

/** One pick card: a candidate with the whole score taken apart. */
export interface PickCard {
  player_id: number;
  primary_position: string | null;
  value: number;
  season_value: number;
  vorp: number;
  score: number;
  /** What ordered the cards: cv | espn. */
  source: string;
  market_rank: number | null;
  cv_rank: number;
  components: PickCardComponent[];
  /** One sentence on what drove the pick; the backend puts his name in front. */
  reason: string;
}

/** One term of a pick card. */
export interface PickCardComponent {
  key: string;
  label: string;
  value: number;
  in_score: boolean;
  detail: string;
}

/** Where the roster stands in each category, against an average team's pace. */
export interface FitOut {
  needs: CategoryNeed[];
  punts: string[];
  pace_source: string;
  seats_drafted: number;
}

/** One category's standing on this roster, and what fit does about it. */
export interface CategoryNeed {
  key: string;
  label: string;
  /** The summed score this roster holds in the category. */
  mine: number;
  /** What an average team holds after the same number of picks. */
  pace: number;
  /** `(pace - mine) / spread`, clamped: positive is behind pace. */
  need: number;
  /** 0 when punted, else `1 + FIT_GAIN x need`. */
  weight: number;
  punted: boolean;
  /** Where this roster stands among the seats, 1 = holds the most; None when they can't be read. */
  my_rank: number | null;
  seats: number | null;
}

/** My drafted players in the league's lineup. */
export interface DraftLineup {
  /**
   * Every slot of the league, the most specific first and the bench last; empty when its lineup isn't
   * known.
   */
  seats: DraftSeat[];
  /** Players no slot is left for. */
  overflow: DraftedPlayer[];
  /** The starting slots still empty. */
  open: OpenSeats[];
  /** My players at each capped primary position. */
  caps: PositionCap[];
}

/** One slot of the league's lineup, and who sits in it. */
export interface DraftSeat {
  slot: string;
  /** None: the slot is open. */
  holder: DraftedPlayer | null;
}

/** A drafted player: by his id, or by my pick that took him when the database doesn't know him yet. */
export interface DraftedPlayer {
  player_id: number | null;
  /** The pick's number, only for a player with no id. */
  pick: number | null;
}

/** The seats still empty at one starting slot. */
export interface OpenSeats {
  slot: string;
  count: number;
}

/** How many of my players are at a capped position, and how many the league allows. */
export interface PositionCap {
  position: string;
  count: number;
  limit: number;
}

/** The roster's own lineup pressure. */
export interface CongestionOut {
  benched_per_week: number;
  benched_season: number;
  sample_weeks: number[];
  season_weeks: number;
  slots: number;
  stacks: StackOut[];
  no_team: number[];
  /** How many candidates the room scored. */
  evaluated: number;
}

/** The roster's players on one NBA team, who play the same nights. */
export interface StackOut {
  team: string;
  count: number;
  player_ids: number[];
}

/** The league's playoff weeks and the games in them. */
export interface PlayoffsOut {
  weeks: number[];
  rounds: number[][];
  label: string;
  source: string;
  weight: number;
  weights: number[];
  games_min: number;
  games_max: number;
  games_mean: number;
}

/** What a board held in season valued differently. */
export interface InSeasonOut {
  /** (YYYY-MM-DD) */
  games_from: string;
  /** What built the values: the live projection's name, or the blend's. */
  model: string;
  /** (YYYY-MM-DD) */
  live_as_of: string | null;
  live_version: string | null;
  /** Players the live projection values. */
  live: number;
  prior_games: number;
  blended: number;
  season_only: number;
  /** Flagged today and not priced for it: hurt since the projection was made. */
  injured_since_projection: number;
}

/** Where the pool's lines came from, in players. */
export interface DraftCounts {
  pool: number;
  projection: number;
  baseline: number;
}

/** `POST /v1/draft/recap`. */
export interface RecapRequest {
  /** The room's facts as its board reads them; `room.my_slot` is my seat. */
  board: DraftRequest;
  picks: RecapPickIn[];
  /**
   * snake | auction: an auction's pick number is a nomination order, so nothing is priced by slot.
   * Left out, it reads as "snake".
   */
  draft_type?: string;
  /**
   * cv | espn: whose pricing grades the seats (the backend's rule about whose board the room is). Left
   * out, it reads as "cv".
   */
  grade_basis?: string;
}

/** One recorded pick. */
export interface RecapPickIn {
  overall_pick: number;
  /** The seat that made it; None in a room that never learned its pick order. */
  slot?: number | null;
  by_me?: boolean;
  /** None for a pick whose player never resolved. */
  player_id?: number | null;
  espn_team_id?: number | null;
  /** What an auction paid. */
  bid?: number | null;
}

/** A finished draft graded: every pick, every seat, and the season the rosters project to. */
export interface RecapAnswer {
  /** In pick order. */
  picks: RecapPick[];
  /** One per seat that made a pick, by seat. */
  seats: RecapSeat[];
  standings: RecapStanding[];
  /** The quantity a seat's grade ranks on, by name. */
  graded_by: string;
  /** The picks that nothing values. */
  unscored: number;
  /** The picks that name no seat. */
  unattributed: number;
  /**
   * The morning of the live projection that priced the pool; None before opening night and on the
   * blend. (YYYY-MM-DD)
   */
  live_as_of: string | null;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One pick, against the pool's board and the market's. */
export interface RecapPick {
  overall_pick: number;
  player_id: number | null;
  /** The team the pool valued him on. */
  team: string | null;
  /**
   * What our board says he is worth: a game of his in basketball, and in baseball his season over that
   * of the last starter at his position. None when nothing values him.
   */
  value: number | null;
  cv_rank: number | null;
  /** ESPN's rank, on the list the room is priced on (`rank` as it was sent). */
  market_rank: number | null;
  adp: number | null;
  /** Our rank less the pick's number: below zero when he lasted past it. */
  surplus_cv: number | null;
  /** The same of his ADP. */
  surplus_market: number | null;
  /** His value less that of the player our board ranks at this pick. None in an auction. */
  value_over_slot: number | null;
  /** ESPN's auction value for him. */
  market_value: number | null;
  /** ESPN's rank less the pick's number. */
  surplus_espn: number | null;
  /** ESPN's auction value for him less that of the player ESPN ranks at this pick. None in an auction. */
  market_value_over_slot: number | null;
  /** ESPN's auction value for him less what was bid. Only in an auction. */
  market_value_over_bid: number | null;
}

/** One seat's draft, summed over its picks. */
export interface RecapSeat {
  slot: number;
  espn_team_id: number | null;
  is_me: boolean;
  picks: number;
  /** Its picks that nothing values. */
  unscored: number;
  total_value: number;
  value_over_slot: number | null;
  /** A to F, on where the seat stands among this room's. */
  grade: string | null;
  /** Its place on what it is graded by, best first; ties share the average place. */
  position: number;
  /** The number of its best pick, by what it is graded by. */
  best_pick: number | null;
  worst_pick: number | null;
  market_value_over_slot: number | null;
  market_value_over_bid: number | null;
  /** Its picks that ESPN has no auction value for. */
  unpriced: number;
}

/** Where one seat's roster stands among the others. */
export interface RecapStanding {
  slot: number;
  /** Empty in a points league, as `h2h` is. */
  categories: CategoryLine[];
  roto_points: number | null;
  roto_rank: number | null;
  /** What its players are worth over the season. Only in a points league, as `value_rank` is. */
  season_value: number | null;
  value_rank: number | null;
  /** The categories it wins in an average matchup; a tie counts half. */
  expected_wins: number | null;
  h2h: H2HCell[];
}

/** One category of a seat's roster, ranked among the seats. */
export interface CategoryLine {
  key: string;
  label: string;
  z_sum: number;
  rank: number;
  roto_points: number;
}

/** A seat's categories against one other seat. */
export interface H2HCell {
  opponent_slot: number;
  won: number;
  lost: number;
  tied: number;
}

/** `POST /v1/draft/mock`. */
export interface MockRequest {
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  session_id: number;
  /**
   * The picks to make, in order: from the front to where the run should stop, the spent ones (keepers,
   * picks already recorded) left out.
   */
  turns: MockTurn[];
  /** Seat -> the players it already holds. Left out, it reads as {}. */
  seats?: { [key: number]: number[] };
  /** Hard caps by primary position. Left out, it reads as {}. */
  position_limits?: { [key: string]: number };
  /**
   * The league's lineup, its bench included. Read only in a sport where no slot takes everybody, for a
   * seat to draft a team that can fill it; the sport's usual one when it isn't sent. Left out, it
   * reads as [].
   */
  roster_slots?: [string, number][];
  /**
   * Each player's primary and coarse position: what a cap counts. And his slots, where `roster_slots`
   * is read.
   */
  people?: PersonIn[];
  /**
   * The market's queue, everyone already drafted left out. None with no market snapshot: the queue is
   * then `board`'s pool in our own order.
   */
  candidates?: MockCandidateIn[] | null;
  /** Everyone already drafted: left out of our own board's queue. Left out, it reads as []. */
  drafted?: number[];
  /** The room's board facts, sent only with no market snapshot. */
  board?: DraftRequest | null;
}

/** One pick to make: its number and the seat on the clock. */
export interface MockTurn {
  overall_pick: number;
  seat?: number | null;
}

/** One draftable player as the seats see him: where the market expects him to go, lower sooner. */
export interface MockCandidateIn {
  player_id: number;
  order_key: number;
}

/** The picks the room's empty seats made. */
export interface MockAnswer {
  picks: MockPick[];
  /** None when every turn was played. */
  stopped: MockStopped | null;
  /** The seats drafted by our own board: there was no market to draft by. */
  by_value: boolean;
  /**
   * The morning of the live projection that priced our own board, when it ordered the queue.
   * (YYYY-MM-DD)
   */
  live_as_of: string | null;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One pick made. */
export interface MockPick {
  overall_pick: number;
  player_id: number;
}

/** A run that stopped before its last turn. */
export interface MockStopped {
  /** The first pick not made. */
  at: number;
  /** cap_blocked | pool_exhausted */
  reason: string;
  /** The seat a cap stop was for. */
  seat: number | null;
}

/** A pool of stat lines to score by category. */
export interface StatsRequest {
  categories: Category[];
  rows: StatsRowIn[];
  matchup?: StatsMatchupIn | null;
}

/** One player of the pool: his line per game, and what orders him among equal scores. */
export interface StatsRowIn {
  id: number;
  line: { [key: string]: number };
  tiebreak?: number;
}

/**
 * The matchup to lean the values toward: every scored category's projected totals, and the games one
 * streamed spot plays over the days left.
 */
export interface StatsMatchupIn {
  margins: MarginIn[];
  games: number;
}

/** One category's projected totals in the matchup, yours and the opponent's. */
export interface MarginIn {
  key: string;
  you: number;
  opp: number;
}

/** The pool scored by category. */
export interface StatsAnswer {
  /** Best first. */
  rows: StatsRow[];
  /** In the categories' order; None without a matchup. */
  weights: CategoryWeight[] | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/**
 * One player scored. `values` are what the desk shows beside the z-scores: a counting stat per game, a
 * rate as a fraction (None with no attempts).
 */
export interface StatsRow {
  id: number;
  values: { [key: string]: number | null };
  z: { [key: string]: number };
  score: number;
  value: number;
  matchup_value: number | null;
}

/** One category's place in the matchup: the margin (positive when you lead) and its weight. */
export interface CategoryWeight {
  key: string;
  margin: number;
  weight: number;
}

/** The free agents of a matchup, to price and put in order. */
export interface StreamRequest {
  mode: StreamMode;
  /** The matchup's first day: the game days count from it. (YYYY-MM-DD) */
  start: string;
  /** The fantasy day: prices run from it. (YYYY-MM-DD) */
  today: string;
  /** The day the list is for (`live_day` is his price on it). (YYYY-MM-DD) */
  on_day: string;
  /** A day's list: its day index (the next one counts on a back-to-back). */
  target_day?: number | null;
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /** A points league's weights (empty for a category league). */
  weights: { [key: string]: number };
  /**
   * Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left
   * out, it reads as {}.
   */
  position_weights?: { [key: string]: { [key: string]: number } };
  /** A category league's categories. */
  categories?: Category[] | null;
  players: StreamFreeAgent[];
  swap?: SwapAsk | null;
  /** Your limit on a stat in the matchup, in a league that has one: a pitching staff's starts. */
  limit?: LimitAhead | null;
  /** With a limit: the players whose starts it is kept for, yours. Left out, it reads as []. */
  staff?: StaffIn[];
}

/** A free agent as the backend reads him. */
export interface StreamFreeAgent {
  espn_id: number;
  nba_id?: number | null;
  /**
   * His team's game days left in the matchup, as day indexes from the matchup's first day (in football
   * a day is a lineup week).
   */
  game_days: number[];
  /** Our stored average under the league's scoring; None when we have none. */
  value?: number | null;
  /** ESPN lists him as a free agent (not on waivers): the swap may pick him up. */
  free_agent?: boolean;
  default_position?: number | null;
}

/** The board's side of the day's swap. */
export interface SwapAsk {
  /** The roster has a seat for a pickup without a drop. */
  open_seat: boolean;
  /** Who may be dropped (idle today, unlocked, off IR and not headed there, not protected). */
  drops: SwapDropIn[];
  /** Every ESPN id on the roster. */
  roster: number[];
  /** ESPN's position limits (`rosterSettings.positionLimits`, those above 0), by default position. */
  limits: { [key: number]: number };
  /** The roster's players by default position. */
  held: { [key: number]: number };
  /** A pickup is worth the drop at this share of the drop's value. */
  ratio: number;
  /**
   * The facts behind the drops were read (`games`, `projected`); without them the board's averages
   * stand and no rest-of-season price is read.
   */
  evidence: boolean;
  /** A recent average on fewer games counts at the higher of itself and the projection. */
  min_games: number;
}

/** A player the swap may drop, with what stands behind his board value. */
export interface SwapDropIn {
  espn_id: number;
  nba_id?: number | null;
  name: string;
  /** His value on the board (the stored average). */
  value: number;
  /** Where that value comes from (`value_source`: "rolling", "baseline", ...); None = no value. */
  source?: string | null;
  /** His games in the board's window (absent: none). */
  games?: number | null;
  /** His season projection on the board's scale. */
  projected?: number | null;
  default_position?: number | null;
}

/** One of your players, whose starts use up the league's limit. */
export interface StaffIn {
  nba_id: number;
  /** His game of the fantasy day has begun: a start in it is among those used. */
  begun?: boolean;
}

/** The free agents priced, best pickup first, and the day's swap. */
export interface StreamAnswer {
  players: Streamer[];
  /** How many the engine priced. */
  priced: number;
  /** The day's swap, when asked; None: no swap today. */
  swap: Swap | null;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A free agent priced, in the list's order. */
export interface Streamer {
  espn_id: number;
  /** Priced by the engine (false: the stored average). */
  projected: boolean;
  /** Expected points on each of his game days, in `game_days`' order. */
  live_values: number[] | null;
  live_week: number | null;
  live_day: number | null;
  /**
   * What one pickup is expected to score, to one decimal: over the games he has left in a week's list,
   * and that day (and the next on a back-to-back) in a day's. The list is in its order.
   */
  score: number;
}

/** One pickup worth making today, and who makes room for him. */
export interface Swap {
  pickup: number;
  /** None when a seat is open. */
  drop: number | null;
  drop_value: number | null;
  drop_basis: SwapBasis | null;
}

/** A board's players, for their rest-of-season prices. */
export interface SeasonRequest {
  /** The fantasy day: the season runs from it. (YYYY-MM-DD) */
  today: string;
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /** A points league's weights (empty for a category league). */
  weights: { [key: string]: number };
  /**
   * Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left
   * out, it reads as {}.
   */
  position_weights?: { [key: string]: { [key: string]: number } };
  /** A category league's categories. */
  categories?: Category[] | null;
  /** NBA ids. */
  players: number[];
  /**
   * Days to price each player on (`nights` in the answer), in order; none leaves the nights out. Left
   * out, it reads as [].
   */
  days?: string[];
}

/** What each player is worth over the rest of the season. */
export interface SeasonAnswer {
  /** In the request's order. */
  players: SeasonPrice[];
  /** How many the engine priced. */
  priced: number;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One player's price over the rest of the season. */
export interface SeasonPrice {
  nba_id: number;
  /** Expected points per game over his team's nights left; None: the engine doesn't price him. */
  per_game: number | null;
  /**
   * With the request's `days`: his expected points on each. Left out when no days were asked or the
   * engine doesn't price him.
   */
  nights?: (number | null)[] | null;
  /** In a sport whose players take turns: what he is on each of `nights`. */
  nights_as?: (NightAs | null)[] | null;
}

/** What a player is on a night, in a sport whose players take turns. */
export interface NightAs {
  /**
   * The kind of player whose slots he is worth it in (`sport::slots::Slots::player_kind`): of
   * baseball's, 0 for the hitters' and 1 for the pitchers'.
   */
  kind: number;
  /** The chance that he starts the game, for a pitcher who is there to start. */
  starts: number;
}

/** A matchup under way, and the roster moves to try on it. */
export interface MatchupRequest {
  /** The matchup's first day: game days and move days count from it. (YYYY-MM-DD) */
  start: string;
  /** The fantasy day: prices run from it. (YYYY-MM-DD) */
  today: string;
  /** The matchup's last day, as a day index. */
  last_day: number;
  /** The sport the league plays; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /** A points league's weights (empty for a category league). */
  weights: { [key: string]: number };
  /**
   * Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left
   * out, it reads as {}.
   */
  position_weights?: { [key: string]: { [key: string]: number } };
  /** A category league's categories. */
  categories?: Category[] | null;
  /** A category league: each side's totals so far, yours and the opponent's. */
  base?: SideTotals[] | null;
  /** The scores so far: yours, the opponent's. */
  current: number[];
  you: SidePlayer[];
  opponent: SidePlayer[];
  /** The players the moves add, by NBA id. Left out, it reads as []. */
  adds?: SidePlayer[];
  /** Left out, it reads as []. */
  moves?: WhatifMoveIn[];
  /**
   * Each side's limit on a stat, yours and the opponent's, in a league that has one: a pitching
   * staff's starts.
   */
  limit?: StatLimit[] | null;
  /** A category league's least of a stat, where it has one: its innings. */
  minimum?: StatMinimum | null;
}

/** A side's totals so far, as the matchup read holds them. */
export interface SideTotals {
  /** Each category's total so far (a rate as a fraction). */
  totals: { [key: string]: number };
  /** The makes and attempts behind the rates, when the read carries them. */
  raw?: { [key: string]: number } | null;
}

/** A player as the projection sees him. */
export interface SidePlayer {
  /** NBA id; None when the provider's player is unmapped (never priced, never moved). */
  player_id?: number | null;
  name: string;
  /** Our stored average per game under the league's scoring. */
  value: number;
  /** The matchup days (0-based from `start`, each a week in football), today on, that his team plays. */
  game_days: number[];
  /** Off IR and not injured: counts toward the projection. Left out, it reads as true. */
  counts?: boolean;
  /**
   * A category league: our stored line per game (stat key -> per game), what each of his games adds
   * when the engine doesn't price them. None adds nothing. With a `limit` it says in any league how
   * much of the limited stat they use.
   */
  line?: { [key: string]: number } | null;
  /**
   * His game on the fantasy day is in progress: the share of it still to play (0 to 1). That game
   * counts for this share of it (what he has scored so far is in the score). None: it counts in full.
   */
  tonight_left?: number | null;
}

/**
 * One roster move: from `day` on, `add` (one of the request's `adds`) is on the roster and `drop` is
 * off it. Either may be absent.
 */
export interface WhatifMoveIn {
  day: number;
  add?: number | null;
  drop?: number | null;
}

/** The least of a stat a side has to reach in a matchup. */
export interface StatMinimum {
  /** The stat, as a player's line names it: a pitcher's outs. */
  stat: string;
  least: number;
  /** What each side has so far: yours, the opponent's. */
  so_far: number[];
  /** The categories a side that ends short of it loses. */
  loses: string[];
}

/** Both sides' projected finals and the chance of winning, with and without the moves. */
export interface MatchupAnswer {
  you: YourFinal;
  /** The opponent's projected final. */
  opponent: number;
  win_chance: WinChance;
  /** In day order, as applied. */
  moves: WhatifMove[];
  /** How many players (both sides and the adds) the engine priced. */
  priced: number;
  players: number;
  /** A category league's totals and records; None in a points league. */
  categories: CategoryFigures | null;
  /** What each side is projected to use of the limited stat, when the request has a limit. */
  limit?: CategoryRow | null;
  /**
   * What each side is projected to end with of the stat it needs the least of, when the request has a
   * minimum.
   */
  minimum?: CategoryRow | null;
  /** The engine state it was priced from. */
  engine: EngineState | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** Your side's projected final, before and after the moves. */
export interface YourFinal {
  before: number;
  after: number;
}

/** The chance the matchup is won; None with nothing scored or projected yet. */
export interface WinChance {
  before: number | null;
  after: number | null;
}

/**
 * A move as applied: who came in and went out, the games that changed hands and what they are expected
 * to score.
 */
export interface WhatifMove {
  day: number;
  add: number | null;
  /** The games the add counts for (0 when he does not count). */
  add_games: number;
  add_points: number;
  drop: number | null;
  /** The games the drop stops counting for. */
  drop_games: number;
  /**
   * What those games were expected to score for you (0 when he does not count: off the projection
   * already, so dropping him takes nothing from it).
   */
  drop_points: number;
}

/** A category league's projected totals and records. */
export interface CategoryFigures {
  /** In the request's order. */
  rows: CategoryRow[];
  /** Your record against the opponent's projected totals, before and after the moves. */
  before: CategoryRecord;
  after: CategoryRecord;
}

/** One category's projected totals: yours before and after the moves, the opponent's. */
export interface CategoryRow {
  key: string;
  you_before: number;
  you_after: number;
  opponent: number;
}

/** Categories won, lost and level. */
export interface CategoryRecord {
  wins: number;
  losses: number;
  ties: number;
}

/** One NBA game: both teams' records and the scores along the way. */
export interface ChanceRequest {
  home: GameSide;
  away: GameSide;
  moments?: ScoreMoment[];
}

/** A side's record this season before the game, and last season's. */
export interface GameSide {
  season: GameRecord;
  last_season?: GameRecord | null;
}

/** Games played and the points scored minus allowed over them, summed. */
export interface GameRecord {
  games: number;
  margin: number;
}

/**
 * One score snapshot: the period (1-4, then overtimes), the clock as the league's feed has it
 * (`PT05M12.00S`), the score, and the status (1 scheduled, 2 in play, 3 final).
 */
export interface ScoreMoment {
  period?: number | null;
  clock?: string | null;
  home_score: number;
  away_score: number;
  status: number;
}

/** The home side's chance of winning, before the tip and at each moment. */
export interface ChanceAnswer {
  /** The home side's expected margin before the tip. */
  expected_margin: number;
  /** The home side's chance before the tip. */
  pregame: number;
  /** The home side's chance at each moment, in the request's order; null where its clock can't be read. */
  chances: (number | null)[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** Players to price over a run of nights. */
export interface LinesRequest {
  /** NBA player ids. */
  players: number[];
  /** The first and last night, both included. (YYYY-MM-DD) */
  start: string;
  /** (YYYY-MM-DD) */
  end: string;
  /**
   * One number per stat of a line (`pts`, `reb`, ...); with them each night carries a value, without
   * them the line itself.
   */
  weights?: { [key: string]: number } | null;
  /** Left out, it reads as "projection". */
  view?: LinesView;
  /**
   * Each night also names the minutes each absent teammate's expected absence adds to his (`owed` on
   * the night) and his minutes with every regular available.
   */
  owed?: boolean;
}

/** What each player is expected to do on each night. */
export interface LinesResponse {
  state: StateRef;
  /** In the order asked. */
  players: PlayerLines[];
}

/** The state an answer was priced against. */
export interface StateRef {
  version: number;
  /** (YYYY-MM-DD) */
  as_of: string;
  built_at: string;
  /** The stored snapshot it was built beside. */
  stored_run: string | null;
  basis: StateBasis;
  /** The morning it stands on, and whether that matched the stored snapshot. */
  morning: MorningRef | null;
}

/** The stored morning a state stands on. */
export interface MorningRef {
  /** The state built as it came in. */
  version: number;
  /**
   * The stored morning's day (a state can be on a later one: the day turns before it is stored).
   * (YYYY-MM-DD)
   */
  as_of: string;
  /** The stored snapshot it was built beside. */
  stored_run: string | null;
  /**
   * Every player's row the same as the stored one, built on the same day: the engine's build is the
   * data platform's. A check on the port, not a gate.
   */
  matched: boolean;
}

/** One player over the range. */
export interface PlayerLines {
  player_id: number;
  /** Why he could not be estimated; when set, nothing else is. */
  absent?: string | null;
  team: string | null;
  /** Each of his team's game nights in the range. */
  nights: ProjectedNight[];
  window: ProjectedWindow | null;
}

/** One of his team's games. */
export interface ProjectedNight {
  /** (YYYY-MM-DD) */
  date: string;
  opponent: string | null;
  /**
   * The injury status standing on the night, as a source states it; none when he carries no tag. From
   * the availability feed and the notes today (`out`); the other statuses arrive with the verdict
   * reads.
   */
  status: string | null;
  /** The chance he plays. */
  chance: number;
  /** His minutes if he plays. */
  minutes: number;
  /** His line if he plays (no weights on the request). */
  line?: StatLine | null;
  /** The line weighted (weights on the request). */
  value?: number | null;
  /** `chance` times `line`, or times `value`. */
  expected_line?: StatLine | null;
  expected_value?: number | null;
  /**
   * With `owed` on the request: the minutes each teammate's expected absence adds to his that night,
   * largest first. They sum to `minutes` less `available_minutes`. A night the morning's projection
   * does not hold (one added since) owes nothing.
   */
  owed?: OwedMinutes[] | null;
  /** With `owed` on the request: his minutes that night were every regular of his team available. */
  available_minutes?: number | null;
}

/** A line by stat name, as stored and as served. */
export interface StatLine {
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  tov: number;
  fgm: number;
  fga: number;
  fg3m: number;
  fg3a: number;
  ftm: number;
  fta: number;
}

/** One teammate's share of the minutes his absence leaves to a player. */
export interface OwedMinutes {
  player_id: number;
  minutes: number;
}

/** The range's totals. */
export interface ProjectedWindow {
  /** His team's games in the range. */
  team_games: number;
  /** The games he is expected to play in it. */
  games: number;
  /** The expected line summed, or the expected value summed. */
  line?: StatLine | null;
  value?: number | null;
}

/** A morning to build. */
export interface MorningRequest {
  season: string;
  /**
   * The day to price from: its games count as played once their lines are in the game log.
   * (YYYY-MM-DD)
   */
  as_of: string;
  /** The builds to answer with, each at most once. Left out, it reads as ["hand"]. */
  notes?: NotesRead[];
  /** Whether to answer with the season as the model reads it. */
  reading?: boolean;
  /** Whether to answer with everything the build read, to be stored beside its rows. */
  inputs?: boolean;
}

/** A morning, built. */
export interface MorningAnswer {
  season: string;
  /** (YYYY-MM-DD) */
  as_of: string;
  /** What every row's `raw.version` says: the coefficients, and the status table read. */
  version: string;
  coefficients: string;
  read: MorningRead;
  /** The season as the model reads it, when asked for. */
  reading?: MorningReading | null;
  builds: MorningBuilds;
  /**
   * Everything the builds read, when asked for: the engine's own document, to be stored whole and
   * handed back to a replay (`replay::saved`).
   */
  inputs?: unknown;
  /** How long reading the tables took, in milliseconds. */
  read_ms: number;
  /** How long the build took, in milliseconds. */
  build_ms: number;
}

/** What the build read, whichever notes it was asked with. */
export interface MorningRead {
  /** This season's box-score lines through the day, and the newest one's date. */
  lines: number;
  /** (YYYY-MM-DD) */
  newest_line: string | null;
  /** Players with a preseason projection, and the source it came from. */
  projected: number;
  prior: string | null;
  /**
   * Players with a standing verdict that carries a chance, and the adopted status table the chances
   * were read from (none: the hand-set ones).
   */
  statuses: number;
  status_table: number | null;
  /** Teams with a game left from the day on. */
  teams_ahead: number;
}

/**
 * The season as the model reads it on the morning, before any note: the same whichever builds are
 * asked for.
 */
export interface MorningReading {
  /**
   * Every player the model holds, in its order: first appearance in the box scores, then the projected
   * players still waiting for a first game.
   */
  players: PlayerRead[];
  /** Each team's regulars, the ones who played its last game first. */
  regulars: { [key: string]: TeamRegular[] };
  /** The games each team has left from the day on, the day's own included unless it is over. */
  games_left: { [key: string]: number };
}

/** One player as the model reads him on the morning. */
export interface PlayerRead {
  player_id: number;
  /** The team the model projects him under. */
  team: string | null;
  /** His games this season. */
  games_played: number;
  /**
   * His established minutes a game: this season's, with his preseason projection counted as five games
   * more. What makes a regular, and what a teammate's absence is weighed by.
   */
  usual_minutes: number;
  /** The minutes of his last games this season, five at most, oldest first. */
  last_minutes: number[];
  /** His team's games he has missed in a row (0: he played its last one). */
  missed_in_a_row: number;
  /** Projected, and yet to play this season. */
  not_yet_played: boolean;
}

/**
 * One of a team's regulars: a player established at twenty minutes a game or more. He is one of the
 * reading's `players`, read under this team, and says of him what that record says: the data platform
 * refuses a reading where the two differ.
 */
export interface TeamRegular {
  player_id: number;
  usual_minutes: number;
  missed_in_a_row: number;
  not_yet_played: boolean;
}

/** The builds asked for. */
export interface MorningBuilds {
  hand?: MorningBuild | null;
  analyst?: MorningBuild | null;
}

/** One build of the morning. */
export interface MorningBuild {
  /** Every projected player's row, in the order the model holds its players. */
  rows: ProjectionRow[];
  /** The season notes read, how many of them are in force, and how many are the analyst's. */
  notes: number;
  notes_in_force: number;
  analyst_notes: number;
  /** Players with something known about an absence, the notes' games parts laid over the feed. */
  known_absences: number;
}

/** One player's projection as his `nba.player_projections` row (less `pipeline_run_id`). */
export interface ProjectionRow {
  player: number;
  season: string;
  source: string;
  /** (YYYY-MM-DD) */
  as_of_date: string;
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  tov: number;
  fgm: number;
  fga: number;
  fg3m: number;
  fg3a: number;
  ftm: number;
  fta: number;
  min: number;
  projected_gp: number;
  raw: ProjectionRaw;
}

/** What the row keeps in `raw`. */
export interface ProjectionRaw {
  version: string;
  games: number;
  team: string | null;
  /** Per minute over the rest of the season. */
  rates: StatLine;
  /** Per minute now, when the coefficients have it. */
  near?: StoredNear | null;
  /** The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage. */
  timeline: [string, string, number, number, number, number][];
  parts: ProjectionParts;
  prior: string | null;
}

/**
 * What he does per minute on the row's own day, counting half as much every `half_life_days` after it,
 * where the season's rates take over.
 */
export interface StoredNear {
  rates: StatLine;
  half_life_days: number;
}

/** What each part of the model read, kept on the stored row for the reasons shown later. */
export interface ProjectionParts {
  games_played: number;
  season_minutes: number | null;
  recent_minutes: number | null;
  prior_minutes: number | null;
  prior_games: number | null;
  missing_so_far: number | null;
  missing_ahead: number | null;
  slope: number | null;
  streak: number;
  not_yet_played: boolean;
  team_games_left: number;
  note?: NotePart | null;
  known?: KnownPart | null;
}

/** The season note whose role part was priced. */
export interface NotePart {
  id: number;
  kind: string;
  minutes: number | null;
  usage: number | null;
  /** (YYYY-MM-DD) */
  until: string | null;
  depends_on: number | null;
  /** His team's games it covers. */
  games: number;
  /** The last day it is more likely than not still holding. (YYYY-MM-DD) */
  through: string | null;
}

/** What was known about his absence, and the note it was read from. */
export interface KnownPart {
  out_next: boolean;
  out_for_season: boolean;
  /** (YYYY-MM-DD) */
  return_date: string | null;
  note?: number | null;
}

/** One player, and the note to try on him. */
export interface TryRequest {
  season: string;
  /** (YYYY-MM-DD) */
  as_of: string;
  /**
   * Whether "as he stands" reads the analyst's notes under the ones written by hand, as the projection
   * everybody is shown does once the analyst is live.
   */
  analyst_notes?: boolean;
  player_id: number;
  /** Left out: he is priced with no note at all. */
  note?: TriedNote | null;
}

/** A season note as the data platform stores it, or as the projections editor would save it. */
export interface TriedNote {
  /** When it was saved, or would be, Eastern wall-clock time. */
  written: string;
  /** (YYYY-MM-DD) */
  review_date: string;
  /** Minutes a game while its role part holds. */
  minutes?: number | null;
  /** His share of the offense against his usual one while it holds. */
  usage?: number | null;
  /** The season is written off. */
  out_for_season?: boolean;
  /** The likely first game back: out until then. (YYYY-MM-DD) */
  return_date?: string | null;
  /** The minutes and usage hold through this day... (YYYY-MM-DD) */
  until_date?: string | null;
  /** ... or until this teammate plays again, whichever comes first. */
  depends_on?: number | null;
}

/** One player before and after a note. */
export interface TryAnswer {
  player_id: number;
  /** (YYYY-MM-DD) */
  as_of: string;
  /**
   * As he stands this morning. None: the model does not project him (no game this season and no
   * preseason projection).
   */
  before: PreviewSide | null;
  /** With the note in the request, or with none at all. */
  after: PreviewSide | null;
  /** How the tried note stands this morning. None: no note was tried. */
  standing: NoteStanding | null;
  /** How long reading the tables took, in milliseconds. */
  read_ms: number;
  /** How long the build took, in milliseconds. */
  build_ms: number;
}

/**
 * One side of a preview: the line in a game he plays, the games he is expected to play from the day on
 * (unrounded), and the runs of alike games the two are averaged over.
 */
export interface PreviewSide {
  /** Per game over the rest of the season. */
  line: StoredLine;
  /** The games he is expected to play. */
  games: number;
  /** The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage. */
  timeline: [string, string, number, number, number, number][];
}

/** The stored line: per game when he plays, minutes included. */
export interface StoredLine {
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  tov: number;
  fgm: number;
  fga: number;
  fg3m: number;
  fg3a: number;
  ftm: number;
  fta: number;
  min: number;
}

/** How a note stands on a morning, as the editor shows it. */
export interface NoteStanding {
  /** `in_force`, `review_due` or `ended`. */
  state: string;
  /** Its return date, or written-off season, still applies. */
  games: boolean;
  /** Its minutes and usage still apply. */
  role: boolean;
  /** Why a part, or all of it, no longer does. */
  reasons: string[];
}

/** A night to score, on the rows of one morning. */
export interface ScoreRequest {
  /** The morning the rows were stored on. (YYYY-MM-DD) */
  as_of: string;
  /** The night to judge them on: that day or a later one. (YYYY-MM-DD) */
  game_date: string;
  /** What a stat is worth in points. */
  weights: { [key: string]: number };
  players: ScoredPlayer[];
  /**
   * Sent: the steps of every line are worked out too, which takes the morning's build seven times
   * over.
   */
  steps?: StepsOf | null;
}

/** One player whose team played that night: his stored row, and what he did. */
export interface ScoredPlayer {
  player_id: number;
  line: StoredLine;
  raw: ScoredRow;
  age?: number | null;
  average?: SeasonAverage | null;
  /** His box score. Left out: he did not play. */
  had?: StoredLine | null;
}

/**
 * The parts of a row's `raw` that price a day, and what it says of the morning he was priced on. A
 * stored row holds more, and older ones less: only the first three are always there.
 */
export interface ScoredRow {
  version: string;
  rates: StatLine;
  /** The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage. */
  timeline: [string, string, number, number, number, number][];
  near?: StoredNear | null;
  parts?: ScoredParts;
}

/** How he stood that morning, from the row's `parts`. */
export interface ScoredParts {
  /** His games this season. */
  games_played?: number | null;
  /** His team's games he had missed in a row. */
  streak?: number | null;
}

/** His average so far this season, as of that morning. */
export interface SeasonAverage {
  games: number;
  line: StoredLine;
}

/** Which season's tables a morning is put together from when its inputs were not saved. */
export interface StepsOf {
  season: string;
}

/** How the morning's projections did on the night. */
export interface ScoreAnswer {
  /** (YYYY-MM-DD) */
  as_of: string;
  /** (YYYY-MM-DD) */
  game_date: string;
  /** What the rows were built with (`raw.version`): one, unless a morning was stored in parts. */
  versions: string[];
  players: number;
  played: number;
  score: NightScore;
  /** What the lists of a line hold, in order. */
  figures: string[];
  /** Null when they were not asked for, or could not be worked out (`no_steps` says why). */
  steps: NightSteps | null;
  no_steps: string | null;
  /** Every player sent, in the request's order. */
  nights: ScoredNight[];
}

/** A night's score. */
export interface NightScore {
  points: Misses;
  minutes: Misses;
  /** The line at the minutes he turned out to play: what it misses by per minute. */
  points_at_his_minutes: Misses;
  stats: { [key: string]: Misses };
  against_average: { [key: string]: AgainstAverage };
  chance: ChanceTotals;
  chance_bins: ChanceBin[];
  groups: ScoreGroup[];
}

/**
 * A measure summed over the lines it was read on: what was said, what happened, the size of each miss
 * and its square.
 */
export interface Misses {
  n: number;
  said: number;
  had: number;
  off: number;
  squared: number;
}

/** The line and his season's average, over the same players. */
export interface AgainstAverage {
  said: Misses;
  average: Misses;
}

/** The chance to play summed: what was said, how many played, and the squared gaps. */
export interface ChanceTotals {
  n: number;
  said: number;
  played: number;
  squared: number;
}

/** The chances said from `from` up to the next bin's. */
export interface ChanceBin {
  from: number;
  n: number;
  said: number;
  played: number;
  squared: number;
}

/** The players alike in one way, and how the engine did on them. */
export interface ScoreGroup {
  /** `minutes` (said), `age`, `games` (played this season) or `missed` (in a row, that morning). */
  by: string;
  key: string;
  points: Misses;
  minutes: Misses;
  chance: ChanceTotals;
}

/**
 * The night's lines after each step, summed over the players who played, a list of `figures` a step.
 * Where the last step ends is today's model on that morning: what was said that day can differ.
 */
export interface NightSteps {
  steps: LineStep[];
  said: number[][];
  /** The squares of the misses left after it. */
  squared: number[][];
}

/** One player's night, for the list of what was said and what happened. */
export interface ScoredNight {
  player_id: number;
  chance: number;
  minutes: number;
  points: number;
  /** Null: he did not play. */
  had_minutes: number | null;
  had_points: number | null;
  /** The whole line, and what he did, in the order of the answer's `figures`. */
  line: number[];
  had: number[] | null;
  /** The line after each of the answer's `steps`. Null: not asked for, or the morning has none for him. */
  steps: number[][] | null;
}

/**
 * How some season notes stand on a morning. The data platform stores the notes and sends the ones it
 * asks about; when each player last played is read here.
 */
export interface StandingRequest {
  season: string;
  /** The morning they are read on: a game of that day counts as played once it is over. (YYYY-MM-DD) */
  as_of: string;
  notes: AskedNote[];
}

/** A stored note to be told how it stands. */
export interface AskedNote {
  player_id: number;
  note: TriedNote;
}

/** How the notes asked about stand, in the order they were asked about. */
export interface StandingAnswer {
  /** (YYYY-MM-DD) */
  as_of: string;
  standings: NoteStanding[];
}

/** The samples of the last weeks to fit the chance behind each injury status on. */
export interface StatusFitRequest {
  samples: StatusSample[];
}

/** One player on one game date: the status he had that morning, and whether he played. */
export interface StatusSample {
  player_id: number;
  /** (YYYY-MM-DD) */
  game_date: string;
  status: string;
  played: boolean;
}

/**
 * The chance behind each status, by role (`regular` and `other`), and how it did against the hand-set
 * ones.
 */
export interface StatusFit {
  /** Role, then status, to the chance he plays. A status that too few had is not in it. */
  chances: { [key: string]: { [key: string]: number } };
  /** Role, then every status seen. */
  samples: { [key: string]: { [key: string]: StatusSeen } };
  /**
   * The players it was scored on, and both scores on them: how far off the hand-set chances were, and
   * these. None: there was nobody to score it on.
   */
  test_players: number;
  brier_fixed: number | null;
  brier_fitted: number | null;
  /** It beat the hand-set chances, and there is a number in it: mornings may price on it. */
  adopted: boolean;
}

/** How many players had a status, and how many of them played. */
export interface StatusSeen {
  players: number;
  played: number;
}

/** What a refit is asked with (`POST /v1/refit`): the facts of the seasons are in the tables. */
export interface RefitRequest {
  /** The seasons to fit on (`2023-24`), two or more. */
  seasons: string[];
  /**
   * What each stat is worth in points: the scoreboard's points are counted in them. The fit itself
   * counts every stat alike.
   */
  weights: { [key: string]: number };
  /** The preseason projection's own coefficients: a past season's is made again on them. */
  preseason: CoefficientsDoc;
}

/** Everything fitted or chosen, as the data platform's coefficients file names it. */
export interface CoefficientsDoc {
  version: string;
  /**
   * Bucket (`exp1`..`exp3`, `age22`..`age37`) -> a factor per stat and the minutes delta under `MPG`.
   * Anything else a step carries (the fit's sample size) is not read.
   */
  curve: { [key: string]: { [key: string]: number } };
  gp_beta: number[];
  weights: number[];
  reg_minutes: number;
  reg_games: number;
  gp_mean: number;
  gp_shrink: number;
  espn_weight: number;
  rookie_gp_mean: number;
}

/** The model's numbers fitted again, and how they did on seasons they had not seen. */
export interface Refit {
  /**
   * The coefficients this build of the engine carries. The version is worth something only as long as
   * the engine still carries these.
   */
  base: string;
  /** The coefficients that were live, which it started from and was held to. */
  held_to: string;
  /** The coefficients it comes to, whole: the engine's own document, to be stored as it is. */
  weights: unknown;
  /** Every number that moved, the furthest first. */
  moved: MovedNumber[];
  seasons: string[];
  /** The nights priced on their own morning, and the lines of players who played on them. */
  nights: number;
  lines: number;
  verdict: IdeaVerdict;
  /**
   * Whether it may go live: better at something, and worse at nothing and for no group of players by
   * more than 0.2%.
   */
  passes: boolean;
  /** Each season on the numbers the other seasons ask for, held to the live ones. */
  board: BoardMark[];
  groups: GroupMark[];
}

/** One number of the model that a refit moved. */
export interface MovedNumber {
  /** Where it sits in the coefficients: `minutes.half_life`. */
  name: string;
  /** In the coefficients it was held to. */
  was: number;
  /** In the ones it comes to. */
  now: number;
  /** How far that is, in steps: 1 is as far as the number could reasonably have been off by. */
  steps: number;
}

/** One line of the board: an idea held to the model it was tried on. */
export interface BoardMark {
  when: BoardWhen;
  figure: BoardFigure;
  /** How the base and the idea read. */
  base: number;
  idea: number;
  /** How much better the idea reads, as a share of the base: below 0 is worse. */
  gain: number;
  /** How far luck alone moves that share: one standard error. */
  noise: number;
  /** The seasons it is better in. */
  better: number;
  /** The seasons it is worse in. In one where it changes nothing it is neither. */
  worse: number;
  /** How many seasons both were scored on. */
  seasons: number;
  reads: BoardReads;
}

/** The morning's points again, for the players alike in one way (`scorecard::Group`). */
export interface GroupMark {
  by: string;
  key: string;
  /** How the base and the idea read. */
  base: number;
  idea: number;
  /** How much better the idea reads, as a share of the base: below 0 is worse. */
  gain: number;
  /** How far luck alone moves that share: one standard error. */
  noise: number;
  /** The seasons it is better in. */
  better: number;
  /** The seasons it is worse in. In one where it changes nothing it is neither. */
  worse: number;
  /** How many seasons both were scored on. */
  seasons: number;
  reads: BoardReads;
}

/** What a trial is asked with (`POST /v1/refit/trial`): the facts of the nights are in the tables. */
export interface TrialRequest {
  /** The refit's number in `nba.model_versions`. */
  version: number;
  /** The season of the nights (`2026-27`). */
  season: string;
  /** The nights since it was made that are over. One whose morning was not saved is passed over. */
  nights: string[];
  /** What each stat is worth in points: the points are counted in them. */
  weights: { [key: string]: number };
}

/** How a refit did beside the numbers in force. */
export interface Trial {
  /** The refit's coefficients, as the engine names them once they are in force. */
  version: string;
  /** The coefficients in force, which it was held to. */
  held_to: string;
  /** The nights both were scored on, and how many it takes. */
  nights: string[];
  takes: number;
  /** The lines of players who played on them. */
  lines: number;
  /**
   * Points, minutes and the chance to play, each priced that morning. Empty after one night, which
   * says nothing of how far luck moves them.
   */
  board: BoardMark[];
  outcome: TrialOutcome;
}

/**
 * Why the engine is asked to price again. gofer's event bus sends the events it is for, and a durable
 * flow says only that it asks. Every call is answered alike (a new stored morning is built and
 * compared, anything else reruns on the day as it stands), so what is sent is only counted and named
 * in the log.
 */
export interface RerunRequest {
  /** Whose prices: each sport has its own tables and its own state. Left out, it reads as "nba". */
  sport?: Sport;
  trigger?: string | null;
  events?: RerunEvent[];
}

/** An event a rerun is for, by its kind. */
export interface RerunEvent {
  kind?: string | null;
}

/** What came of asking the engine to price again. */
export interface RerunAnswer {
  /** Whether the engine has new prices to answer from. gofer has the night's kept when it does. */
  new_prices: boolean;
  /** Why nothing was done: the engine is off. */
  skipped?: string | null;
  refreshed?: Refreshed | null;
  /** The state the engine answers from now. */
  state?: StateRef | null;
  /** How many events were sent. */
  events: number;
  ms?: number | null;
}

/**
 * A newly stored morning, built beside it and compared (`matched` false when the day had already
 * turned past it: nothing to compare).
 */
export interface RefreshedMorning {
  outcome: "morning";
  matched: boolean;
}

/**
 * Rebuilt from what the tables hold now: `players` rows moved, `teams` had nights or opponents change,
 * or the day turned (`as_of`).
 */
export interface RefreshedRerun {
  outcome: "rerun";
  players: number;
  teams: string[];
  /** (YYYY-MM-DD) */
  as_of: string;
}

/** Rebuilt, and nothing moved: no new state. */
export interface RefreshedUnchanged {
  outcome: "unchanged";
}

/** The stored snapshot was being replaced while it was read: nothing built (ask again). */
export interface RefreshedReplaced {
  outcome: "replaced";
}

/** No snapshot stored yet, so nothing to build on. */
export interface RefreshedNoSnapshot {
  outcome: "no_snapshot";
}

/** Nothing to say: the whole list is the answer. */
export interface ExperimentsRequest {
}

/** Every idea and every run. */
export interface ExperimentsAnswer {
  /** The coefficients this build prices on. */
  model: string;
  /** In the order of the file. */
  ideas: ListedIdea[];
  earlier: EarlierIdea[];
}

/** One idea as the route tells it. */
export interface ListedIdea {
  id: string;
  name: string;
  /**
   * What a live part is called inside its step, the step, and the piece of the coefficients' version
   * that changed when it was adopted (`near` for `near-2026-12-20`).
   */
  short: string | null;
  why: string;
  kind: IdeaKind;
  step: LineStep | null;
  part: string | null;
  /** (YYYY-MM-DD) */
  since: string | null;
  aim: IdeaAim;
  needs: string | null;
  /** The sets of values a run tries. */
  variants: number;
  /** The newest first. */
  runs: IdeaRun[];
}

/** One run of an idea. */
export interface IdeaRun {
  idea: string;
  /** (YYYY-MM-DD) */
  on: string;
  /** The coefficients it was held to. */
  model: string;
  seasons: string[];
  /** The nights priced on their own morning, and the lines of players who played on them. */
  nights: number;
  lines: number;
  /** The sets of values it was tried with. */
  variants: number;
  /** The best of them over every season: what would go live. */
  values: { [key: string]: number };
  /** The seasons whose values, picked on all the others, were those too. */
  agreed: number;
  verdict: IdeaVerdict;
  /** Each season on the values the other seasons picked. */
  board: BoardMark[];
  groups: GroupMark[];
}

/**
 * An idea measured before the scoreboard: a correction to the next game's line, sized on the seasons
 * before the one it was scored on.
 */
export interface EarlierIdea {
  group: string;
  name: string;
  /** How much smaller the typical miss was with it, as a share, and the range luck leaves. */
  gain: number;
  low: number;
  high: number;
}

/**
 * The whole question: the season ahead by the year it starts in, and every fact the model reads. The
 * order of `history` is kept: players as they first appear, each one's seasons as sent.
 */
export interface PreseasonRequest {
  target: number;
  coefficients: CoefficientsDoc;
  history: HistoryRow[];
  espn: EspnLine[];
  adjustments: Adjustment[];
  /** Who is in the league now. A retired player keeps his history and gets no projection. */
  roster: number[];
}

/** One regular season's totals for a player (`nba.player_history`), as sent. */
export interface HistoryRow {
  player_id: number;
  /** The year the season starts in. */
  season: number;
  gp: number;
  minutes: number;
  /** The line's stats plus `dd2` and `td3`; one left out is 0. */
  totals: { [key: string]: number };
  age?: number | null;
  /** The year he entered the league. */
  from_year?: number | null;
}

/** ESPN's projection for the target season, per game. */
export interface EspnLine {
  player_id: number;
  /** The twelve stats of a stored line; one left out is 0. */
  per_game: { [key: string]: number };
  minutes?: number | null;
  games?: number | null;
}

/** A curated change, already resolved to numbers by the caller. */
export interface Adjustment {
  player_id: number;
  /** The stored row's id; none for a change being tried. */
  id?: number | null;
  minutes?: number | null;
  games?: number | null;
  /** The games his team plays on or after his return date, when one is set. */
  games_available?: number | null;
  usage?: number | null;
  /** Multipliers on single stats of the line. Left out, it reads as {}. */
  rates?: { [key: string]: number };
}

/**
 * The whole answer. `players` and `skipped` are, between them, the roster asked about, each player
 * once: a caller can tell a whole answer from a part of one without the model.
 */
export interface PreseasonAnswer {
  target: number;
  /** The coefficients' version: every stored row carries it. */
  version: string;
  players: PreseasonPlayer[];
  skipped: number[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One player of the answer: his three stages, and what the published one was built from. */
export interface PreseasonPlayer {
  player_id: number;
  statistical: PreseasonLine | null;
  blended: PreseasonLine;
  final: PreseasonLine;
  age: number | null;
  seasons: number[] | null;
  espn_weight: number | null;
  adjustment_id: number | null;
}

/** A stage as it is answered: the figures unrounded, the line's stats under their names. */
export interface PreseasonLine {
  minutes: number;
  games: number;
  /** Each stat a game, by its name. */
  per_game: { [key: string]: number };
  /** Double-doubles a game. */
  dd_rate: number;
  /** Triple-doubles a game. */
  td_rate: number;
}

/** One team's week: its facts and the what-ifs asked of them. */
export interface WeekRequest {
  /**
   * Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null},
   * "live": null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
   */
  facts?: WeekFacts;
  /**
   * Left out, it reads as {"view_day": null, "mode": "espn", "staged": {}, "dropping": [], "incoming":
   * [], "held": []}.
   */
  ask?: WeekAsk;
  /** Also lay the week out for the terminal. */
  terminal?: TerminalAsk | null;
  /**
   * The market's free agents for the week: with `market`, the terminal's layout names them among its
   * players (`marketReady`), for an `add` to name. Left out, it reads as [].
   */
  pool?: MarketFreeAgent[];
  market?: boolean;
}

/**
 * Everything the week reads: the matchup's days, tonight's live overlay (or the plain matchup when
 * live could not answer), ESPN's board for today and for each later day, and our verdicts.
 */
export interface WeekFacts {
  /**
   * The sport the league plays; basketball when it isn't said. Read for a week with no board: a board
   * says its own. Left out, it reads as "nba".
   */
  sport?: Sport;
  /**
   * `GET /matchups/week/{team}`: every day of the period for both sides. Left out, it reads as
   * {"matchup_period": 0, "days": [], "final": null}.
   */
  week?: WeeklyMatchup;
  /** `GET /matchups/live/{team}`: both rosters with tonight's box scores and the official score. */
  live?: Matchup | null;
  /**
   * `GET /matchups/current/{team}`: the same rosters without the live overlay, read only when live
   * failed.
   */
  matchup?: Matchup | null;
  /**
   * ESPN's board for each day by day index (`GET /teams/{team}/lineup`, today's and the later days');
   * None for a day not read. Omitted (Yahoo, the demo): today's roster stands for every day.
   */
  boards?: (LineupState | null)[] | null;
  /**
   * The day index of ESPN's today, when it falls in this week: its board anchors the lineup (slots,
   * eligibility). Without it, the first day read does.
   */
  today_day?: number | null;
  /** Our availability verdicts on both rosters over the days left. Left out, it reads as []. */
  verdicts?: Verdict[];
}

/** Every day of the matchup period, for both sides. */
export interface WeeklyMatchup {
  matchup_period?: number;
  /** Left out, it reads as []. */
  days?: DailyMatchup[];
  /** How a finished week ended: its names, scores and categories, with no live or current matchup. */
  final?: WeekFinal | null;
}

/** One day of the matchup, for both sides. */
export interface DailyMatchup {
  /** YYYY-MM-DD */
  date?: string;
  /** "past", "today" or "future". */
  day_type?: string;
  /** "Mon" */
  day_of_week?: string;
  day_index?: number;
  /** Left out, it reads as {"team_name": "", "total_fpts": null, "roster": [], "roster_source": null}. */
  your_team?: DailyTeam;
  /** Left out, it reads as {"team_name": "", "total_fpts": null, "roster": [], "roster_source": null}. */
  opponent_team?: DailyTeam;
}

/** One side's day. */
export interface DailyTeam {
  team_name?: string;
  total_fpts?: number | null;
  /** Left out, it reads as []. */
  roster?: DayEntry[];
  /** "snapshot", "provider_history" or "current". */
  roster_source?: string | null;
}

/**
 * One player on one side's day: a finished day's box score (`had_game`) or a later day's schedule
 * (`has_game`). Both kinds share this one shape; `had_game` tells them apart.
 */
export interface DayEntry {
  player_id?: number;
  /** The id our own tables know him by: his NBA id, or in football his ESPN one. */
  nba_player_id?: number | null;
  name?: string;
  team?: string;
  position?: string;
  /** Set on a finished day's entry only. */
  had_game?: boolean | null;
  lineup_slot_id?: number | null;
  injury_status?: string | null;
  fpts?: number | null;
  pts?: number | null;
  reb?: number | null;
  ast?: number | null;
  stl?: number | null;
  blk?: number | null;
  tov?: number | null;
  min?: number | null;
  fgm?: number | null;
  fga?: number | null;
  fg3m?: number | null;
  fg3a?: number | null;
  ftm?: number | null;
  fta?: number | null;
  /** His box score in a sport other than basketball: "pass_yds", "rush_td". */
  stats?: { [key: string]: number };
  /** Set on a later day's entry only. */
  has_game?: boolean | null;
  opponent?: string | null;
  game_time_et?: string | null;
  /** YYYY-MM-DD: the date his game is on, where a day covers more than one. None: the day's own. */
  game_date?: string | null;
  /**
   * What the day holds for him in a slot for each kind of player, from an asker whose players no model
   * knows: the sample week's. Empty: the sport's model is asked.
   */
  holds?: DayHeld[];
}

/** What a day holds for a player in a slot for one kind of player. */
export interface DayHeld {
  /** The kind of player the slot is for, by its place among his sport's: 0 a hitter, 1 a pitcher. */
  kind?: number;
  /** What a game of his is worth there, and how many he is expected to play. */
  value?: number;
  chance?: number;
  /** The chance that he starts, for a pitcher. */
  starts?: number;
}

/** A finished week's result. */
export interface WeekFinal {
  your_team_name?: string;
  opponent_team_name?: string;
  your_score?: number;
  opponent_score?: number;
  /** "points" or "categories". */
  scoring_format?: string;
  category_comparison?: CategoryComparison | null;
}

/** The matchup's categories, side against side. */
export interface CategoryComparison {
  /** Left out, it reads as []. */
  items?: CategoryItem[];
}

/** One category, side against side. */
export interface CategoryItem {
  key?: string;
  label?: string;
  you?: number;
  opp?: number;
  higher_is_better?: boolean;
  is_rate?: boolean;
}

/** `/matchups/live` or `/matchups/current`: both rosters, live's rows carrying tonight's box score. */
export interface Matchup {
  /** Left out, it reads as {"team_name": "", "current_score": null, "roster": []}. */
  your_team?: MatchupTeam;
  /** Left out, it reads as {"team_name": "", "current_score": null, "roster": []}. */
  opponent_team?: MatchupTeam;
  /** Live only: the one day its box scores are from, or in football any date of their week. */
  game_date?: string | null;
  scoring_format?: string | null;
  category_comparison?: CategoryComparison | null;
  /**
   * The most of a stat a side may use in it, and the least of one it has to reach: a baseball league's
   * starts and innings. None where the league has none.
   */
  limit?: MatchupLimit | null;
  minimum?: MatchupMinimum | null;
}

/** One side of the matchup. */
export interface MatchupTeam {
  team_name?: string;
  current_score?: number | null;
  /** Left out, it reads as []. */
  roster?: MatchupPlayer[];
  /** A category league: its totals so far. */
  categories?: SideTotals | null;
}

/** A player on a side's roster. */
export interface MatchupPlayer {
  player_id?: number;
  nba_player_id?: number | null;
  name?: string;
  team?: string;
  position?: string;
  lineup_slot?: string | null;
  avg_points?: number | null;
  injury_status?: string | null;
  live?: LiveStats | null;
}

/** A player's box score tonight. */
export interface LiveStats {
  live_fpts?: number;
  live_pts?: number;
  live_reb?: number;
  live_ast?: number;
  live_stl?: number;
  live_blk?: number;
  live_tov?: number;
  live_min?: number;
  live_fgm?: number;
  live_fga?: number;
  live_fg3m?: number;
  live_fg3a?: number | null;
  live_ftm?: number;
  live_fta?: number;
  /** His box score in a sport other than basketball, as `DayEntry` has it. */
  stats?: { [key: string]: number };
  /** 1 scheduled, 2 in progress, 3 final. */
  game_status?: number;
  period?: number | null;
  game_clock?: string | null;
  /** On the court when his game was last read. */
  on_court?: boolean;
}

/** The most of a stat each side may use in the matchup (`limits::Limit`). */
export interface MatchupLimit {
  stat?: string;
  label?: string;
  most?: number;
  /** Left out, it reads as {"before": 0.0, "today": 0.0}. */
  you?: StatUse;
  /** Left out, it reads as {"before": 0.0, "today": 0.0}. */
  opponent?: StatUse;
}

/** What a side has used of a stat its league limits. */
export interface StatUse {
  /** On the matchup's days before today. */
  before?: number;
  today?: number;
}

/** The least of a stat each side has to reach in the matchup (`limits::Minimum`). */
export interface MatchupMinimum {
  stat?: string;
  label?: string;
  least?: number;
  /** What each side has so far. */
  you?: number;
  opponent?: number;
  /** The categories a side that ends short of it loses. Left out, it reads as []. */
  loses?: string[];
}

/** ESPN's lineup for one day. */
export interface LineupState {
  /** The sport whose slot ids it is in; basketball when it isn't said. Left out, it reads as "nba". */
  sport?: Sport;
  /** The ESPN day this board is for. */
  nba_date?: string | null;
  scoring_period_id?: number | null;
  /** The first tip on the whole slate that day ("19:00", Eastern). */
  first_game_time_et?: string | null;
  /** YYYY-MM-DD: the date that tip is on, where a day covers more than one. None: the board's own. */
  first_game_date?: string | null;
  /** Whether ESPN takes changes for this team now, and why it doesn't. */
  can_write?: boolean;
  write_blocked_reason?: string | null;
  /** Id-keyed ("11": 3). Left out, it reads as {}. */
  slot_counts?: { [key: string]: number };
  /** Ordered rows for rendering. Left out, it reads as []. */
  slots?: LineupSlotDef[];
  /** Left out, it reads as []. */
  players?: LineupPlayer[];
  /**
   * ESPN's version of the board's seating: a write made on it names it, and ESPN refuses one made on a
   * board that moved since. Absent from the desk's sample and from boards made in tests.
   */
  roster_version?: string | null;
}

/** One kind of lineup slot, and how many there are. */
export interface LineupSlotDef {
  slot_id?: number;
  slot?: string;
  count?: number;
}

/** A player on the board, and the slot he is in. */
export interface LineupPlayer {
  player_id?: number;
  nba_player_id?: number | null;
  name?: string;
  team?: string;
  lineup_slot_id?: number;
  /** Left out, it reads as []. */
  eligible_slot_ids?: number[];
  injured?: boolean;
  injury_status?: string | null;
  has_game_today?: boolean;
  opponent?: string | null;
  game_time_et?: string | null;
  /** YYYY-MM-DD: the date his game is on, where a day covers more than one. None: the board's own. */
  game_date?: string | null;
  game_started?: boolean;
  /** He can't be moved: his game has started, or ESPN locked him. */
  locked?: boolean;
  avg_points?: number;
  live_season?: number | null;
  live_night?: number | null;
}

/** Our verdict on one player's game (`schemas/availability.py`). */
export interface Verdict {
  nba_player_id?: number;
  /** YYYY-MM-DD: the game's own date, or the lineup day it falls in. */
  game_date?: string;
  /** out, doubtful, questionable, day_to_day, probable or available. */
  verdict?: string;
  decided_by?: string | null;
  reason?: string | null;
  expected_return?: string | null;
  /** ISO instant. */
  changed_at?: string | null;
}

/**
 * The desk's what-ifs, kept apart from the facts so a caller holding the facts can ask again with new
 * ones. All empty: the week as ESPN holds it.
 */
export interface WeekAsk {
  /** The day the roster column describes; default: today (the last day once the period is over). */
  view_day?: number | null;
  /** Left out, it reads as "espn". */
  mode?: LineupMode;
  /**
   * Each day's staged moves (day index -> player id -> slot id), on that day's board as it stands once
   * the staged drops have gone. Left out, it reads as {}.
   */
  staged?: { [key: number]: { [key: number]: number } };
  /** Players staged to drop, each gone from his day on. Left out, it reads as []. */
  dropping?: StagedDrop[];
  /**
   * A previewed add, or a stream lane's chain of them (every stretch replaces the same player). Left
   * out, it reads as [].
   */
  incoming?: PreviewedAdd[];
  /** Days autoslot planned whole. Left out, it reads as []. */
  held?: number[];
}

/** A player staged to drop, gone from `from` (a day index) on. */
export interface StagedDrop {
  id: number;
  from: number;
}

/** A free agent previewed in place of a rostered player (one stretch of a stream lane's chain). */
export interface PreviewedAdd {
  player: SourcePlayerIn;
  /** The rostered player he would replace. */
  replaces: number;
  /** The first day the swap applies (a pickup scheduled ahead); None: an add made now. */
  from?: number | null;
  /** The day he leaves again (exclusive), for one stretch of a lane; None: he stays. */
  until?: number | null;
  /** Left out, it reads as "best". */
  takes?: PreviewedSeat;
}

/** One player over the week. */
export interface SourcePlayerIn {
  /** The provider's id (ESPN's). */
  id: number;
  name: string;
  team: string;
  nbaId?: number | null;
  /** Projected points per game. */
  avg: number;
  /**
   * His price on each day index where the engine has one (off that day's board); a day without one
   * reads `avg`.
   */
  dayAvg?: (number | null)[] | null;
  /** His rest-of-season price, when priced. */
  season?: number | null;
  injury?: string | null;
  /** Active slot ids he may fill (used when there is no board). */
  eligible: number[];
  /** One entry per day index; None = no game. */
  games: (DayGameIn | null)[];
}

/** A player's game on one day. */
export interface DayGameIn {
  /** "@ LAL" / "vs HOU", when known. */
  opp?: string | null;
  /** "19:30" ET, when known. */
  time?: string | null;
  /** YYYY-MM-DD: the date it is on, where a lineup day covers more than one. None: the day's own. */
  date?: string | null;
  status: GameStatus;
  /** Final or in-progress fantasy points; None before tip. */
  fpts?: number | null;
  /** In progress: "Q3 4:12". */
  clock?: string | null;
  /** In progress: he is on the court, as of the last read of his game. Left out when he isn't. */
  onCourt?: boolean;
  /** Share of the game still to play: 1 before tip, 0 at the final. */
  remaining: number;
  /** Ruled out for this game: our verdict when we hold one, else ESPN's status. */
  out: boolean;
  line?: BoxScoreIn | null;
  /**
   * A category league, a game that isn't over: what he is expected to record in all of it
   * (`week::expected`).
   */
  expected?: BoxScoreIn | null;
  /** The chance that he starts it, for a pitcher in line to. */
  starts?: number | null;
  /** His team plays, and he isn't expected to: a starting pitcher between two turns. */
  rests?: boolean;
  ruling?: RulingIn | null;
}

/**
 * One game's box score (final or so far). The columns are basketball's: in any other sport they are 0
 * and the score is in `stats`.
 */
export interface BoxScoreIn {
  min?: number | null;
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  tov: number;
  fgm: number;
  fga: number;
  ftm: number;
  fta: number;
  fg3m: number;
  /**
   * By the sport's stat keys: "pass_yds", "rush_td". Basketball's has only what a category league
   * scores that has no column: the threes tried ("fg3a") behind its 3P%.
   */
  stats?: { [key: string]: number };
}

/** Our verdict on a player's game, with what decided it. */
export interface RulingIn {
  verdict: string;
  decidedBy?: string | null;
  reason?: string | null;
  expectedReturn?: string | null;
  changedAt?: string | null;
}

/** Who the layout is for: the team as our app names it, and the reader's time zone. */
export interface TerminalAsk {
  team_id?: number;
  team_name?: string;
  /** IANA zone ("America/Chicago"); ET when missing or unknown. */
  tz?: string | null;
}

/** A free agent as the backend's search gives him (`StreamerPlayerResp`). */
export interface MarketFreeAgent {
  player_id?: number;
  nba_player_id?: number | null;
  name?: string;
  team?: string;
  /** Left out, it reads as []. */
  valid_positions?: string[];
  injury_status?: string | null;
  /** "free_agent" or "waivers". */
  acquisition_status?: string | null;
  avg_points_last_n?: number | null;
  avg_points_season?: number;
  /** The days left in the period he plays, by day index. Left out, it reads as []. */
  game_days?: number[];
  /** His expected points on each of `game_days`, where the engine prices him. */
  live_values?: number[] | null;
  games_remaining?: number;
  /**
   * What each of `game_days` holds for him, where the asker knows it better than the sport's model
   * does.
   */
  holds?: DayHeld[][];
}

/** The matchup's week, worked out. */
export interface WeekAnswer {
  source: WeekSource;
  grid: WeekGrid;
  terminal?: TeamWeek | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** The week's players and days: who is on each roster each day, and each player's game each day. */
export interface WeekSource {
  /** The sport whose slot ids it is in; left out when it is basketball's. */
  sport?: Sport;
  period: number;
  days: WeekDay[];
  todayIndex: number | null;
  you: SourceSide;
  opp: SourceSide;
  /** Your roster as it stands now. */
  mine: SourcePlayer[];
  /** The opponent's roster as it stands now. */
  opponents: SourceOpponent[];
  /** The API's totals for finished days. */
  pastTotals: DailyPointsPerSide;
  /** Each finished day's lineup as it stood, per side, when on record. */
  pastLineups: DailyLineupsPerSide;
  /** Players on a finished day's lineup who have left the roster since. */
  gone: GonePlayers;
  /** Players on a later day's ESPN roster who aren't on today's. */
  arriving: SourcePlayer[];
  /**
   * Who is on the roster each day as ESPN holds it (None: a day played or not read). Omitted: today's
   * roster stands for every day.
   */
  onRoster: (number[] | null)[] | null;
  /** Active lineup spots, for teams with no board. */
  activeSlotCount: number;
  /** "points" or "categories". */
  format: string;
  categories: MatchupCategory[];
  weekCategories: WeekCategory[] | null;
}

/** One day of the week. */
export interface WeekDay {
  index: number;
  /** YYYY-MM-DD */
  date: string;
  /** "Tue" */
  dow: string;
  kind: DayKind;
}

/** A side's name and its score so far. */
export interface SourceSide {
  name: string;
  current: number | null;
}

/** One player over the week. */
export interface SourcePlayer {
  /** The provider's id (ESPN's). */
  id: number;
  name: string;
  team: string;
  nbaId: number | null;
  /** Projected points per game. */
  avg: number;
  /**
   * His price on each day index where the engine has one (off that day's board); a day without one
   * reads `avg`.
   */
  dayAvg?: (number | null)[] | null;
  /** His rest-of-season price, when priced. */
  season: number | null;
  injury: string | null;
  /** Active slot ids he may fill (used when there is no board). */
  eligible: number[];
  /** One entry per day index; None = no game. */
  games: (DayGame | null)[];
}

/** A player's game on one day. */
export interface DayGame {
  /** "@ LAL" / "vs HOU", when known. */
  opp: string | null;
  /** "19:30" ET, when known. */
  time: string | null;
  /** YYYY-MM-DD: the date it is on, where a lineup day covers more than one. None: the day's own. */
  date?: string | null;
  status: GameStatus;
  /** Final or in-progress fantasy points; None before tip. */
  fpts: number | null;
  /** In progress: "Q3 4:12". */
  clock: string | null;
  /** In progress: he is on the court, as of the last read of his game. Left out when he isn't. */
  onCourt?: boolean;
  /** Share of the game still to play: 1 before tip, 0 at the final. */
  remaining: number;
  /** Ruled out for this game: our verdict when we hold one, else ESPN's status. */
  out: boolean;
  line?: BoxScore | null;
  /**
   * A category league, a game that isn't over: what he is expected to record in all of it
   * (`week::expected`).
   */
  expected?: BoxScore | null;
  /** The chance that he starts it, for a pitcher in line to. */
  starts?: number | null;
  /** His team plays, and he isn't expected to: a starting pitcher between two turns. */
  rests?: boolean;
  ruling?: Ruling | null;
}

/**
 * One game's box score (final or so far). The columns are basketball's: in any other sport they are 0
 * and the score is in `stats`.
 */
export interface BoxScore {
  min: number | null;
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  tov: number;
  fgm: number;
  fga: number;
  ftm: number;
  fta: number;
  fg3m: number;
  /**
   * By the sport's stat keys: "pass_yds", "rush_td". Basketball's has only what a category league
   * scores that has no column: the threes tried ("fg3a") behind its 3P%.
   */
  stats?: { [key: string]: number };
}

/** Our verdict on a player's game, with what decided it. */
export interface Ruling {
  verdict: string;
  decidedBy: string | null;
  reason: string | null;
  expectedReturn: string | null;
  changedAt: string | null;
}

/** One of the opponent's players over the week. */
export interface SourceOpponent {
  id: number;
  name: string;
  avg: number;
  /** In an active slot on the opponent's board today. */
  active: boolean;
  games: (DayGame | null)[];
  team: string;
  nbaId: number | null;
  /** Today's lineup slot ("PG", "UT", "BE", "IR"). */
  slot: string;
  injury: string | null;
}

/** One thing for each side of the matchup: yours and your opponent's. */
export interface DailyPointsPerSide {
  you: (number | null)[];
  opp: (number | null)[];
}

/** One thing for each side of the matchup: yours and your opponent's. */
export interface DailyLineupsPerSide {
  you: ([number, number][] | null)[];
  opp: ([number, number][] | null)[];
}

/** Players on a finished day's lineup who have left the roster since, by side. */
export interface GonePlayers {
  mine: SourcePlayer[];
  opp: SourceOpponent[];
}

/** One of the league's categories. */
export interface MatchupCategory {
  key: string;
  label: string;
  higherIsBetter: boolean;
  isRate: boolean;
}

/** One category's totals in the matchup so far. */
export interface WeekCategory {
  key: string;
  you: number;
  opp: number;
}

/** The week laid out: a row per player, a cell per day, and each day's totals. */
export interface WeekGrid {
  days: WeekDay[];
  viewDay: number;
  rows: GridRow[];
  lineups: DailyLineups;
  you: DayTotal[];
  opp: DayTotal[];
  now: PointsPerSide;
  projected: PointsPerSide;
  startsLeft: CountPerSide;
  limit?: WeekLimit | null;
  minimum?: WeekMinimum | null;
}

/** One row of the grid. */
export interface GridRow {
  key: string;
  kind: RowKind;
  /** Slot on the selected day: "PG", "UT", "BE", "IR", "—" or "DROP". */
  slot: string;
  slotId: number | null;
  playerId: number | null;
  cells: GridCell[];
  total: number;
  /** A category league: his games that count, added up as a day's are (`DayTotal::line`). */
  line?: BoxScore | null;
  staged: boolean;
  outgoing: boolean;
  dropped?: boolean | null;
  later?: boolean | null;
}

/** One player's day. */
export interface GridCell {
  state: CellState;
  line?: BoxScore | null;
  /** A category league, a game to come: what he is expected to record in it. */
  expected?: BoxScore | null;
  /** Points (final / live) or the projection (upcoming). */
  value: number | null;
  opp: string | null;
  /** Tip time ("19:30" ET) or the game clock. */
  note: string | null;
  /** His game is on and he is on the court, as of the last read of it. Left out when he isn't. */
  onCourt?: boolean;
  /** The day the tip is on: the game's own date where it says one, else the lineup day's. */
  date?: string | null;
  /** A game to come: the chance that he starts it, for a pitcher in line to. `value` is at that chance. */
  starts?: number | null;
  counts: boolean;
  tag: CellTag | null;
  ruling?: Ruling | null;
}

/** Every day's lineup, spot by spot: `seats[day][row]` is who sits in `slots[row]` that day. */
export interface DailyLineups {
  slots: SlotRowDef[];
  seats: (GridSeat | null)[][];
  boardDay: number | null;
  editable: boolean[];
  asItStood: boolean[];
}

/** One lineup spot: a slot instance (UT has three), a bench spot or an IR spot. */
export interface SlotRowDef {
  key: string;
  slotId: number;
  slot: string;
  group: SeatGroup;
}

/** Who sits in a spot on one day. */
export interface GridSeat {
  playerId: number;
  cell: GridCell;
  staged: boolean;
  incoming: boolean;
  shifted?: boolean | null;
  outgoing?: boolean | null;
  dropped?: boolean | null;
}

/** One side's day, in points and starts. */
export interface DayTotal {
  actual: number | null;
  projected: number | null;
  starts: number;
  /**
   * A category league: what the day comes to stat by stat, its box scores with what is expected of the
   * games still to finish.
   */
  line?: BoxScore | null;
  /** How many of the league's categories the side leads on that line, the day taken by itself. */
  led?: number | null;
}

/** One thing for each side of the matchup: yours and your opponent's. */
export interface PointsPerSide {
  you: number;
  opp: number;
}

/** One thing for each side of the matchup: yours and your opponent's. */
export interface CountPerSide {
  you: number;
  opp: number;
}

/** A stat the league limits over the matchup, as a side's lineups stand: a baseball league's starts. */
export interface WeekLimit {
  stat: string;
  /** A day that begins with this many used counts no more of it. */
  most: number;
  /** What each side has used so far, and what its lineups are expected to use of it from here. */
  used: PointsPerSide;
  toCome: PointsPerSide;
}

/**
 * The least of a stat the league asks of a side over the matchup, or it loses categories: a baseball
 * league's outs.
 */
export interface WeekMinimum {
  stat: string;
  least: number;
  /** What each side has so far, and what is expected of its lineups from here. */
  soFar: PointsPerSide;
  toCome: PointsPerSide;
}

/** The week laid out for the terminal. */
export interface TeamWeek {
  teamId: number;
  failed: string | null;
  label: string;
  period: number;
  range: string | null;
  you: TerminalSide;
  opp: TerminalSide;
  projected: TerminalPair;
  days: TerminalDay[];
  players: ShellPlayer[];
  /** The free agents are named once the market is read (the terminal's macros read it). */
  marketReady: boolean;
  tonight: TerminalTonight[];
  dime: string | null;
}

/** A side's name and its score now. */
export interface TerminalSide {
  name: string;
  now: number | null;
}

/** Both sides' projected finals. */
export interface TerminalPair {
  you: number | null;
  opp: number | null;
}

/** One day: both sides' points and your lineup. */
export interface TerminalDay {
  key: string;
  label: string;
  index: number;
  today: boolean;
  date: string;
  kind: DayKind;
  starts: number;
  you: TerminalPoints;
  opp: TerminalPoints;
  lineup: TerminalSeat[];
  dime: string | null;
}

/** One side's points on a day. */
export interface TerminalPoints {
  actual: number | null;
  projected: number | null;
}

/** One lineup spot on a day. */
export interface TerminalSeat {
  slot: string;
  active: boolean;
  player: TerminalPlayer | null;
  game: TerminalGame | null;
  value: number | null;
  played: boolean;
  notes: string[];
}

/** A player, by name and id. */
export interface TerminalPlayer {
  name: string;
  nbaId: number | null;
  espnId: number | null;
}

/** A player's game, in words. */
export interface TerminalGame {
  /** none, out, dnp, live, final or pre. */
  state: string;
  text: string;
}

/** A player the terminal can look up by name. */
export interface ShellPlayer {
  name: string;
  team: string | null;
  /** "PG/SG" */
  pos: string | null;
  nbaId: number | null;
  espnId: number | null;
  /** roster, opp or fa. */
  where: string;
}

/** A player's game tonight, on either side. */
export interface TerminalTonight {
  espnId: number;
  line: BoxScore | null;
  fpts: number | null;
  label: string;
}

/** One press on the Week desk: what the backend read, what is staged so far, and what to change. */
export interface DeskRequest {
  /**
   * Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null},
   * "live": null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
   */
  week?: WeekFacts;
  desk?: DeskFacts;
  /**
   * Left out, it reads as {"staged": {}, "held": [], "drops": [], "add": null, "mode": "espn",
   * "view_day": null}.
   */
  choices?: ChoicesIn;
  act?: DeskAct | null;
  look?: DeskLook;
}

/** What the desk reads beside the week's own facts. */
export interface DeskFacts {
  /** The time now, Eastern: after today's first tip an add made now counts from tomorrow. */
  now?: string | null;
  /** A week opened after it ended: nothing moves, and its race is what it finished at. */
  finished?: boolean;
  /** The sample desk: nothing it stages is ever sent, so ESPN's own gates don't hold it. */
  sample?: boolean;
  /**
   * The free agents the choices and the look name, and the open lanes' projections. Left out, it reads
   * as [].
   */
  free_agents?: MarketFreeAgent[];
  /** Each named free agent's team's games, by team, for who he plays. Left out, it reads as {}. */
  schedules?: { [key: string]: TeamGame[] };
  /** The team's open stream lanes, and its pickups still to be made. Left out, it reads as []. */
  lanes?: StreamLane[];
  /** Left out, it reads as []. */
  pickups?: PendingPickup[];
  /** The players the user protected. Left out, it reads as []. */
  protected?: number[];
  /** The league's add limits and what the team has used of them. */
  adds?: Acquisitions | null;
  /** Today's moves, as the backend suggests them. */
  moves?: TodayRow[];
  /** The matchup's stored scores, one a morning. Left out, it reads as []. */
  history?: ScoreSnapshot[];
  /**
   * A category league's categories, with what each rate is made of: what a day and the week come to is
   * worked out stat by stat from them. Without them only his value is shown. Left out, it reads as [].
   */
  categories?: Category[];
  /**
   * A points league's weights by the sport's stat keys, and those of one position only: what a day
   * holds for a player is priced with them, in a sport whose players take turns (`week::worth`). Left
   * out, it reads as {}.
   */
  weights?: { [key: string]: number };
  /** Left out, it reads as {}. */
  position_weights?: { [key: string]: { [key: string]: number } };
}

/** One game of a free agent's team (`ScheduleGame`). */
export interface TeamGame {
  /** YYYY-MM-DD, a time after it ignored. */
  date?: string;
  home?: boolean;
  opponent?: string;
  status?: string;
}

/** One lane as the backend stores it: the fields its row and its preview read. */
export interface StreamLane {
  id?: number;
  /** "active", "paused" or "ended". */
  status?: string;
  /**
   * Who holds the spot now, and who held it when the lane started. Left out, it reads as {"player_id":
   * 0, "name": "", "team": null, "nba_player_id": null}.
   */
  holder?: LanePlayerIn;
  /** Left out, it reads as {"player_id": 0, "name": "", "team": null, "nba_player_id": null}. */
  original?: LanePlayerIn;
  /** Left out, it reads as []. */
  events?: LaneEvent[];
  projection?: LaneProjection | null;
}

/** A player in a lane. */
export interface LanePlayerIn {
  player_id?: number;
  name?: string;
  team?: string | null;
  nba_player_id?: number | null;
}

/** What a lane did on one day. */
export interface LaneEvent {
  id?: number;
  action?: string;
  nba_date?: string | null;
  add?: LanePlayerIn | null;
  pickup_status?: string | null;
  reason?: string | null;
  detail?: string | null;
}

/** What a lane plans for the days ahead. */
export interface LaneProjection {
  /** Left out, it reads as []. */
  days?: LaneDay[];
}

/** Who a lane plans to hold on one day. */
export interface LaneDay {
  nba_date?: string;
  /** Left out, it reads as {"player_id": 0, "name": "", "team": null, "nba_player_id": null}. */
  player?: LanePlayerIn;
  switch?: boolean;
  /** What he adds to the day's lineup. */
  value?: number;
}

/** A pickup still to be made. */
export interface PendingPickup {
  add: NamedPlayer;
  drop?: number | null;
  /** (YYYY-MM-DD) */
  date: string;
  /** What the backend stores it as, for calling it off. */
  id?: number | null;
  /** A stream lane's: the lane made it and calls it off. */
  lane?: boolean;
}

/** A player a move names. */
export interface NamedPlayer {
  id: number;
  name: string;
}

/** ESPN's limits on adds and the team's use of them, as the backend reads them. */
export interface Acquisitions {
  per: AddsPer;
  /** The matchup's total, once known. */
  limit?: number | null;
  per_game_day?: number | null;
  game_days?: number | null;
  /** (YYYY-MM-DD) */
  matchup_start?: string | null;
  /** (YYYY-MM-DD) */
  matchup_end?: string | null;
  matchup_used?: number;
  season_limit?: number | null;
  season_used?: number;
}

/** One of today's moves as the backend gives it (`DailyAction`), the fields staging reads. */
export interface TodayRow {
  id?: string;
  /** "scratch", "start", "ir_in", "ir_out", "add" or "add_drop". */
  kind?: string;
  /** The lineup moves it stages, its subject's first. */
  moves?: TodayRowMove[];
  /** The pickup an "add" or "add_drop" stages instead. */
  transaction?: TodayRowAdd | null;
  blocked_reason?: string | null;
}

/** A player and the slot he goes to. */
export interface TodayRowMove {
  player_id?: number;
  to_slot_id?: number;
}

/** Who is picked up, and who is dropped for him. */
export interface TodayRowAdd {
  pickup?: TodayRowPlayer;
  drop_player_id?: number | null;
}

/** The player picked up. */
export interface TodayRowPlayer {
  player_id?: number;
}

/** One morning's stored score (`DailyScorePoint`). */
export interface ScoreSnapshot {
  /** The day of the matchup it was taken on, before that day's games. */
  day_of_matchup?: number;
  your_score?: number;
  opponent_score?: number;
  your_categories?: { [key: string]: number } | null;
  opponent_categories?: { [key: string]: number } | null;
}

/** Everything staged on the desk, none of it on ESPN yet. */
export interface ChoicesIn {
  /**
   * Each day's staged moves (day index -> player -> slot). A held day's names every player. Left out,
   * it reads as {}.
   */
  staged?: { [key: number]: { [key: number]: number } };
  /**
   * The days autoslot planned whole: each keeps its plan, whatever an earlier day's edit carries in.
   * Left out, it reads as [].
   */
  held?: number[];
  /**
   * The places held days' plans had for the players whom an earlier day's IR move puts elsewhere (day
   * index -> player -> slot). They have them back once that move is taken back.
   */
  before_ir?: { [key: number]: { [key: number]: number } };
  /** The players staged to drop now, in the order they were. Left out, it reads as []. */
  drops?: number[];
  /** The add (and the drop it makes) kept in the tray. */
  add?: AddPickIn | null;
  /** The lineups on screen: as set on ESPN, or each day's best. Left out, it reads as "espn". */
  mode?: LineupMode;
  /** The player view's day; the desk's own when none is picked. */
  view_day?: number | null;
}

/** A free agent picked up: kept in the tray, or previewed under the pointer. */
export interface AddPickIn {
  player?: number;
  /** Who leaves for him; none into an open spot. */
  drop?: number | null;
  /** The day it is scheduled for; none made now. */
  from?: number | null;
  /**
   * Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no
   * game.
   */
  bench?: boolean;
  /** The staged drop it took over by dropping the same player, given back when it is let go. */
  took?: number | null;
}

/** Lineup moves on a day: a drag, the move menu. */
export interface DeskActMove {
  do: "move";
  day: number;
  moves: [number, number][];
}

/** One player's move taken back. */
export interface DeskActUnmove {
  do: "unmove";
  day: number;
  player: number;
}

/** Everything staged on a day let go. */
export interface DeskActClear {
  do: "clear";
  day: number;
}

/** One of today's moves staged, by its row's id. */
export interface DeskActRow {
  do: "row";
  id: string;
}

/** One of today's moves taken back. */
export interface DeskActUnrow {
  do: "unrow";
  id: string;
}

/** Every one of today's moves that fits staged together. */
export interface DeskActRows {
  do: "rows";
}

/**
 * Plan these days, and hold them. `today` is the backend's own fill of today's lineup, which knows
 * ESPN's locks; without it today is left alone.
 */
export interface DeskActAutoslot {
  do: "autoslot";
  days: number[];
  today?: [number, number][] | null;
}

/** A drop staged. */
export interface DeskActDrop {
  do: "drop";
  player: number;
}

/** A staged drop taken back. */
export interface DeskActUndrop {
  do: "undrop";
  player: number;
}

/** Keep an add in the tray, or let the one there go. */
export interface DeskActAdd {
  do: "add";
  pick?: AddPickIn | null;
}

/** What a send made: those days' moves, those drops (the one an add rode on among them), the add. */
export interface DeskActSent {
  do: "sent";
  days: number[];
  drops: number[];
  add: boolean;
}

/** Let go of everything. */
export interface DeskActReset {
  do: "reset";
}

/** What the user is looking at: it changes what is previewed, never what is staged. */
export interface DeskLook {
  /** The free agent under the pointer, previewed over the one kept in the tray. */
  add?: AddPickIn | null;
  /** The stream lane whose plan is previewed, with no free agent. */
  lane?: number | null;
  /** The matchup view is open. */
  matchup?: boolean;
  /** A free agent whose stats are open, laid out over the week's days. */
  stats?: number | null;
}

/** The Week desk after the press. */
export interface DeskView {
  /** The choices after the act, for the browser to keep and send with the next ask. */
  choices: Choices;
  /** The days autoslot changed: none, and there was nothing to change. */
  changed: number[];
  source: WeekSource;
  /** The week on screen, its preview included, and the free agents that preview seats. */
  grid: WeekGrid;
  previewed: SourcePlayer[];
  stats: SourcePlayer | null;
  gains: Gains;
  /** The first day an add made now counts, once that is no longer today. */
  addsFrom: number | null;
  /** Today's first tip, Eastern: past it, the desk asks again. */
  firstTip: string | null;
  /** Each day still open to moves -> each player who can move -> where to, and what it does. */
  moves: { [key: number]: { [key: number]: MoveTarget[] } };
  roster: RosterMove[];
  tray: TrayDay[];
  /** Why nothing staged can be sent, when ESPN takes no changes for the team. */
  blocked: string | null;
  rows: StagedRows;
  lanes: LaneDays[];
  adds: MatchupAdds | null;
  race: Race;
  /**
   * A category league: how the week on screen is projected to end. `grid.projected` there is the
   * categories won so far plus the values of the games ahead, which is only good for telling two
   * lineups apart.
   */
  finish?: CategoryFinish | null;
  /** The matchup view, when it is open. */
  matchup: DeskMatchup | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** Everything staged on the desk, none of it on ESPN yet. */
export interface Choices {
  /** Each day's staged moves (day index -> player -> slot). A held day's names every player. */
  staged: { [key: number]: { [key: number]: number } };
  /** The days autoslot planned whole: each keeps its plan, whatever an earlier day's edit carries in. */
  held: number[];
  /**
   * The places held days' plans had for the players whom an earlier day's IR move puts elsewhere (day
   * index -> player -> slot). They have them back once that move is taken back.
   */
  before_ir?: { [key: number]: { [key: number]: number } };
  /** The players staged to drop now, in the order they were. */
  drops: number[];
  /** The add (and the drop it makes) kept in the tray. */
  add: AddPick | null;
  /** The lineups on screen: as set on ESPN, or each day's best. */
  mode: LineupMode;
  /** The player view's day; the desk's own when none is picked. */
  view_day: number | null;
}

/** A free agent picked up: kept in the tray, or previewed under the pointer. */
export interface AddPick {
  player: number;
  /** Who leaves for him; none into an open spot. */
  drop: number | null;
  /** The day it is scheduled for; none made now. */
  from: number | null;
  /**
   * Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no
   * game.
   */
  bench: boolean;
  /** The staged drop it took over by dropping the same player, given back when it is let go. */
  took: number | null;
}

/** What the desk's changes do to the projected week. */
export interface Gains {
  /** Everything staged. */
  staged: number;
  /** Every day at its best, over the lineups as set. */
  best: number;
  /** What is previewed. */
  preview: number | null;
}

/** One place a player can go. */
export interface MoveTarget {
  slot: number;
  /** Who he trades places with; none into a spare spot. */
  with: number | null;
  moves: [number, number][];
  gain: number;
}

/** What can be done with a roster player as a whole. */
export interface RosterMove {
  id: number;
  /** Why he can't be dropped now; none when he can, or is staged to. */
  dropRefusal: string | null;
  /** What dropping him now does. */
  dropGain: number | null;
  /** Why his spot can't be streamed. */
  streamRefusal: string | null;
}

/** One column of the tray: what is staged for a day, sent together. */
export interface TrayDay {
  /** None: made now, with today not on the board. */
  day: number | null;
  moves: TrayMove[];
  drops: NamedPlayer[];
  add: TrayAdd | null;
  gain: number;
  /** Why it can't be sent as it stands. */
  problems: string[];
}

/** A lineup move in the tray. */
export interface TrayMove {
  player: NamedPlayer;
  from: number;
  to: number;
  role: LineupMoveRole;
}

/** An add in the tray, and what it does to the week. */
export interface TrayAdd {
  player: NamedPlayer;
  /** Who leaves for him, and whether that is a staged drop he rides on. */
  drop: NamedPlayer | null;
  rides: boolean;
  from: number | null;
  /** The day he joins, when that isn't today, and the games of his left from then. */
  lands: number | null;
  games: number;
  /** How often he is expected to play from then, in a sport whose players take turns. */
  turns?: FreeAgentTurns | null;
  /** When a scheduled one is made, in words. */
  timing: string | null;
  /**
   * The lineup is full on a scheduled one's day, and he can start all the same: `AddPick::bench` says
   * whether he does.
   */
  choice: boolean;
  /** The starter with no game who sits if he starts; none when others only shift to make room. */
  over: NamedPlayer | null;
  /** He joins the bench on his day, and nobody sits for him. */
  benched: boolean;
  gain: number;
  /** Made now, then on each later day he plays. */
  timings: AddTiming[];
  /** Why it can't be made as it stands: one of its day's `problems`. */
  refusal: string | null;
}

/**
 * How often a free agent is expected to play on the days a pickup reaches, in a sport whose players
 * take turns.
 */
export interface FreeAgentTurns {
  /** The games he is expected to play. */
  games: number;
  /** The starts he is expected to make as a pitcher: as many as his games for one who only starts. */
  starts: number;
  /** The chance that he plays, day by day: 0 on a day that isn't his. */
  days: number[];
}

/** What an add gains made on one day. */
export interface AddTiming {
  day: number | null;
  gain: number;
}

/** Today's moves: the rows staged, and those one press would stage together. */
export interface StagedRows {
  staged: string[];
  together: string[];
}

/** One lane's week, a cell per day. */
export interface LaneDays {
  id: number;
  cells: (LaneCell | null)[];
}

/** One day of a lane in the week. */
export interface LaneCell {
  /** Who holds the spot that day. */
  player: LanePlayer;
  state: LaneState;
  /** A new player takes the spot this day. */
  switch: boolean;
  /** What he adds to the day's lineup, as projected. */
  value: number | null;
  /**
   * Who a failed switch would have brought in, and what became of it: a pickup's status or a lane's
   * reason, for the desk to put in words.
   */
  failed: LaneFailure | null;
  /** What the lane wrote about a day it missed. */
  detail: string | null;
}

/** A player in a lane. */
export interface LanePlayer {
  player_id: number;
  name: string;
  team: string | null;
  nba_player_id: number | null;
}

/** A switch that didn't go through. */
export interface LaneFailure {
  add: string | null;
  status: string | null;
  reason: string | null;
}

/** The matchup's adds: what is used, waiting and staged, and what that leaves. */
export interface MatchupAdds {
  /** ESPN's count of the team's adds this matchup. */
  used: number;
  kind: AddsLimitKind;
  /** The matchup's total, when `kind` is `total`. */
  total: number | null;
  perGameDay: number | null;
  gameDays: number | null;
  /** (YYYY-MM-DD) */
  start: string | null;
  /** (YYYY-MM-DD) */
  end: string | null;
  /** Pickups waiting on this matchup's days; none when its dates are unknown. */
  scheduled: number | null;
  /** Adds staged on the desk that count this matchup. */
  staged: number;
  /** The total less what is used, scheduled and staged. */
  left: number | null;
  /** What a season cap leaves after every pickup waiting and every add staged, a later matchup's too. */
  seasonLeft: number | null;
  seasonUsed: number;
  seasonLimit: number | null;
  /**
   * What can still be added this matchup: the tighter of the matchup's room and the season's. None
   * when neither caps it, and while the matchup's total isn't counted (the season's room alone could
   * promise more than the matchup allows).
   */
  room: number | null;
}

/** The matchup's score over the week, and where it is heading. */
export interface Race {
  points: RacePoint[];
  days: RaceDay[];
  changes: LeadChange[];
  best: WidestLeads;
  /** Where the race ends: the projected finish (points), or where it stands now (categories). */
  end: RacePoint;
  /** Finished days whose totals are ESPN's own snapshots. */
  fromEspn: number;
  /** A category league's days: each category's standing at the end of the day. */
  columns: CategoryColumn[];
}

/** The score at one point of the week. */
export interface RacePoint {
  /**
   * On the week's axis: 0 before the first day, i + 1 the end of day i; now sits halfway through
   * today.
   */
  x: number;
  you: number;
  opp: number;
  margin: number;
  kind: RacePointKind;
  from: DayTotalsFrom | null;
}

/** One day of the race. */
export interface RaceDay {
  index: number;
  /** YYYY-MM-DD */
  date: string;
  /** "Tue" */
  dow: string;
  kind: DayKind;
  /** The day's own points: the final, or what today and the days ahead are expected to finish at. */
  you: number;
  opp: number;
  /** The running margin at the day's end. */
  margin: number;
  projected: boolean;
}

/** A lead that changed hands. */
export interface LeadChange {
  /** Where on the week's axis the margin crossed zero, and the day it happened in. */
  x: number;
  day: number;
  to: Leader;
  projected: boolean;
}

/** The widest lead each side has held; the projection doesn't count. */
export interface WidestLeads {
  you: RacePoint | null;
  opp: RacePoint | null;
}

/** Every category's standing at the end of a finished day, or today so far. */
export interface CategoryColumn {
  day: number;
  x: number;
  kind: RacePointKind;
  cells: { [key: string]: CategoryCell };
  won: number;
  lost: number;
  tied: number;
}

/** One category's standing at the end of a day. */
export interface CategoryCell {
  you: number | null;
  opp: number | null;
  leader: Leader | null;
}

/** Where a category league's week is heading. */
export interface CategoryFinish {
  /**
   * The categories you are projected to win, lose and tie. Fewer than the league has when one can't be
   * projected.
   */
  record: CategoryRecord;
  /**
   * Both sides' projected totals. A category that can't be projected, or that one side has no total
   * in, is left out.
   */
  categories: WeekCategory[];
}

/** The matchup, day by day and stat by stat. */
export interface DeskMatchup {
  days: DuelDay[];
  /** The week so far, as ESPN holds it, with the score it stands at and the one it is heading for. */
  week: WeekSummary;
  now: PointsPerSide;
  projected: PointsPerSide;
  /** A category league: how the week as ESPN holds it is projected to end. */
  finish?: CategoryFinish | null;
  bars: StatBar[];
}

/** One day of the matchup. */
export interface DuelDay {
  day: number;
  kind: DayKind;
  rows: DuelRow[];
  you: DuelSideDay;
  opp: DuelSideDay;
  /**
   * The spots are today's, not the day's own: a finished day with no record, and the opponent's days
   * ahead.
   */
  spotsAsToday: FlagPerSide;
  /** The day, stat by stat. */
  bars: StatBar[];
}

/** One spot on a day, side against side. */
export interface DuelRow {
  key: string;
  slot: string;
  group: SeatGroup;
  you: DuelPlayer | null;
  opp: DuelPlayer | null;
  /** Who leads the spot, by the points that count. */
  edge: Leader | null;
}

/** One player in a day's duel. */
export interface DuelPlayer {
  id: number;
  name: string;
  team: string;
  nbaId: number | null;
  injury: string | null;
  /** That day's game, with its box score once it has one. */
  game: DayGame | null;
  /** Counts toward the team's day: an active spot, a game, not ruled out. */
  counts: boolean;
  /** Points scored (final or live), else what he is expected to score. */
  fpts: number | null;
  projected: boolean;
  /**
   * What he is expected to finish a game that is on with: what he has, and what the rest of it is
   * worth.
   */
  finishFpts?: number | null;
  /**
   * Your side only: put there by a staged move; the free agent a previewed add brings in; moved to
   * another spot to make room for him; the player that add drops, in a row of his own.
   */
  staged: boolean;
  incoming: boolean;
  shifted: boolean;
  outgoing: boolean;
}

/** One side's day in the matchup. */
export interface DuelSideDay {
  /** Points so far today, the final of a finished day, none ahead. */
  actual: number | null;
  /** What today and the days ahead are expected to finish at; a finished day's final. */
  projected: number | null;
  /** The box scores of the players who count, added up. */
  line: BoxScore;
  hasLine: boolean;
  /** A category league: that with what is expected of the games still to finish (`DayTotal::line`). */
  expected?: BoxScore | null;
  live: number;
  done: number;
  toPlay: number;
}

/** One thing for each side of the matchup: yours and your opponent's. */
export interface FlagPerSide {
  you: boolean;
  opp: boolean;
}

/** One stat, side against side. */
export interface StatBar {
  key: string;
  label: string;
  you: number;
  opp: number;
  lowerIsBetter: boolean;
  isRate: boolean;
  leader: Leader | null;
  /** The headline: fantasy points. */
  headline: boolean;
  /** A projection, not a result. */
  projected: boolean;
  /**
   * The sides with no number in it, which is sent as a 0: an ERA before the first out. Nobody leads
   * it. Left out where both have one.
   */
  without?: FlagPerSide | null;
}

/** The matchup so far, player by player. */
export interface WeekSummary {
  you: WeekSide;
  opp: WeekSide;
  /** Some day has been played or is under way. */
  started: boolean;
  /** Finished days whose spots are today's, so who counted there is approximate. */
  approximate: number[];
}

/** One side's players over the matchup so far. */
export interface WeekSide {
  /** Best first: counted points, then bench points, then name. */
  players: WeekScorer[];
  counted: number;
  benched: number;
}

/** What one player has scored for his side this week. */
export interface WeekScorer {
  id: number;
  name: string;
  team: string;
  nbaId: number | null;
  /** Points scored in an active spot, a game under way included, and how many games. */
  counted: number;
  games: number;
  /** A category league: the box scores of those games, added up. */
  line?: BoxScore | null;
  /** Points scored on the bench or IR: shown, never counted. */
  benched: number;
  benchGames: number;
  /** A game that counts is under way. */
  live: boolean;
  /** Off the roster since. */
  gone: boolean;
}

/** Free agents to weigh against what is staged on the Week desk. */
export interface PoolRequest {
  /**
   * Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null},
   * "live": null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
   */
  week?: WeekFacts;
  desk?: DeskFacts;
  /**
   * Left out, it reads as {"staged": {}, "held": [], "drops": [], "add": null, "mode": "espn",
   * "view_day": null}.
   */
  choices?: ChoicesIn;
  /** The free agents to weigh, as the backend's search ranks them. Left out, it reads as []. */
  pool?: MarketFreeAgent[];
  ask?: PoolAsk;
}

/** Everyone, by what he adds to the week. */
export interface PoolAskWeek {
  ask: "week";
}

/** Everyone, by what he adds on a day. */
export interface PoolAskDay {
  ask: "day";
  day: number;
}

/** Everyone he could replace, from the day his add counts. `day` when the list is one day's. */
export interface PoolAskDrops {
  ask: "drops";
  player: number;
  day?: number | null;
  from?: number | null;
}

/** Everyone who could take a roster player's place from a day on. */
export interface PoolAskReplace {
  ask: "replace";
  player: number;
  from?: number | null;
}

/** The free agents weighed, and what each does to the week. */
export interface PoolAnswer {
  /** The day searched, when one was asked for: never one already played. */
  day: number | null;
  /** Open roster spots: an add needs no drop. */
  room: number;
  /** Each day's active spots no game fills. */
  open: number[];
  /**
   * The same by the kind of player a spot is for, in a sport with more than one: baseball's hitters,
   * then its pitchers.
   */
  open_by_kind?: number[][];
  /** The roster is priced over the rest of the season, so a row assumes the cheapest player to lose. */
  priced: boolean;
  /** Best first. */
  rows: PoolRow[];
  /** When asked for one player's `drops`: each player he could replace. */
  drops: Gain[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One free agent weighed. */
export interface PoolRow {
  player: number;
  worth: FreeAgentWorth;
  /**
   * How often he is expected to play, in a sport whose players take turns. `worth` is then a game he
   * plays.
   */
  turns?: FreeAgentTurns | null;
  strip: FreeAgentDay[];
  /** What he does to the week, and who leaves for him. */
  best: Gain | null;
}

/** What a free agent is worth a game, and by whose figure. */
export interface FreeAgentWorth {
  /** Points a game. */
  value: number;
  /** From the engine's prices (expected points), not his recent average. */
  live: boolean;
}

/** What a move does to your projected week: with one player given up, or none into an open spot. */
export interface Gain {
  drop: number | null;
  week: number;
  /** The same change, day by day. */
  byDay: number[];
}

/** One macro asked of a team's week, with the facts the desk reads for it. */
export interface MacroRequest {
  /** The team's week, as `/v1/week` takes it. */
  week: WeekFacts;
  /**
   * The stream lanes, pickups still to be made and protections a drop is checked against, and the
   * pool's teams' games.
   */
  desk?: DeskFacts;
  /**
   * The free agents `@fa` weighs, as the backend's search ranks them for the week. Left out, it reads
   * as [].
   */
  pool?: MarketFreeAgent[];
  /** The macro, and what it was asked with. */
  ask: MacroAsk;
}

/** The macro that was typed, and where. */
export interface MacroAsk {
  /** Which macro. */
  name: MacroName;
  /** `@fa:N`'s N; `FA_DEFAULT` when none. */
  n?: number | null;
  /** The day the prompt is in, by index; none: today. */
  day?: number | null;
  /** The reader's IANA zone, for tip times; ET when none or unknown. */
  tz?: string | null;
}

/** Who a macro names, or why it names nobody: `picks` with `about`, or `error` alone. */
export interface MacroAnswer {
  /** The players it names, the best answer first. There may be none of them: nobody is out tonight. */
  picks?: MacroPick[] | null;
  /** What the list is ("your players ruled out for Tue 12/22"). */
  about?: string | null;
  /** Why it can't name anyone here, for the person who typed it. */
  error?: string | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A player a macro names, with why. */
export interface MacroPick {
  /** The player, as the terminal names him. */
  player: ShellPlayer;
  /** Why he is named ("BE · LAL 6:30P"). */
  note: string;
}

/** One ask, with the facts the backend read for it: only those the ask needs. */
export interface TerminalReadRequest {
  /**
   * The team's week. No days for the night's games asked outside a team. Left out, it reads as
   * {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null}, "live": null,
   * "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
   */
  week?: WeekFacts;
  /**
   * The stream lanes, pickups still to be made, protections and add limits, and the pool's teams'
   * games.
   */
  desk?: DeskFacts;
  /**
   * For `free_agents`: the week's free agents, as the backend's search ranks them. Left out, it reads
   * as [].
   */
  pool?: MarketFreeAgent[];
  /** For `games`: the night's games. */
  games?: NbaGame[];
  /** For `pickups`: those still to be made, soonest first, then the last week's, newest first. */
  pickups?: StoredPickup[];
  /** What to read; the pickups when none is named. */
  ask?: ReadAsk;
  /** The reader's IANA zone, for times; ET when none or unknown. */
  tz?: string | null;
}

/** One NBA game as the backend reads it (`GameInfo`). */
export interface NbaGame {
  game_id?: string | null;
  home_team?: string;
  away_team?: string;
  home_score?: number | null;
  away_score?: number | null;
  /** "scheduled", "in_progress" or "final". */
  status?: string;
  period?: number | null;
  /** "PT04M12.00S" */
  game_clock?: string | null;
  /** "19:30" */
  start_time_et?: string | null;
  /** YYYY-MM-DD: the date it is on, where the asked one stands for a week of games. */
  game_date?: string | null;
}

/** One pickup as the backend stores it (`ScheduledPickup`). */
export interface StoredPickup {
  id: number;
  nba_date: string;
  /** "pending", "executed", "skipped", "failed", "cancelled" or "expired". */
  status: string;
  reason?: string | null;
  detail?: string | null;
  add: PickupPlayer;
  drop?: PickupPlayer | null;
  /** When it is first tried, and when a deferred one is tried again. (RFC 3339) */
  not_before_at: string;
  /** (RFC 3339) */
  next_attempt_at?: string | null;
  /** (RFC 3339) */
  executed_at?: string | null;
  seated_slot?: string | null;
  lane_id?: number | null;
}

/** A player of a stored pickup. */
export interface PickupPlayer {
  player_id: number;
  name: string;
  team?: string | null;
  nba_player_id?: number | null;
}

/** The pickups scheduled, and what became of the last week's. */
export interface ReadAskPickups {
  what: "pickups";
}

/** The score, and one day of it spot against spot (none: today's). */
export interface ReadAskMatchup {
  what: "matchup";
  day?: number | null;
}

/** The free agents, by what each adds. */
export interface ReadAskFreeAgents {
  what: "free_agents";
  /** The day he has to play, by index; none: anyone, by the week. */
  day?: number | null;
  /** "C", "G", "PG/SF": any of the positions named. */
  pos?: string | null;
  n?: number | null;
  status?: WaiverStatus | null;
}

/** A roster over the week. */
export interface ReadAskRoster {
  what: "roster";
  /** The opponent's. */
  them?: boolean;
}

/** A night's games, and who of the matchup plays in each. */
export interface ReadAskGames {
  what: "games";
  /** YYYY-MM-DD. */
  date: string;
}

/** The score, and one day of it spot against spot. */
export interface TerminalReadMatchup {
  what: "matchup";
  week: WeekTag;
  /** "points" or "categories". */
  format: string;
  you: SideScore;
  opp: SideScore;
  /** A category league: the categories each side leads now. */
  record: MatchupRecord | null;
  categories: StatBar[];
  day: MatchDay | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** The week a team's answer is about. */
export interface WeekTag {
  period: number;
  /** "Dec 14 – 20" */
  range: string | null;
}

/** One side of the matchup. */
export interface SideScore {
  name: string;
  /** Points so far and the projected finish; none in a category league, which `record` scores. */
  now: number | null;
  projected: number | null;
  /** Starts still to play this week. */
  left: number;
}

/** A category league's score. */
export interface MatchupRecord {
  won: number;
  lost: number;
  tied: number;
}

/** One day, spot against spot. */
export interface MatchDay {
  index: number;
  /** Its folder: "tue", or "tue-12-15" when a week has two Tuesdays. */
  key: string;
  /** "Tue 12/15" */
  label: string;
  kind: DayKind;
  you: MatchDaySide;
  opp: MatchDaySide;
  rows: MatchDayRow[];
  /**
   * The spots are today's, not the day's own: how the opponent stands on a day ahead, and either side
   * on a finished day nobody recorded.
   */
  asToday: FlagPerSide;
}

/** One side's day: its points, and how many of its players are live, done and still to play. */
export interface MatchDaySide {
  actual: number | null;
  projected: number | null;
  live: number;
  done: number;
  toPlay: number;
}

/** One lineup spot, and who is in it on each side. */
export interface MatchDayRow {
  slot: string;
  group: SeatGroup;
  you: MatchDayPlayer | null;
  opp: MatchDayPlayer | null;
  /** Who leads the spot, by the points that count. */
  edge: Leader | null;
}

/** A player in a spot, with his night. */
export interface MatchDayPlayer {
  player: TerminalPlayer;
  game: TerminalGame | null;
  /** Scored, or expected (`projected`). */
  points: number | null;
  projected: boolean;
  counts: boolean;
  health: string | null;
}

/** The free agents, by what each adds. */
export interface TerminalReadFreeAgents {
  what: "free_agents";
  week: WeekTag;
  /** The day they play, when the ask is a day's. */
  day: DayTag | null;
  /** The first day an add made now counts, once that is no longer today. */
  addsFrom: DayTag | null;
  /** The gains are a pickup's made for `day`, not now. */
  scheduled: boolean;
  /** The active spots of `day` no game fills: a game there benches nobody. */
  open: number | null;
  /** Open roster spots: an add needs no drop. */
  room: number;
  /** The player every row gives up, when they all give up the same one. */
  drop: TerminalPlayer | null;
  adds: MatchupAdds | null;
  /** How many fit the ask; `rows` are the best of them. */
  found: number;
  rows: FreeAgentRow[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A day of the week as the shell names it. */
export interface DayTag {
  index: number;
  /** Its folder: "tue", or "tue-12-15" when a week has two Tuesdays. */
  key: string;
  /** "Tue 12/15" */
  label: string;
  kind: DayKind;
}

/** A free agent, and what he adds. */
export interface FreeAgentRow {
  player: ShellPlayer;
  /** Who he plays on `day`: "@LAL". */
  opp: string | null;
  /** What he adds to `day`, and to the week. */
  day: number | null;
  week: number;
  /** Points a game: over `day` or the games left where the engine prices him, else his recent average. */
  worth: number;
  season: number;
  /** The days left he plays, by index. */
  plays: number[];
  health: string | null;
  waivers: boolean;
  /** Who is given up for him, when the rows don't all give up the same player. */
  drop: TerminalPlayer | null;
}

/** A side's players, in lineup order. */
export interface TerminalReadRoster {
  what: "roster";
  week: WeekTag;
  team: string;
  /** The opponent's. */
  them: boolean;
  days: DayTag[];
  /** The day the spots are from. */
  spots: DayTag | null;
  rows: RosterRow[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A roster spot, and who is in it. */
export interface RosterRow {
  slot: string;
  group: SeatGroup;
  /** None: an open spot. */
  player: ShellPlayer | null;
  /** Each day's game, none on a day without one. */
  days: (RosterCell | null)[];
  /** His games still to finish, those he is ruled out of left out. */
  left: number;
  /** Expected points a game this week, and over the rest of the season. */
  worth: number | null;
  season: number | null;
  health: string | null;
  /** Why he is out, or may be. */
  reason: string | null;
  notes: string[];
}

/** A player's game on a day. */
export interface RosterCell {
  state: CellState;
  opp: string | null;
  /** Scored, or expected. */
  points: number | null;
  counts: boolean;
}

/** A night's games. */
export interface TerminalReadGames {
  what: "games";
  /** YYYY-MM-DD, and "Tue 12/22". */
  date: string;
  label: string;
  /** The night's day of the team's week; none outside a team, and on a night of another week. */
  day: DayTag | null;
  games: NightGame[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** One of them, and who of the matchup plays in it. */
export interface NightGame {
  id: string | null;
  away: string;
  home: string;
  awayScore: number | null;
  homeScore: number | null;
  state: NightGameState;
  /** "7:30P", "Q3 4:12", "final". */
  when: string;
  /** Who of the matchup plays in it, those in the lineup first. */
  you: NightGamePlayer[];
  opp: NightGamePlayer[];
}

/** A player of the matchup who plays in it. */
export interface NightGamePlayer {
  player: TerminalPlayer;
  /** Scored so far; none before the tip. */
  points: number | null;
  /** In the lineup, so his points count. */
  counts: boolean;
  health: string | null;
}

/** The pickups scheduled, what became of the last week's, and the adds left. */
export interface TerminalReadPickups {
  what: "pickups";
  week: WeekTag;
  adds: MatchupAdds | null;
  /** Still to be made, soonest first. */
  waiting: PickupRow[];
  /** The last week's, newest first. */
  done: PickupRow[];
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/** A pickup, as the shell prints it. */
export interface PickupRow {
  id: number;
  /** The day it is for: "Thu 12/24". */
  day: string;
  add: TerminalPlayer;
  team: string | null;
  drop: TerminalPlayer | null;
  status: string;
  /** When it is tried, or was made, on the reader's clock: "Wed 12/23 7:05P". None once it is due. */
  at: string | null;
  /** Why it waits, where he went, or why it didn't go through. */
  note: string | null;
  /** A stream lane's: the lane made it and cancels it. */
  lane: boolean;
}

/** One write asked of a team's week, with the facts the desk reads for it. */
export interface WritePlanRequest {
  /** The team's week, as `/v1/week` takes it. */
  week: WeekFacts;
  /**
   * The stream lanes, pickups still to be made, protections and add limits a write is checked against,
   * and the pool's teams' games.
   */
  desk?: DeskFacts;
  /**
   * The free agents the market's search lists for the week: an `add` names one of them. Left out, it
   * reads as [].
   */
  pool?: MarketFreeAgent[];
  /** The write, and where it was typed. */
  ask: WriteAsk;
}

/** The write that was typed, and where. */
export interface WriteAsk {
  /** The team's name, as the plan prints it. */
  team: string;
  /** The day the prompt is in, by index; none: today (a lineup write) or now (an add or a drop). */
  day?: number | null;
  op: WriteOp;
  /** The reader's IANA zone, for tip times; ET when none or unknown. */
  tz?: string | null;
  /**
   * `auto` on today: today's lineup as the lineup editor fills it, which knows ESPN's locks and Dime's
   * pins; the slot of each player it moves.
   */
  today?: [number, number][] | null;
}

/** Each takes the other's spot. */
export interface WriteOpSwap {
  kind: "swap";
  a: number;
  b: number;
}

/** Into the first open spot he can play, or in place of a starter with no game. */
export interface WriteOpStart {
  kind: "start";
  p: number;
}

/** To the bench. */
export interface WriteOpBench {
  kind: "bench";
  p: number;
}

/** Off the roster, now. */
export interface WriteOpDrop {
  kind: "drop";
  p: number;
}

/**
 * A free agent picked up, into an open spot (`drop` none) or in place of one of yours; on a later day
 * the prompt is in, a pickup scheduled for that day.
 */
export interface WriteOpAdd {
  kind: "add";
  fa: number;
  drop?: number | null;
  /**
   * Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no
   * game.
   */
  bench?: boolean;
}

/** An injured player to an IR spot. */
export interface WriteOpIr {
  kind: "ir";
  p: number;
}

/** The best lineup for the day, or for every day left in the week. */
export interface WriteOpAuto {
  kind: "auto";
  week?: boolean;
}

/** A pickup scheduled for a later day, called off. */
export interface WriteOpCancel {
  kind: "cancel";
  pickup: number;
}

/**
 * Each `[player, slot]` into that slot on the day, as one lineup write: a lineup Dime proposed (a
 * chip), checked as ESPN checks any lineup.
 */
export interface WriteOpSet {
  kind: "set";
  moves: number[][];
}

/** What a write will do and the write that makes it: `plan` with `write`, or `error` alone. */
export interface WritePlanAnswer {
  plan?: WritePlan | null;
  write?: PlannedWrite | null;
  /** Why it can't be made, for the person who typed it. */
  error?: string | null;
  /** How long it took to work out, in milliseconds. */
  ms: number;
}

/**
 * What a write will do, as the shell prints it. Its `id`, which names the kept plan to its send, is
 * the backend's to give.
 */
export interface WritePlan {
  /** `lineup`, `add`, `drop` or `cancel`. */
  kind: string;
  team: string;
  /** "Tue 12/22": the lineup's day, or the day a pickup is scheduled for. */
  day: string | null;
  moves: WritePlanMove[];
  /** The lineups of a plan for several days, soonest first; `day` and `moves` are a single day's. */
  days?: WritePlanDay[];
  /** The days after it that ESPN carries the lineup into ("Wed–Sun"). */
  carries: string | null;
  add: WritePlanPlayer | null;
  /** The free agent's games from the day he counts (`lands`). */
  games: number | null;
  /** The day he counts from ("Wed"); "then" for a day the week doesn't name. */
  lands: string | null;
  drop: WritePlanPlayer | null;
  /** "Made now, counts today". */
  timing: string | null;
  /** The day a drop made after today's first tip leaves the roster. */
  leaves: string | null;
  /** Scheduled for a later day, not made now. */
  scheduled: boolean;
  /**
   * The lineup is full on a scheduled pickup's day, and he can start all the same; `benched` says
   * whether he does.
   */
  choice: boolean;
  /** The starter with no game who sits if he starts; none when others only shift to make room. */
  over: WritePlanPlayer | null;
  /** He joins the bench on his day, and nobody sits for him. */
  benched: boolean;
  /** What it does to the week, as projected. */
  gain: number | null;
  /** Adds left this matchup before this one. */
  addsLeft: number | null;
}

/** One move of a lineup plan. */
export interface WritePlanMove {
  who: TerminalPlayer;
  /** "start", "bench" or "move". */
  role: string;
  from: string;
  to: string;
  /** "@LAL 7:30P". */
  game: string | null;
  /** "out", "day to day". */
  status: string | null;
  proj: number | null;
  hasGame: boolean;
}

/** One day's lineup in a plan for several. */
export interface WritePlanDay {
  /** "Tue 12/22" */
  day: string;
  moves: WritePlanMove[];
}

/** A player in a plan. */
export interface WritePlanPlayer {
  who: TerminalPlayer;
  /** "SAS", "PF/C · SAS". */
  team: string | null;
  /** His rest-of-season value a game (none: his average stands in). */
  ros: number | null;
  avg: number | null;
}

/** Lineup moves on one ESPN day (`LineupEditorService.apply_manual`). */
export interface PlannedWriteLineup {
  kind: "lineup";
  day: number;
  scoring_period_id: number;
  roster_version: string;
  moves: LineupMove[];
}

/** One slot change: from the slot ESPN's board shows to the one asked for. */
export interface LineupMove {
  player_id: number;
  from_slot_id: number;
  to_slot_id: number;
}

/** Several days' lineups, made in turn, soonest first: ESPN carries each into the days after it. */
export interface PlannedWriteLineups {
  kind: "lineups";
  days: PlannedDayLineup[];
}

/** A day's whole lineup. */
export interface PlannedDayLineup {
  day: number;
  scoring_period_id: number;
  /** Every player's slot, so what is sent is the plan whatever an earlier day's write carried in. */
  lineup: [number, number][];
  /** Its moves from the lineup it will find, as the plan prints them. */
  moves: LineupMove[];
}

/** An add, a drop or both, made now on today's board (`RosterTransactionService.apply`). */
export interface PlannedWriteTransact {
  kind: "transact";
  add: number | null;
  drop: number | null;
  scoring_period_id: number;
  roster_version: string;
}

/**
 * A pickup for a later day, made before that day's games (`ScheduledPickupService.schedule`).
 * `start_over_idle`: on a full lineup he starts over a starter with no game, which the plan has to
 * have said (`Plan::choice`).
 */
export interface PlannedWriteSchedule {
  kind: "schedule";
  add: number;
  drop: number | null;
  day: number;
  scoring_period_id: number;
  start_over_idle: boolean;
}

/** A pickup still to be made, called off (`ScheduledPickupService.cancel`). */
export interface PlannedWriteCancel {
  kind: "cancel";
  pickup: number;
}
