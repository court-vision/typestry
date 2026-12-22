// Generated from schemas/backend.json by python -m gen. Do not edit.

/**
 * The contract of the Court Vision backend. What the backend serves other services, and the commands
 * it sends the durable flows.
 */

/** a Court Vision user (usr.users.id) */
export type UserId = number & { readonly __is?: "UserId" };

/** a team someone saved in Court Vision (usr.teams.team_id), not an NBA team */
export type TeamId = number & { readonly __is?: "TeamId" };

/** a player in ESPN's numbering, not the NBA's (nba.players.id) */
export type EspnPlayerId = number & { readonly __is?: "EspnPlayerId" };

/** a day of the season in ESPN's count (its scoringPeriodId) */
export type EspnDayId = number & { readonly __is?: "EspnDayId" };

/** What a step did about a pickup. An answer, never an error, so nothing retries a step that gave one. */
export type PickupOutcome =
  /** write: the row is in (this call's, or an earlier run of it) */
  | "stored"
  /** write: that player already has a pending pickup on the team */
  | "duplicate"
  /** write: the player to drop holds an active stream lane */
  | "refused"
  /** write: the id is another pickup's, or one the table's sequence never handed out */
  | "conflict"
  /** cancel: it was pending, and now it is off */
  | "cancelled"
  /** cancel: it had already ended */
  | "not_pending"
  /** cancel: an attempt has its move out with no answer yet, so it can't be called back */
  | "in_progress"
  /** cancel, attempt: no such pickup of this team's that the flow times */
  | "not_found"
  /** attempt: this call ran the attempt (the row says how it went) */
  | "attempted"
  /** attempt: not due yet, or another attempt holds it */
  | "waiting"
  /** attempt: it had already ended */
  | "settled";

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

/** A pickup the backend has checked against the board and the pool, to store and to make at its time. */
export interface SchedulePickup {
  /** whose pickup it is */
  user_id: UserId;
  /** the team it is for */
  team_id: TeamId;
  /** the free agent to add */
  add_player_id: EspnPlayerId;
  /** the player to release; none when a seat is open */
  drop_player_id?: EspnPlayerId | null;
  /** the add's name, for the emails and the desk */
  add_name: string;
  /** the add's NBA team, abbreviated */
  add_team?: string | null;
  /** the drop's name */
  drop_name?: string | null;
  /** the drop's NBA team, abbreviated */
  drop_team?: string | null;
  /** the day the pickup is for */
  scoring_period_id: EspnDayId;
  /** that day on the calendar (YYYY-MM-DD) */
  nba_date: string;
  /** when the first attempt is made (RFC 3339) */
  not_before_at: string;
  /** the day's first tip, after which it has expired; none: until the day passes (RFC 3339) */
  deadline_at?: string | null;
  /** whether Dime scheduled it */
  made_by_autopilot?: boolean;
}

/** What a step or a command answers about one pickup. */
export interface PickupAnswer {
  /** what happened */
  outcome: PickupOutcome;
  /** the pickup as the desk shows it (a ScheduledPickup), passed on unread */
  pickup?: { [key: string]: unknown } | null;
  /** when the next attempt is due, while it is pending: the flow's timer (RFC 3339) */
  due_at?: string | null;
  /** duplicate, refused, conflict: why */
  error?: PickupRefusal | null;
}

/** Why a pickup wasn't stored, for the desk to show. */
export interface PickupRefusal {
  /** the API's code for it */
  error_code: string;
  /** the sentence the desk shows */
  message: string;
  /** what the desk needs to explain it */
  data?: { [key: string]: unknown } | null;
}

/** Call a pickup off, if it is this team's and nothing is making it right now. */
export interface CancelPickup {
  /** the team the caller owns */
  team_id: TeamId;
}

/** The envelope around a pickup step's answer. */
export interface PickupStepResp {
  status: ApiStatus;
  message: string;
  data?: PickupAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}
