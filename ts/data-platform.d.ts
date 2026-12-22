// Generated from schemas/data-platform.json by python -m gen. Do not edit.

/**
 * The contract of the Court Vision data platform. What the data platform answers the services that
 * call it, and the live sheet the browser gets.
 */

/** a game in the NBA's numbering (nba.games.game_id) */
export type NbaGameId = string & { readonly __is?: "NbaGameId" };

/** a player in the NBA's numbering (nba.players.id) */
export type NbaPlayerId = number & { readonly __is?: "NbaPlayerId" };

/** a player in ESPN's numbering, not the NBA's */
export type EspnPlayerId = number & { readonly __is?: "EspnPlayerId" };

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
