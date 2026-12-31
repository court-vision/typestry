// Generated from schemas/data-platform.json by python -m gen. Do not edit.

/**
 * The contract of the Court Vision data platform. What the data platform answers the services that
 * call it, and what the live wire sends the browser.
 */

/** a game in its sport's own numbering: the NBA's for basketball (nba.games.game_id) */
export type LiveGameId = string & { readonly __is?: "LiveGameId" };

/** a game in the NBA's numbering (nba.games.game_id) */
export type NbaGameId = string & { readonly __is?: "NbaGameId" };

/** a player in the NBA's numbering (nba.players.id) */
export type NbaPlayerId = number & { readonly __is?: "NbaPlayerId" };

/** a player in ESPN's numbering, not the NBA's */
export type EspnPlayerId = number & { readonly __is?: "EspnPlayerId" };

/** a play within its game: the NBA's action number */
export type GamePlayId = number & { readonly __is?: "GamePlayId" };

/** a team someone saved in Court Vision (usr.teams.team_id), not an NBA team */
export type TeamId = number & { readonly __is?: "TeamId" };

/** a stored news item (nba.news_items.id) */
export type NewsItemId = number & { readonly __is?: "NewsItemId" };

/** a fantasy league as Court Vision keeps it (usr.leagues.id), not ESPN's number for it */
export type LeagueId = number & { readonly __is?: "LeagueId" };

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

/** How far a game is, for whoever decides when it is read. */
export type GameStands =
  /** it hasn't begun */
  | "ahead"
  /** it is being played */
  | "on"
  /** it is over, and its numbers can still be corrected: it is read some minutes more */
  | "final"
  /** it is over and stored for good: there is nothing left to read */
  | "stored";

/** An object of the flows service that this service gives a time. */
export type TimedObject =
  /** one game night, by its date: the post-game pipelines */
  | "Night"
  /** one day's rankings, by its date: the projection, the boards, the scores and the analyst */
  | "Morning"
  /** a list of pipelines run for one date, by the list's name and the date: `night/2026-12-28` */
  | "Plan"
  /** a job of the calendar, by its name */
  | "Calendar"
  /** an outside source, by its name: read on the clock's beat */
  | "Source"
  /** what the stored news says about a player's next game, read by a model. The key is `nba` */
  | "NewsReader"
  /**
   * a team somebody saved, by its id. Not given a time from here any more: the backend is told what
   * came in, and says whose times it moves
   */
  | "Team"
  /**
   * a fantasy league somebody here has a team in, by its id: whether ESPN's answer about it has
   * changed
   */
  | "League";

/** Whether a player plays, as every source together has it. */
export type Verdict =
  /** he doesn't play */
  | "out"
  /** he most likely doesn't */
  | "doubtful"
  /** it is open */
  | "questionable"
  /** he is hurt, and nobody has said more about the game */
  | "day_to_day"
  /** he most likely plays */
  | "probable"
  /** he plays, or nothing says he doesn't */
  | "available"
  /** the sources don't settle it */
  | "unknown";

/** How a run of a pipeline went. */
export type Outcome =
  /** it stored what it is for */
  | "done"
  /** its source doesn't have it yet */
  | "not_ready"
  /** it broke */
  | "failed"
  /** another run of the same pipeline is going */
  | "busy";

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

/** The clock's beat for a source: read it now. */
export interface Tick {
  /** when the beat was (RFC 3339) */
  at: string;
}

/** Something the pricing engine reads has changed: it prices again. */
export interface Poke {
  /** what changed, for the logs */
  why: string;
}

/** The envelope around the games. */
export interface LiveGamesResponse {
  status: ApiStatus;
  message: string;
  data: LiveGames;
}

/** The games of tonight and of the next two days. */
export interface LiveGames {
  games: LiveGame[];
  /**
   * Where tonight stands, once a game of it has begun: a clock that starts after the last game has
   * nothing left to read, and still tells the night's flow. Basketball only.
   */
  night?: NightState | null;
}

/** One game, by when it starts and how far it is. */
export interface LiveGame {
  game_id: LiveGameId;
  /**
   * When it is to start. A read's answer says it again, so a game that was moved is waited for at its
   * new time; null there when nothing stored says (a preseason game), and what the list said stands.
   * In the list it is always given: noon in New York on its day while the league hasn't set a time.
   * (RFC 3339)
   */
  starts_at?: string | null;
  stands: GameStands;
}

