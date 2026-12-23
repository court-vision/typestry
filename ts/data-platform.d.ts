// Generated from schemas/data-platform.json by python -m gen. Do not edit.

/**
 * The contract of the Court Vision data platform. What the data platform answers the services that
 * call it, and what the live wire sends the browser.
 */

/** a game in the NBA's numbering (nba.games.game_id) */
export type NbaGameId = string & { readonly __is?: "NbaGameId" };

/** a player in the NBA's numbering (nba.players.id) */
export type NbaPlayerId = number & { readonly __is?: "NbaPlayerId" };

/** a player in ESPN's numbering, not the NBA's */
export type EspnPlayerId = number & { readonly __is?: "EspnPlayerId" };

/** a play within its game: the NBA's action number */
export type GamePlayId = number & { readonly __is?: "GamePlayId" };

/** Standard API response statuses */
export type ApiStatus =
  | "success"
  | "error"
  | "skipped"
  | "bad_request"
  | "validation_error"
  | "authentication_error"
  | "authorization_error"
  | "not_found"
  | "conflict"
  | "rate_limited"
  | "server_error";

/** An object of the flows service that this service gives a time. */
export type TimedObject =
  /** one game night, by its date: the post-game pipelines */
  | "Night"
  /** one day's rankings, by its date: the projection, the boards, the scores and the analyst */
  | "Morning"
  /** a job of the calendar, by its name */
  | "Calendar";

/**
 * Where a game night stands, as live stats has it. It is a state and not a change: gofer's clock sends
 * it on until it is taken, and again when it reads differently, and a repeat changes nothing.
 */
export interface NightState {
  /** which night, an Eastern date (YYYY-MM-DD) */
  night: string;
  /** every game of the night is final and its final box score is stored */
  final: boolean;
  /**
   * when a final box score's lines last went into the game log, which the pricing engine reads (RFC
   * 3339)
   */
  lines_at?: string | null;
}

/** What an object answers something it is told. */
export interface Taken {
  /** when it acts on it; none when it had nothing to do about it (RFC 3339) */
  due_at?: string | null;
}

/** Something the pricing engine reads has changed: it prices again. */
export interface Poke {
  /** what changed, for the logs */
  why: string;
}

/** The answer of a live-stats call. */
export interface LiveStatsResponse {
  status: ApiStatus;
  message: string;
  data: LiveStatsData;
}

/** What one call for the live stats did. */
export interface LiveStatsData {
  pipeline_name: string;
  /** how the run went, or "skipped" when the route answered without one */
  status: string;
  records_processed?: number;
  games_total?: number;
  /** every game of the night is final */
  all_games_complete?: boolean;
  duration_seconds?: number | null;
  /**
   * No game is on: no games today, more than 15 minutes before the first tip, or every game final and
   * stored. Nothing was read, and gofer asks every 15 s instead of every 5 until an answer isn't
   * quiet. A run that read box scores, or lost the run lock to one that is reading them, is not quiet.
   */
  quiet?: boolean;
  /** the night as this run left it; null when nothing ran, or when it could not be read back */
  sheet?: LiveSheet | null;
  /**
   * The games whose plays are to be read now: those in play, and those just over until their plays
   * have been read to the end or the night has settled (its box scores stored for good, 15 minutes
   * after the last final; the night's own run reads what is left). Only named beside a sheet. gofer
   * asks POST /v1/internal/live-plays for them, beside this call's own beat, so a slow read of the
   * plays holds up no stat line. Null when there are none.
   */
  plays_due?: NbaGameId[] | null;
  /**
   * where the night stands, for the flow that runs it; null before the games start, on a day without
   * any, and when it could not be read
   */
  night?: NightState | null;
}

/** The night as a live run left it, or the part of it that changed. */
export interface LiveSheet {
  /** the night, an Eastern date (YYYY-MM-DD) */
  game_date: string;
  /** the newest stamp on the sheet: UTC, written without an offset */
  written_at: string | null;
  games: LiveSheetGame[];
  lines: LiveSheetLine[];
}

/** A game's newest score snapshot (nba.live_game_score_snapshots). */
export interface LiveSheetGame {
  game_id: NbaGameId;
  home_team: string;
  away_team: string;
  home_score: number;
  away_score: number;
  period: number | null;
  /** time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S) */
  game_clock: string | null;
  /** 1 scheduled, 2 in play, 3 final */
  game_status: number;
  /** when the snapshot was taken: UTC, written without an offset */
  captured_at: string | null;
}

/**
 * One player's line in one game as the run left it: the fields of the backend's GET
 * /v1/live/players/today (LivePlayerItem), so a screen can lay it over the answer it holds.
 */
export interface LiveSheetLine {
  player_id: NbaPlayerId;
  espn_id: EspnPlayerId | null;
  player_name: string;
  game_id: NbaGameId;
  /** the night, an Eastern date (YYYY-MM-DD) */
  game_date: string;
  /** 1 scheduled, 2 in play, 3 final */
  game_status: number;
  period: number | null;
  /** time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S) */
  game_clock: string | null;
  fpts: number;
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  tov: number;
  min: number;
  fgm: number;
  fga: number;
  fg3m: number;
  fg3a: number;
  ftm: number;
  fta: number;
  /** when the line was written, which every run does: UTC, written without an offset */
  last_updated: string | null;
}

