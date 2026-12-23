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

/** a stream lane (usr.stream_lanes.id) */
export type LaneId = number & { readonly __is?: "LaneId" };

/** a scheduled pickup (usr.scheduled_pickups.id) */
export type PickupId = number & { readonly __is?: "PickupId" };

/** something a user asked Dime to do at a time (usr.ai_asks.id) */
export type AskId = number & { readonly __is?: "AskId" };

/** a conversation with Dime (usr.ai_conversations.id) */
export type ConversationId = number & { readonly __is?: "ConversationId" };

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
  /** cancel, attempt: no such pickup of this team's */
  | "not_found"
  /** attempt: this call ran the attempt (the row says how it went) */
  | "attempted"
  /** attempt: not due yet, or another attempt holds it */
  | "waiting"
  /** attempt: it had already ended */
  | "settled";

/** Where the owner hears what a lane did. */
export type LaneNotify =
  /** by email, and on the desk */
  | "email"
  /** on the desk only */
  | "desk";

/**
 * What a step did about a team's stream lanes. An answer, never an error, so nothing retries a step
 * that gave one.
 */
export type LaneOutcome =
  /** start: the lane is in (this call's, or an earlier run of it) */
  | "stored"
  /** start: that spot already has an open lane */
  | "exists"
  /** start: the team has as many open lanes as it may */
  | "limit"
  /** change: done (by this call, or an earlier run of it) */
  | "changed"
  /** change: the lane's pickup is being made right now, so it can't be called off */
  | "busy"
  /** change: the lane had already ended */
  | "ended"
  /** change: no such lane of this team's */
  | "not_found"
  /** start, change: the caller had stopped waiting by the time it ran, so nothing was done */
  | "late"
  /** decide: every decision that was due has been made, or put off to a time */
  | "looked";

/** Where a stream lane stands. */
export type LaneStatus =
  /** it decides who holds its spot, day by day */
  | "active"
  /** it waits for the user: nothing is decided and nothing is scheduled */
  | "paused"
  /** it is over (stopped, or its matchup is) */
  | "ended";

/**
 * What a step did about a team's asks. An answer, never an error, so nothing retries a step that gave
 * one.
 */
export type AskOutcome =
  /** schedule: the ask is in (this call's, or an earlier run of it) */
  | "stored"
  /** schedule: the team has as many asks waiting as it may */
  | "limit"
  /** cancel: it was waiting, and now it is off (by this call, or an earlier run of it) */
  | "cancelled"
  /** cancel: it had already run or closed */
  | "closed"
  /** cancel: no such ask of this team's */
  | "not_found"
  /** schedule: the caller had stopped waiting by the time it ran, so nothing was done */
  | "late"
  /** run: the asks that were due have started, closed, or wait for the check-in running now */
  | "looked";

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

/** An object of the flows service that holds a timer for rows in the database. */
export type TimedObject =
  /** one scheduled pickup, by its id */
  | "Pickup"
  /** a team's stream lanes, by the team's id */
  | "Lane"
  /** a team's asks, by the team's id */
  | "Ask"
  /** a job of the calendar, by its name (question-retention) */
  | "Calendar";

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

/** A stream lane the backend has checked and planned, to store and to decide day by day. */
export interface StartLane {
  /** the id it will have, taken from the table's sequence before the call */
  lane_id: LaneId;
  /** whose lane it is */
  user_id: UserId;
  /** the team it is on */
  team_id: TeamId;
  /** the player whose spot it streams */
  holder_player_id: EspnPlayerId;
  /** his name, for the emails and the desk */
  holder_name: string;
  /** his NBA team, abbreviated */
  holder_team?: string | null;
  /** the first day it decides */
  start_period: EspnDayId;
  /** that day on the calendar (YYYY-MM-DD) */
  start_date: string;
  /** the matchup's last day, and the lane's */
  end_period: EspnDayId;
  /** that day on the calendar (YYYY-MM-DD) */
  end_date: string;
  /** when the first decision is made: the first moment a pickup for its first day can go (RFC 3339) */
  first_decision_at: string;
  /** where the owner hears what it did */
  notify: LaneNotify;
  /** who holds the spot each day, as the backend stores it, passed on unread */
  projection: { [key: string]: unknown };
  /** the team's other lanes that were planned again with it */
  others: LanePlan[];
  /** why it was started, when Dime proposed it */
  reason?: string | null;
  /** Dime's own words for that */
  detail?: string | null;
  /** when the caller stops waiting: a write that would land later doesn't (RFC 3339) */
  good_until: string;
}