/** Which games to read. */
export interface LiveGamesAsk {
  games: LiveGameId[];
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
   * How each game of tonight stands now, and any other that was asked for. One that was asked for and
   * isn't here is no game of tonight's or of a day to come: it isn't asked for again. Null when that,
   * or the night they make up, could not be read: ask again.
   */
  games?: LiveGame[] | null;
  /**
   * Nothing was read: for a clock from before it named its games, which then asks every 15 s instead
   * of every 5. @deprecated It is going away.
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
   * where the night stands, for the flow that runs it; null on a night without games in nba.games (the
   * preseason, which no flow runs), and when it could not be read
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
  /** the object's mark, as its last answer gave it; none: it has none yet */
  mark?: string | null;
  /** a League's: somebody has it open until then; none: nobody has (RFC 3339) */
  open_until?: string | null;
  /**
   * a League's: somebody has been waiting since then to draw it, so only what they need is asked for,
   * and nothing is if it has been since; none: the look is the beat's own (RFC 3339)
   */
  asked_at?: string | null;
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
  /**
   * what the games ahead read as when the last look answered (a fingerprint), so that a change is
   * passed on
   */
  schedule?: string | null;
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
  /**
   * what the next look has to know of this one, for the object to keep and send back, unread; none:
   * what it keeps stands. A Source's says how far it has passed on what it stored: an answer carries
   * everything since the mark it was sent, so one that is lost loses nothing
   */
  mark?: string | null;
  /**
   * the verdict changes teams may want a swap for, oldest first: each goes to its LateScratch object.
   * Left out, it reads as [].
   */
  late_scratches?: LateScratch[];
  /**
   * what Dime hears, by team. The backend works that out now, from what came in. Left out, it reads as
   * []. @deprecated It is going away.
   */
  heard?: Heard[];
  /** what the backend is told, for the teams it is about; none: nothing of that kind */
  came_in?: CameIn | null;
  /**
   * a League's: where our copy of it stands now, whether or not this look changed it, so that a
   * version that didn't get through to the open pages goes with the next look; none: there is no copy,
   * or ESPN didn't answer
   */
  league?: LeagueAt | null;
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

/** A player's verdict for a game not yet tipped has changed, and teams that have him may want a swap. */
export interface LateScratch {
  /** who */
  player_id: NbaPlayerId;
  /** the night of his game, an Eastern date (YYYY-MM-DD) */
  game_date: string;
  /** what it is now: out, doubtful or available */
  verdict: Verdict;
  /** what it was; none: he had no verdict before */
  previous_verdict?: Verdict | null;
  /** the injury, as the source words it */
  reason?: string | null;
  /** which source decided it (nba.player_availability.decided_by) */
  source?: string | null;
  /** when it changed: with the player and the night, which change this is (RFC 3339) */
  changed_at: string;
}

/** What has come in about the players on a team Dime listens for. No answer has one any more (CameIn). */
export interface Heard {
  /** which team */
  team_id: TeamId;
  /** the players whose verdict changed */
  verdicts: VerdictKey[];
  /** the news items about its players */
  news: NewsItemId[];
}

/** A player's verdict for one night, by its key: the reader reads the rest from the database. */
export interface VerdictKey {
  /** who */
  player_id: NbaPlayerId;
  /** the night, an Eastern date (YYYY-MM-DD) */
  game_date: string;
}

/** What a look found that somebody's team may be about. Whose it is, is the backend's to say. */
export interface CameIn {
  /** the players whose verdict became news before their game's tip */
  verdicts: VerdictKey[];
  /** the news items stored that are about a player */
  news: NewsItemId[];
  /** a game was added, dropped or moved to another day or time */
  schedule_moved?: boolean;
}

/**
 * Where our copy of a league stands: its version goes up with every change to what we keep of the
 * league. The live wire passes it on to the open pages, which read the league again. Anybody can
 * listen to the wire, so it never says more about a league than this.
 */
export interface LeagueAt {
  league_id: LeagueId;
  version: number;
}

/** The envelope around a plan. */
export interface PlanStepResp {
  status: ApiStatus;
  message: string;
  data?: PlanAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/** A plan, or when it can be read: a night has none while its games are on. */
export interface PlanAnswer {
  /** what was found, in words, for the logs */
  said: string;
  /** none: not yet */
  plan?: Plan | null;
  /** when it can be read, if that is known (RFC 3339) */
  until?: string | null;
}

/**
 * The pipelines to run for a date. The flow runs them one at a time, each once those before it are
 * done, and tries again what failed or wasn't ready, until the plan closes.
 */
export interface Plan {
  /** the pipelines, each after those it follows */
  steps: PlanStep[];
  /** when nothing is tried again any more (RFC 3339) */
  closes_at: string;
}

/** One pipeline of a plan, and what the flow has to know to run it at the right time. */
export interface PlanStep {
  /** which one */
  pipeline: string;
  /** the pipelines of the plan that have to be done first. Left out, it reads as []. */
  after?: string[];
  /** when it goes ahead without those; none: it never does (RFC 3339) */
  without_them_at?: string | null;
  /** when its source has it at the earliest; none: at any time (RFC 3339) */
  not_before?: string | null;
  /** how often it may fail; none: as often as there is time for */
  tries?: number | null;
  /** how long after a failure it is run again; none: as long as the flow waits for any */
  retry_minutes?: number | null;
  /** what each run of it is sent, unread */
  mark?: string | null;
}

/** Run one pipeline of a plan now. */
export interface RunPipeline {
  /** which one */
  pipeline: string;
  /** its step's mark */
  mark?: string | null;
}

/** The envelope around a run's answer. */
export interface RunStepResp {
  status: ApiStatus;
  message: string;
  data?: RunAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/**
 * How one run went, and what follows from it. When to try again is the flow's to say. A time stands
 * here only where the source has one.
 */
export interface RunAnswer {
  /** how it went */
  outcome: Outcome;
  /** what it did or found, in words, for the logs */
  said: string;
  /**
   * beside `not_ready`: when the source has it. Beside `done`: it stored what there was, and more is
   * expected then. Never beside the others: a failure has no time of its own (RFC 3339)
   */
  until?: string | null;
  /** what the pricing engine reads has moved: it is poked */
  reprice?: boolean;
  /** the times this sets for other objects. Left out, it reads as []. */
  timed?: Timer[];
  /** what the backend is told: that the schedule moved; none: nothing of that kind */
  came_in?: CameIn | null;
  /** pipelines that what it stored calls for: they join the plan. Left out, it reads as []. */
  then?: PlanStep[];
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