/** Which games to read the plays of. */
export interface LivePlaysRequest {
  /** the night, an Eastern date (YYYY-MM-DD) */
  game_date: string;
  games: NbaGameId[];
}

/** The answer of a live-plays call. */
export interface LivePlaysResponse {
  status: ApiStatus;
  message: string;
  data: LivePlaysData;
}

/** What one call for the plays did. */
export interface LivePlaysData {
  /** a game whose plays did not change is not here */
  changes: PlaysChange[];
  /**
   * asked for, and the NBA's file could not be read, or its plays could not be stored. The next
   * live-stats answer names them again
   */
  unread: NbaGameId[];
}

/** What changed in one game's plays, from the revision before `rev`. */
export interface PlaysChange {
  game_id: NbaGameId;
  /** the night, an Eastern date (YYYY-MM-DD) */
  game_date: string;
  /**
   * Each change adds one. A subscriber at `rev` - 1 lays this over what it has; one further back has
   * missed a change and reads the game again. The first is 1, on no plays.
   */
  rev: number;
  /** the game is over */
  final: boolean;
  /** new, or changed: each replaces the play with its `play_id` */
  plays: GamePlay[];
  /** taken back by the NBA */
  gone: GamePlayId[];
}

/**
 * One play, in Court Vision's words: the fields of the backend's GET /v1/games/{date}/{game_id}/plays,
 * so a screen can lay it over the answer it holds, and when it happened.
 */
export interface GamePlay {
  play_id: GamePlayId;
  /**
   * its place in the game: plays sorted by this are in order. A late entry gets the place it belongs
   * in
   */
  position: number;
  /** 1-4, then 5 and up for overtimes */
  period: number;
  /** time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S) */
  clock: string;
  /**
   * the NBA's word: 2pt, 3pt, heave, freethrow, rebound, steal, block, turnover, foul, violation,
   * substitution, timeout, jumpball, period, game; others can appear
   */
  kind: string;
  /** whose play it is; null for the game's own, such as a period's end */
  team: string | null;
  /** null for a team's play */
  player_id: NbaPlayerId | null;
  /** his name as the NBA shortens it (V. Wembanyama) */
  player: string | null;
  /** what happened, without the player's name */
  words: string;
  /** what goes beside it: the assist, his points so far */
  note: string | null;
  /** whether a shot or a free throw went in; null for any other play */
  made: boolean | null;
  /** points it scored */
  points: number;
  /** after it */
  home_score: number;
  away_score: number;
  /** everyone in it: whose play it is, the assister, the fouled */
  players: NbaPlayerId[];
  /** (RFC 3339) */
  happened_at: string | null;
}

/** An object asks what there is to do now. */
export interface Look {
  /** when it was due: a look that comes late is for the moment it was set for (RFC 3339) */
  due_at?: string | null;
  /** a Night's memory */
  night?: NightMemory | null;
}

/**
 * What a Night object keeps of its night between looks: each answer carries the whole of it, and the
 * next look sends it back.
 */
export interface NightMemory {
  /** live stats has every game final and stored */
  final?: boolean;
  /** the night's game log and season lines are stored, and what reads them has been told */
  game_logs?: boolean;
  /** the record (nba.pipeline_batches) of the stretch of pipelines now running, while one is */
  batch?: string | null;
}

/** The envelope around a look's answer. */
export interface LookStepResp {
  status: ApiStatus;
  message: string;
  data?: LookAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/**
 * What one look did, and what follows from it. A look does one thing (runs one pipeline, say) and
 * answers now as its next time while there is more, so each thing is a step of its own in the flow. A
 * pipeline that failed is an answer like any other, with the time it is tried again.
 */
export interface LookAnswer {
  /** what it did or found, in words, for the logs */
  did: string;
  /** when the object looks next; none when there is nothing left to come back for (RFC 3339) */
  due_at?: string | null;
  /** what the pricing engine reads has moved: it is poked */
  reprice?: boolean;
  /** the times this sets for other objects */
  timed: Timer[];
  /** a Night's memory from here on */
  night?: NightMemory | null;
}

/** When an object has to look next. */
export interface Timer {
  /** which kind of object */
  object: TimedObject;
  /** which one */
  key: string;
  /** when it is due (RFC 3339) */
  due_at: string;
}

/** The envelope around the timers. */
export interface TimersStepResp {
  status: ApiStatus;
  message: string;
  data?: Timers | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/** Every time that is set as the database has it now: what the flows service restores its own from. */
export interface Timers {
  /** one per object that has something to come back for */
  timers: Timer[];
}

/** Response for POST /v1/internal/night-prices. */
export interface NightPricesResponse {
  status: ApiStatus;
  message: string;
  data: NightPricesKept;
}

export interface NightPricesKept {
  /** (YYYY-MM-DD) */
  game_date: string;
  /** Players whose game that night is still to come */
  players: number;
  /** Prices stored: first ones of the day, and those that moved */
  kept: number;
  /** Set once every game of the day has begun: gofer does not call again before then (RFC 3339) */
  rest_until: string | null;
}