/** The projection of a lane that is planned together with one that starts now. */
export interface LanePlan {
  /** the other lane */
  lane_id: LaneId;
  /** how many decisions it had made when it was read: once it has made another, its own plan stands */
  attempts: number;
  /** who holds its spot each day, as the backend stores it, passed on unread */
  projection: { [key: string]: unknown };
}

/** What a step or a command answers about a team's stream lanes. */
export interface LaneAnswer {
  /** what happened */
  outcome: LaneOutcome;
  /** the lane as the desk shows it (a StreamLane), passed on unread */
  lane?: { [key: string]: unknown } | null;
  /** when the team's next decision is due: the flow's timer. None with no active lane (RFC 3339) */
  due_at?: string | null;
  /** the pickups the team's lanes have waiting, each with its time */
  timed: PickupTimer[];
  /** the pickups this step called off, whose timers go */
  dropped: PickupId[];
}

/** A pickup a lane's step stored, for the flow to time. */
export interface PickupTimer {
  /** which pickup */
  pickup_id: PickupId;
  /** when its next attempt is due (RFC 3339) */
  due_at: string;
}

/** Pause, resume or stop one of the team's stream lanes, or change where its owner hears of it. */
export interface ChangeLane {
  /** which lane */
  lane_id: LaneId;
  /** the team the caller owns */
  team_id: TeamId;
  /** what it becomes; none: it stays as it is */
  status?: LaneStatus | null;
  /** where its owner hears of it from now on; none: as before */
  notify?: LaneNotify | null;
  /** why, for the lane's history (paused_by_user, stopped, matchup_over, ...) */
  reason?: string | null;
  /** more about why, in words */
  detail?: string | null;
  /** resuming: the next day it decides */
  next_period?: EspnDayId | null;
  /** resuming: when that decision is made (RFC 3339) */
  next_decision_at?: string | null;
  /** when the caller stops waiting: a change that would land later doesn't (RFC 3339) */
  good_until: string;
}

/** Something the user asked Dime to do at a time, checked by the backend, to store and to run then. */
export interface ScheduleAsk {
  /** the id it will have, taken from the table's sequence before the call */
  ask_id: AskId;
  /** who asked */
  user_id: UserId;
  /** the team it is about */
  team_id: TeamId;
  /** the chat it was asked in */
  conversation_id: ConversationId;
  /** what to do, in the user's words */
  what: string;
  /** when to do it (RFC 3339) */
  due_at: string;
  /** when the caller stops waiting: a write that would land later doesn't (RFC 3339) */
  good_until: string;
}

/** What a step or a command answers about a team's asks. */
export interface AskAnswer {
  /** what happened */
  outcome: AskOutcome;
  /** when the team's asks are looked at next: the flow's timer. None with none waiting (RFC 3339) */
  due_at?: string | null;
}

/** Call off an ask that hasn't run yet. */
export interface CancelAsk {
  /** which ask */
  ask_id: AskId;
}

/** Something the object waits on has changed: look now rather than at its time. */
export interface Look {
  /** what changed, for the logs */
  why: string;
}

/** The envelope around a pickup step's answer. */
export interface PickupStepResp {
  status: ApiStatus;
  message: string;
  data?: PickupAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/** The envelope around a lane step's answer. */
export interface LaneStepResp {
  status: ApiStatus;
  message: string;
  data?: LaneAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/** The envelope around an ask step's answer. */
export interface AskStepResp {
  status: ApiStatus;
  message: string;
  data?: AskAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/** The envelope around the sweep's answer. */
export interface RetentionStepResp {
  status: ApiStatus;
  message: string;
  data?: RetentionAnswer | null;
  error_code?: string | null;
  timestamp?: string | null;
}

/** What the daily sweep of old question texts did. */
export interface RetentionAnswer {
  /** how many questions lost their text and context */
  redacted: number;
  /** when the next sweep is (RFC 3339) */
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

/** Every timer the database's rows call for: what the flows service restores its own from. */
export interface Timers {
  /** one per object that has something waiting */
  timers: Timer[];
}

/** When an object has to look next, as the database has it. */
export interface Timer {
  /** which kind of object */
  object: TimedObject;
  /** which one */
  key: string;
  /** when it is due (RFC 3339) */
  due_at: string;
}
