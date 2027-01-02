// Code generated from schemas/backend.json by python -m gen. DO NOT EDIT.

// Package backend is the contract of the Court Vision backend. What the backend serves other services,
// and the commands it sends the durable flows.
package backend

import (
	"encoding/json"
	"time"
)

// PickupID is a scheduled pickup (usr.scheduled_pickups.id).
type PickupID int

// UserID is a Court Vision user (usr.users.id).
type UserID int

// TeamID is a team someone saved in Court Vision (usr.teams.team_id), not an NBA team.
type TeamID int

// ESPNPlayerID is a player in ESPN's numbering, not the NBA's (nba.players.id).
type ESPNPlayerID int

// ESPNDayID is a day of the season in ESPN's count (its scoringPeriodId).
type ESPNDayID int

// LaneID is a stream lane (usr.stream_lanes.id).
type LaneID int

// AskID is something a user asked Dime to do at a time (usr.ai_asks.id).
type AskID int

// ConversationID is a conversation with Dime (usr.ai_conversations.id).
type ConversationID int

// SpendID is an entry in the AI's spend (usr.ai_spend.id).
type SpendID int

// NBAPlayerID is a player in the NBA's numbering (nba.players.id), not ESPN's.
type NBAPlayerID int

// NewsItemID is a stored news item (nba.news_items.id).
type NewsItemID int

// PickupOutcome: What a step did about a pickup. An answer, never an error, so nothing retries a step
// that gave one.
type PickupOutcome string

const (
	// write: the row is in (this call's, or an earlier run of it)
	PickupOutcomeStored PickupOutcome = "stored"

	// write: that player already has a pending pickup on the team, so this one is kept as failed
	PickupOutcomeDuplicate PickupOutcome = "duplicate"

	// write: the player to drop holds an active stream lane, so this one is kept as failed
	PickupOutcomeRefused PickupOutcome = "refused"

	// write: the id is another pickup's, or one the table's sequence never handed out
	PickupOutcomeConflict PickupOutcome = "conflict"

	// cancel: it is off, by this call or an earlier one
	PickupOutcomeCancelled PickupOutcome = "cancelled"

	// cancel: it had already ended
	PickupOutcomeNotPending PickupOutcome = "not_pending"

	// cancel: an attempt has its move out with no answer yet, so it can't be called back
	PickupOutcomeInProgress PickupOutcome = "in_progress"

	// cancel, attempt: no such pickup of this team's
	PickupOutcomeNotFound PickupOutcome = "not_found"

	// attempt: this call ran the attempt (the row says how it went)
	PickupOutcomeAttempted PickupOutcome = "attempted"

	// attempt: not due yet, or another attempt holds it
	PickupOutcomeWaiting PickupOutcome = "waiting"

	// attempt: it had already ended
	PickupOutcomeSettled PickupOutcome = "settled"

	// cancel: its waiver claim is in, and the provider couldn't be reached to take it back, so the pickup
	// stays as it is
	PickupOutcomeClaimKept PickupOutcome = "claim_kept"
)

// LaneNotify: Where the owner hears what a lane did.
type LaneNotify string

const (
	// by email, and on the desk
	LaneNotifyEmail LaneNotify = "email"

	// on the desk only
	LaneNotifyDesk LaneNotify = "desk"
)

// LaneOutcome: What a step did about a team's stream lanes. An answer, never an error, so nothing
// retries a step that gave one.
type LaneOutcome string

const (
	// take: the lane is in (this call's, or an earlier run of it)
	LaneOutcomeStored LaneOutcome = "stored"

	// take: that spot already has an open lane, so this one is kept as ended
	LaneOutcomeExists LaneOutcome = "exists"

	// take: the team has as many open lanes as it may, so this one is kept as ended
	LaneOutcomeLimit LaneOutcome = "limit"

	// update: done (by this call, or an earlier run of it)
	LaneOutcomeChanged LaneOutcome = "changed"

	// update: the lane's pickup is being made right now, so it can't be called off
	LaneOutcomeBusy LaneOutcome = "busy"

	// update: the lane had already ended
	LaneOutcomeEnded LaneOutcome = "ended"

	// update: no such lane of this team's. take: the team is gone
	LaneOutcomeNotFound LaneOutcome = "not_found"

	// start, change: the caller had stopped waiting by the time it ran, so nothing was done
	LaneOutcomeLate LaneOutcome = "late"

	// decide: every decision that was due has been made, or put off to a time
	LaneOutcomeLooked LaneOutcome = "looked"
)

// LaneStatus: Where a stream lane stands.
type LaneStatus string

const (
	// it decides who holds its spot, day by day
	LaneStatusActive LaneStatus = "active"

	// it waits for the user: nothing is decided and nothing is scheduled
	LaneStatusPaused LaneStatus = "paused"

	// it is over (stopped, or its matchup is)
	LaneStatusEnded LaneStatus = "ended"
)

// AskOutcome: What a step did about a team's asks. An answer, never an error, so nothing retries a
// step that gave one.
type AskOutcome string

const (
	// take: the ask is in (this call's, or an earlier run of it)
	AskOutcomeStored AskOutcome = "stored"

	// schedule: the team has as many asks waiting as it may
	AskOutcomeLimit AskOutcome = "limit"

	// cancel: it was waiting, and now it is off (by this call, or an earlier run of it)
	AskOutcomeCancelled AskOutcome = "cancelled"

	// cancel: it had already run or closed
	AskOutcomeClosed AskOutcome = "closed"

	// cancel: no such ask of this team's. take: the team is gone
	AskOutcomeNotFound AskOutcome = "not_found"

	// schedule: the caller had stopped waiting by the time it ran, so nothing was done
	AskOutcomeLate AskOutcome = "late"

	// run: the asks that were due have started, closed, or wait for the check-in running now
	AskOutcomeLooked AskOutcome = "looked"
)

// CheckinOutcome: How a check-in ended. An answer, never an error: only a step that was cut off is
// asked again.
type CheckinOutcome string

const (
	// it ran to its end
	CheckinOutcomeDone CheckinOutcome = "done"

	// it ended without one (the model didn't answer, the month's budget is used up, it was cut off twice
	// or too late to begin again), and the row says why
	CheckinOutcomeFailed CheckinOutcome = "failed"

	// what it was for had gone to another one
	CheckinOutcomeSkipped CheckinOutcome = "skipped"

	// it had ended before this call
	CheckinOutcomeOver CheckinOutcome = "over"
)

// SettingsKind: Which of a user's settings are saved.
type SettingsKind string

const (
	// the account's notification and automation settings, which every team without its own follows
	SettingsKindAccount SettingsKind = "account"

	// one team's own values for them
	SettingsKindTeam SettingsKind = "team"

	// one team's own values go, so it follows the account again
	SettingsKindTeamDefault SettingsKind = "team_default"

	// what Dime does on a team: its switch, its check-ins and each automation's level
	SettingsKindDime SettingsKind = "dime"
)

// SettingsOutcome: What the step did about a save. An answer, never an error, so nothing retries a
// step that gave one.
type SettingsOutcome string

const (
	// it is in (by this call, or an earlier run of it)
	SettingsOutcomeSaved SettingsOutcome = "saved"

	// it can't be saved, and why
	SettingsOutcomeRefused SettingsOutcome = "refused"

	// save: the caller had stopped waiting by the time it ran, so nothing was done
	SettingsOutcomeLate SettingsOutcome = "late"
)

// TimedObject: An object of the flows service that holds a timer for rows in the database.
type TimedObject string

const (
	// one scheduled pickup, by its id
	TimedObjectPickup TimedObject = "Pickup"

	// a team's stream lanes, by the team's id
	TimedObjectLane TimedObject = "Lane"

	// a team's asks, by the team's id
	TimedObjectAsk TimedObject = "Ask"

	// a job of the calendar, by its name (question-retention)
	TimedObjectCalendar TimedObject = "Calendar"

	// a team somebody saved, by its id: its daily actions, its lineup and Dime's check-ins
	TimedObjectTeam TimedObject = "Team"
)

// APIStatus: Standard API response statuses.
type APIStatus string

const (
	APIStatusSuccess APIStatus = "success"

	APIStatusError APIStatus = "error"

	APIStatusSkipped APIStatus = "skipped"

	APIStatusBadRequest APIStatus = "bad_request"

	APIStatusValidationError APIStatus = "validation_error"

	APIStatusAuthenticationError APIStatus = "authentication_error"

	APIStatusAuthorizationError APIStatus = "authorization_error"

	APIStatusNotFound APIStatus = "not_found"

	APIStatusConflict APIStatus = "conflict"

	APIStatusRateLimited APIStatus = "rate_limited"

	APIStatusServerError APIStatus = "server_error"
)

// ScratchOutcome: What the step did about a verdict change. An answer, never an error, so nothing
// retries a step that gave one.
type ScratchOutcome string

const (
	// every team that wants it has had its swap or its email
	ScratchOutcomeAnswered ScratchOutcome = "answered"

	// some teams couldn't be answered yet (ESPN was busy, or another swap held the team): ask again at
	// `due_at`. The others are done
	ScratchOutcomeAgain ScratchOutcome = "again"

	// the verdict has moved on since, so this change calls for nothing
	ScratchOutcomeSuperseded ScratchOutcome = "superseded"

	// it was answered before, or his game has tipped: there is nothing left to do
	ScratchOutcomeKnown ScratchOutcome = "known"
)

// TakePickup: A checked pickup to have stored and made. Its key is the team's id, so what a team asks
// for goes in order.
type TakePickup struct {
	// the id it will have, taken from the table's sequence
	PickupID PickupID `json:"pickup_id"`

	// what to store
	Pickup SchedulePickup `json:"pickup"`
}

// SchedulePickup: A pickup the backend has checked against the board and the pool, to store and to
// make at its time.
type SchedulePickup struct {
	// whose pickup it is
	UserID UserID `json:"user_id"`

	// the team it is for
	TeamID TeamID `json:"team_id"`

	// the free agent to add
	AddPlayerID ESPNPlayerID `json:"add_player_id"`

	// the player to release; none when a seat is open
	DropPlayerID *ESPNPlayerID `json:"drop_player_id,omitzero"`

	// the add's name, for the emails and the desk
	AddName string `json:"add_name"`

	// the add's NBA team, abbreviated
	AddTeam *string `json:"add_team,omitzero"`

	// the drop's name
	DropName *string `json:"drop_name,omitzero"`

	// the drop's NBA team, abbreviated
	DropTeam *string `json:"drop_team,omitzero"`

	// the day the pickup is for
	ScoringPeriodID ESPNDayID `json:"scoring_period_id"`

	// that day on the calendar (YYYY-MM-DD)
	NBADate string `json:"nba_date"`

	// when the first attempt is made
	NotBeforeAt time.Time `json:"not_before_at"`

	// the day's first tip, after which it has expired; none: until the day passes
	DeadlineAt *time.Time `json:"deadline_at,omitzero"`

	// whether Dime scheduled it
	MadeByAutopilot bool `json:"made_by_autopilot"`

	// whether he starts over a starter with no game when that day's lineup is full
	StartOverIdle bool `json:"start_over_idle"`

	// whether to put in a waiver claim when he is still on waivers at the first attempt
	ClaimOnWaivers bool `json:"claim_on_waivers"`
}

// PickupAnswer: What a step or a command answers about one pickup.
type PickupAnswer struct {
	// what happened
	Outcome PickupOutcome `json:"outcome"`

	// the pickup as the desk shows it (a ScheduledPickup), passed on unread
	Pickup json.RawMessage `json:"pickup,omitzero"`

	// when the next attempt is due, while it is pending: the flow's timer
	DueAt *time.Time `json:"due_at,omitzero"`

	// duplicate, refused, conflict: why
	Error *PickupRefusal `json:"error,omitzero"`
}

// PickupRefusal: Why a pickup wasn't stored, for the desk to show.
type PickupRefusal struct {
	// the API's code for it
	ErrorCode string `json:"error_code"`

	// the sentence the desk shows
	Message string `json:"message"`

	// what the desk needs to explain it
	Data json.RawMessage `json:"data,omitzero"`
}

// CallOffPickup: Call one of the team's pickups off. Its key is the team's id, so it comes after the
// pickup itself.
type CallOffPickup struct {
	// the pickup
	PickupID PickupID `json:"pickup_id"`
}

// TakeLane: A stream lane the backend has checked and planned, to have stored and decided day by day.
// Its key is the team's id.
type TakeLane struct {
	// the id it will have, taken from the table's sequence before the call
	LaneID LaneID `json:"lane_id"`

	// whose lane it is
	UserID UserID `json:"user_id"`

	// the player whose spot it streams
	HolderPlayerID ESPNPlayerID `json:"holder_player_id"`

	// his name, for the emails and the desk
	HolderName string `json:"holder_name"`

	// his NBA team, abbreviated
	HolderTeam *string `json:"holder_team,omitzero"`

	// the first day it decides
	StartPeriod ESPNDayID `json:"start_period"`

	// that day on the calendar (YYYY-MM-DD)
	StartDate string `json:"start_date"`

	// the matchup's last day, and the lane's
	EndPeriod ESPNDayID `json:"end_period"`

	// that day on the calendar (YYYY-MM-DD)
	EndDate string `json:"end_date"`

	// when the first decision is made: the first moment a pickup for its first day can go
	FirstDecisionAt time.Time `json:"first_decision_at"`

	// where the owner hears what it did
	Notify LaneNotify `json:"notify"`

	// who holds the spot each day, as the backend stores it, passed on unread
	Projection json.RawMessage `json:"projection"`

	// the team's other lanes that were planned again with it
	Others []LanePlan `json:"others"`

	// why it was started, when Dime proposed it
	Reason *string `json:"reason,omitzero"`

	// Dime's own words for that
	Detail *string `json:"detail,omitzero"`
}

// LanePlan: The projection of a lane that is planned together with one that starts now.
type LanePlan struct {
	// the other lane
	LaneID LaneID `json:"lane_id"`

	// how many decisions it had made when it was read: once it has made another, its own plan stands
	Attempts int `json:"attempts"`

	// who holds its spot each day, as the backend stores it, passed on unread
	Projection json.RawMessage `json:"projection"`
}

// LaneAnswer: What a step or a command answers about a team's stream lanes.
type LaneAnswer struct {
	// what happened
	Outcome LaneOutcome `json:"outcome"`

	// the lane as the desk shows it (a StreamLane), passed on unread
	Lane json.RawMessage `json:"lane,omitzero"`

	// when the team's next decision is due: the flow's timer. None with no active lane
	DueAt *time.Time `json:"due_at,omitzero"`

	// the pickups the team's lanes have waiting, each with its time
	Timed []PickupTimer `json:"timed"`

	// the pickups this step called off, whose timers go
	Dropped []PickupID `json:"dropped"`
}

// PickupTimer: A pickup a lane's step stored, for the flow to time.
type PickupTimer struct {
	// which pickup
	PickupID PickupID `json:"pickup_id"`

	// when its next attempt is due
	DueAt time.Time `json:"due_at"`
}

// UpdateLane: Pause, resume or stop one of the team's stream lanes, or change where its owner hears of
// it. Its key is the team's id, so what a team asks for is done in order.
type UpdateLane struct {
	// which lane
	LaneID LaneID `json:"lane_id"`

	// what it becomes; none: it stays as it is
	Status *LaneStatus `json:"status,omitzero"`

	// where its owner hears of it from now on; none: as before
	Notify *LaneNotify `json:"notify,omitzero"`

	// why, for the lane's history (paused_by_user, stopped, matchup_over, ...)
	Reason *string `json:"reason,omitzero"`

	// more about why, in words
	Detail *string `json:"detail,omitzero"`

	// resuming: the next day it decides
	NextPeriod *ESPNDayID `json:"next_period,omitzero"`

	// resuming: when that decision is made
	NextDecisionAt *time.Time `json:"next_decision_at,omitzero"`
}

// TakeAsk: Something the user asked Dime to do at a time, checked by the backend, to have stored and
// run then. Its key is the id of the team it is about.
type TakeAsk struct {
	// the id it will have, taken from the table's sequence before the call
	AskID AskID `json:"ask_id"`

	// who asked
	UserID UserID `json:"user_id"`

	// the chat it was asked in
	ConversationID ConversationID `json:"conversation_id"`

	// what to do, in the user's words
	What string `json:"what"`

	// when to do it
	DueAt time.Time `json:"due_at"`

	// the one move it comes down to, as the backend stores it, passed on unread
	Move json.RawMessage `json:"move,omitzero"`
}

// AskAnswer: What a step or a command answers about a team's asks.
type AskAnswer struct {
	// what happened
	Outcome AskOutcome `json:"outcome"`

	// when the team's asks are looked at next: the flow's timer. None with none waiting
	DueAt *time.Time `json:"due_at,omitzero"`
}

// CancelAsk: Call off an ask that hasn't run yet.
type CancelAsk struct {
	// which ask
	AskID AskID `json:"ask_id"`
}

// Look: Something the object waits on has changed: look now rather than at its time.
type Look struct {
	// what changed, for the logs
	Why string `json:"why"`
}

// Told: What an object answers a word that something has changed.
type Told struct {
	// when it looks
	DueAt *time.Time `json:"due_at,omitzero"`
}

// RunCheckin: A check-in the backend has claimed for a team: run it to its end.
type RunCheckin struct {
	// the budget put by for its first run; none: that run puts it by itself
	ReservationID *SpendID `json:"reservation_id,omitzero"`
}

// CheckinAnswer: How a check-in ended.
type CheckinAnswer struct {
	// what happened
	Outcome CheckinOutcome `json:"outcome"`
}

// TakeSettings: Settings a user saved, checked by the backend, to store and to act on: what is due on
// a team follows from them. Its key is the user's id, so what they save is stored in the order they
// saved it.
type TakeSettings struct {
	// which settings
	Kind SettingsKind `json:"kind"`

	// the team they are for; none for the account's
	TeamID *TeamID `json:"team_id,omitzero"`

	// the fields that were sent, as the backend stores them, passed on unread
	Values json.RawMessage `json:"values"`

	// when they were saved, to the microsecond, which says which of the user's saves this is: it is
	// stored once
	AskedAt time.Time `json:"asked_at"`
}

// SettingsAnswer: What a save did, and the times that follow from it.
type SettingsAnswer struct {
	// what happened
	Outcome SettingsOutcome `json:"outcome"`

	// refused: why
	Error *SettingsRefusal `json:"error,omitzero"`

	// the objects whose times rest on what was saved, and when each looks next
	Timed []Timer `json:"timed"`
}

// SettingsRefusal: Why settings weren't saved, for the desk to show.
type SettingsRefusal struct {
	// the API's status for it
	StatusCode int `json:"status_code"`

	// the API's code for it
	ErrorCode string `json:"error_code"`

	// the sentence the desk shows
	Message string `json:"message"`
}

// Timer: When an object has to look next, as the database has it.
type Timer struct {
	// which kind of object
	Object TimedObject `json:"object"`

	// which one
	Key string `json:"key"`

	// when it is due
	DueAt time.Time `json:"due_at"`
}

// OpenLeague: Somebody has a league open.
type OpenLeague struct {
	// how long that holds; said again while they do
	Until time.Time `json:"until"`
}

// LeagueMoved: Somebody here has made a move in a league.
type LeagueMoved struct {
	// from when on whatever ESPN answers has it
	LookAt time.Time `json:"look_at"`
}

// CancelPickup: Call a pickup off, if it is this team's and nothing is making it right now.
type CancelPickup struct {
	// the team the caller owns
	TeamID TeamID `json:"team_id"`
}

// StartLane: A lane to store, as it was asked for before TakeLane.
type StartLane struct {
	// the id it will have, taken from the table's sequence before the call
	LaneID LaneID `json:"lane_id"`

	// whose lane it is
	UserID UserID `json:"user_id"`

	// the player whose spot it streams
	HolderPlayerID ESPNPlayerID `json:"holder_player_id"`

	// his name, for the emails and the desk
	HolderName string `json:"holder_name"`

	// his NBA team, abbreviated
	HolderTeam *string `json:"holder_team,omitzero"`

	// the first day it decides
	StartPeriod ESPNDayID `json:"start_period"`

	// that day on the calendar (YYYY-MM-DD)
	StartDate string `json:"start_date"`

	// the matchup's last day, and the lane's
	EndPeriod ESPNDayID `json:"end_period"`

	// that day on the calendar (YYYY-MM-DD)
	EndDate string `json:"end_date"`

	// when the first decision is made: the first moment a pickup for its first day can go
	FirstDecisionAt time.Time `json:"first_decision_at"`

	// where the owner hears what it did
	Notify LaneNotify `json:"notify"`

	// who holds the spot each day, as the backend stores it, passed on unread
	Projection json.RawMessage `json:"projection"`

	// the team's other lanes that were planned again with it
	Others []LanePlan `json:"others"`

	// why it was started, when Dime proposed it
	Reason *string `json:"reason,omitzero"`

	// Dime's own words for that
	Detail *string `json:"detail,omitzero"`

	// the team it is on
	TeamID TeamID `json:"team_id"`

	// when the caller stops waiting: a write that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
}

// ChangeLane: A change to a lane, as it was asked for before UpdateLane.
type ChangeLane struct {
	// which lane
	LaneID LaneID `json:"lane_id"`

	// what it becomes; none: it stays as it is
	Status *LaneStatus `json:"status,omitzero"`

	// where its owner hears of it from now on; none: as before
	Notify *LaneNotify `json:"notify,omitzero"`

	// why, for the lane's history (paused_by_user, stopped, matchup_over, ...)
	Reason *string `json:"reason,omitzero"`

	// more about why, in words
	Detail *string `json:"detail,omitzero"`

	// resuming: the next day it decides
	NextPeriod *ESPNDayID `json:"next_period,omitzero"`

	// resuming: when that decision is made
	NextDecisionAt *time.Time `json:"next_decision_at,omitzero"`

	// the team the caller owns
	TeamID TeamID `json:"team_id"`

	// when the caller stops waiting: a change that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
}

// ScheduleAsk: An ask to store, as it was asked for before TakeAsk.
type ScheduleAsk struct {
	// the id it will have, taken from the table's sequence before the call
	AskID AskID `json:"ask_id"`

	// who asked
	UserID UserID `json:"user_id"`

	// the chat it was asked in
	ConversationID ConversationID `json:"conversation_id"`

	// what to do, in the user's words
	What string `json:"what"`

	// when to do it
	DueAt time.Time `json:"due_at"`

	// the one move it comes down to, as the backend stores it, passed on unread
	Move json.RawMessage `json:"move,omitzero"`

	// the team it is about
	TeamID TeamID `json:"team_id"`

	// when the caller stops waiting: a write that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
}

// SaveSettings: Settings to store, as they were sent before TakeSettings.
type SaveSettings struct {
	// which settings
	Kind SettingsKind `json:"kind"`

	// the team they are for; none for the account's
	TeamID *TeamID `json:"team_id,omitzero"`

	// the fields that were sent, as the backend stores them, passed on unread
	Values json.RawMessage `json:"values"`

	// when the caller stops waiting: a write that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
}

// PickupStepResp: The envelope around a pickup step's answer.
type PickupStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *PickupAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// LaneStepResp: The envelope around a lane step's answer.
type LaneStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *LaneAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// AskStepResp: The envelope around an ask step's answer.
type AskStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *AskAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// ScratchedPlayer: A player's verdict for a game not yet tipped has changed: the swap it calls for, on
// every team that wants one.
type ScratchedPlayer struct {
	// who
	PlayerID NBAPlayerID `json:"player_id"`

	// the night of his game, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// what it is now (out, doubtful, available)
	Verdict string `json:"verdict"`

	// what it was; none: he had no verdict before
	PreviousVerdict *string `json:"previous_verdict,omitzero"`

	// the injury, as the source words it
	Reason *string `json:"reason,omitzero"`

	// which source decided it
	Source *string `json:"source,omitzero"`

	// when it changed: with the player and the night, which change this is
	ChangedAt time.Time `json:"changed_at"`
}

// ScratchStepResp: The envelope around a late scratch's answer.
type ScratchStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *ScratchAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// ScratchAnswer: What came of a verdict change.
type ScratchAnswer struct {
	// what happened
	Outcome ScratchOutcome `json:"outcome"`

	// how many teams this step answered
	Teams int `json:"teams"`

	// how many of them had a swap made
	Applied int `json:"applied"`

	// how many owners were emailed
	Emailed int `json:"emailed"`

	// again: when to ask again. None once his game day is over
	DueAt *time.Time `json:"due_at,omitzero"`
}

// CameIn: What a look at the outside sources found, before anybody has said whose team it is about.
type CameIn struct {
	// the players whose verdict changed before a game of theirs
	Verdicts []VerdictKey `json:"verdicts"`

	// the news items that were stored
	News []NewsItemID `json:"news"`

	// a game was added, dropped or moved to another day or time
	ScheduleMoved bool `json:"schedule_moved"`
}

// VerdictKey: A player's verdict for one night, by its key: the rest is read from the database.
type VerdictKey struct {
	// who
	PlayerID NBAPlayerID `json:"player_id"`

	// the night, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`
}

// FactsStepResp: The envelope around the facts' answer.
type FactsStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *FactsAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// FactsAnswer: Whose teams what came in is about.
type FactsAnswer struct {
	// in words, for the logs
	Did string `json:"did"`

	// each team Dime listens on that has a player it is about
	Heard []HeardByTeam `json:"heard"`

	// the teams whose times rest on the schedule, when it has moved: each looks again now
	Timed []Timer `json:"timed"`
}

// HeardByTeam: What came in that is about one team's players.
type HeardByTeam struct {
	// which team
	TeamID TeamID `json:"team_id"`

	// what it hears
	Heard LookAtTeam `json:"heard"`
}

// LookAtTeam: What has come in about a team's players since the last look that was answered.
type LookAtTeam struct {
	// the players whose verdict changed
	Verdicts []VerdictKey `json:"verdicts"`

	// the news items about its players
	News []NewsItemID `json:"news"`
}

// TeamStepResp: The envelope around a team look's answer.
type TeamStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *TeamAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// TeamAnswer: What a look at a team did: what was due before the day's first tip, and one of Dime's
// check-ins.
type TeamAnswer struct {
	// what it did or found, in words, for the logs
	Did string `json:"did"`

	// when the team is looked at next: for its daily actions, its lineup or its next check-in, or when
	// the check-in now running is given up on. None: nothing is switched on for it, and nothing is
	// running on it
	DueAt *time.Time `json:"due_at,omitzero"`
}

// CheckinStepResp: The envelope around a check-in's answer.
type CheckinStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *CheckinAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// SettingsStepResp: The envelope around a save's answer.
type SettingsStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *SettingsAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// RetentionStepResp: The envelope around the sweep's answer.
type RetentionStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *RetentionAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// RetentionAnswer: What the daily sweep of old question texts did.
type RetentionAnswer struct {
	// how many questions lost their text and context
	Redacted int `json:"redacted"`

	// when the next sweep is
	DueAt time.Time `json:"due_at"`
}

// TimersStepResp: The envelope around the timers.
type TimersStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *Timers `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// Timers: Every timer the database's rows call for: what the flows service restores its own from.
type Timers struct {
	// one per object that has something waiting
	Timers []Timer `json:"timers"`
}

// PickupsObject is the Restate object that these commands go to.
const PickupsObject = "Pickups"

// The commands the Court Vision backend sends to Pickups, by the handler that takes each.
const (
	// Store one of the team's pickups, however long that takes, and have it made at its time. The key is
	// the team's id. Takes a TakePickup, answers a PickupAnswer.
	PickupsTakeCommand = "take"

	// Call one of the team's pickups off and drop its timer. The key is the team's id. Takes a
	// CallOffPickup, answers a PickupAnswer.
	PickupsCancelCommand = "cancel"
)

// PickupsCommands is every one of them, for the service that serves Pickups to check itself against.
var PickupsCommands = []string{PickupsTakeCommand, PickupsCancelCommand}

// LaneObject is the Restate object that these commands go to.
const LaneObject = "Lane"

// The commands the Court Vision backend sends to Lane, by the handler that takes each.
const (
	// Store one of the team's lanes, however long that takes, and time the team's next decision. The key
	// is the team's id. Takes a TakeLane, answers a LaneAnswer.
	LaneTakeCommand = "take"

	// Pause, resume or stop a lane, however long that takes, and time what is left. A pause or a stop
	// calls off its pickup. The key is the team's id. Takes a UpdateLane, answers a LaneAnswer.
	LaneUpdateCommand = "update"

	// Store the lane and time the team's next decision. Takes a StartLane, answers a LaneAnswer.
	//
	// Deprecated: it is going away.
	LaneStartCommand = "start"

	// Pause, resume or stop a lane, and time what is left. A pause or a stop calls off its pickup. Takes
	// a ChangeLane, answers a LaneAnswer.
	//
	// Deprecated: it is going away.
	LaneChangeCommand = "change"
)

// LaneCommands is every one of them, for the service that serves Lane to check itself against.
var LaneCommands = []string{LaneTakeCommand, LaneUpdateCommand, LaneStartCommand, LaneChangeCommand}

// AskObject is the Restate object that these commands go to.
const AskObject = "Ask"

// The commands the Court Vision backend sends to Ask, by the handler that takes each.
const (
	// Store one of the team's asks, however long that takes, and have it run at its time. The key is the
	// team's id. Takes a TakeAsk, answers an AskAnswer.
	AskTakeCommand = "take"

	// Call one of the team's asks off and time what is left. The key is the team's id. Takes a CancelAsk,
	// answers an AskAnswer.
	AskCallOffCommand = "call_off"

	// Run the team's asks that are due: its check-in has ended, so the ones that waited for it can go.
	// Takes a Look, answers an AskAnswer.
	AskLookCommand = "look"

	// Store the ask and time it. Takes a ScheduleAsk, answers an AskAnswer.
	//
	// Deprecated: it is going away.
	AskScheduleCommand = "schedule"

	// Call the ask off and time what is left. Takes a CancelAsk, answers an AskAnswer.
	//
	// Deprecated: it is going away.
	AskCancelCommand = "cancel"
)

// AskCommands is every one of them, for the service that serves Ask to check itself against.
var AskCommands = []string{AskTakeCommand, AskCallOffCommand, AskLookCommand, AskScheduleCommand, AskCancelCommand}

// TeamObject is the Restate object that these commands go to.
const TeamObject = "Team"

// The commands the Court Vision backend sends to Team, by the handler that takes each.
const (
	// Look at a team now: its settings were saved while the flows couldn't be reached, say, or its
	// check-in has ended, so that what came in meanwhile can be answered. Takes a Look, answers a Told.
	TeamLookCommand = "look"
)

// TeamCommands is every one of them, for the service that serves Team to check itself against.
var TeamCommands = []string{TeamLookCommand}

// CheckinObject is the Restate object that these commands go to.
const CheckinObject = "Checkin"

// The commands the Court Vision backend sends to Checkin, by the handler that takes each.
const (
	// Run a check-in the backend has claimed, and run it again if it is cut off. The key is the
	// check-in's id. Takes a RunCheckin, answers a CheckinAnswer.
	CheckinRunCommand = "run"
)

// CheckinCommands is every one of them, for the service that serves Checkin to check itself against.
var CheckinCommands = []string{CheckinRunCommand}

// AccountObject is the Restate object that these commands go to.
const AccountObject = "Account"

// The commands the Court Vision backend sends to Account, by the handler that takes each.
const (
	// Store settings a user saved, however long that takes, and have what follows from them look again.
	// The key is the user's id: the account's own settings reach every team of theirs, so one save at a
	// time. Takes a TakeSettings, answers a SettingsAnswer.
	AccountTakeCommand = "take"

	// Save a user's settings, and have what follows from them look again. Takes a SaveSettings, answers a
	// SettingsAnswer.
	//
	// Deprecated: it is going away.
	AccountSaveCommand = "save"
)

// AccountCommands is every one of them, for the service that serves Account to check itself against.
var AccountCommands = []string{AccountTakeCommand, AccountSaveCommand}

// CalendarObject is the Restate object that these commands go to.
const CalendarObject = "Calendar"

// The commands the Court Vision backend sends to Calendar, by the handler that takes each.
const (
	// Have a job of the calendar look now. Takes a Look, answers a Told.
	CalendarLookCommand = "look"
)

// CalendarCommands is every one of them, for the service that serves Calendar to check itself against.
var CalendarCommands = []string{CalendarLookCommand}

// LeagueObject is the Restate object that these commands go to.
const LeagueObject = "League"

// The commands the Court Vision backend sends to League, by the handler that takes each.
const (
	// Somebody has the league open: ask ESPN whether it has changed every few seconds until then. The key
	// is the league's id. Takes an OpenLeague, answers a Told.
	LeagueOpenCommand = "open"

	// Somebody here has made a move in the league: ask ESPN about it then, whatever was timed. The key is
	// the league's id. Takes a LeagueMoved, answers a Told.
	LeagueMovedCommand = "moved"
)

// LeagueCommands is every one of them, for the service that serves League to check itself against.
var LeagueCommands = []string{LeagueOpenCommand, LeagueMovedCommand}

// PickupObject is the Restate object that these commands go to.
const PickupObject = "Pickup"

// The commands the Court Vision backend sends to Pickup, by the handler that takes each.
const (
	// Store the pickup and time its first attempt. Takes a SchedulePickup, answers a PickupAnswer.
	//
	// Deprecated: it is going away.
	PickupScheduleCommand = "schedule"

	// Call it off and drop its timer. Takes a CancelPickup, answers a PickupAnswer.
	//
	// Deprecated: it is going away.
	PickupCancelCommand = "cancel"
)

// PickupCommands is every one of them, for the service that serves Pickup to check itself against.
var PickupCommands = []string{PickupScheduleCommand, PickupCancelCommand}

// WritePickupPath is where WritePickup is served (POST). Store the checked row under its id. Run
// again, it answers the row it stored. Takes a SchedulePickup, answers a PickupStepResp.
func WritePickupPath(pickupID string) string {
	return "/v1/internal/flows/pickups/" + pickupID + "/write"
}

// CancelPickupPath is where CancelPickup is served (POST). Cancel the row, if it is the team's and
// pending. Takes a CancelPickup, answers a PickupStepResp.
func CancelPickupPath(pickupID string) string {
	return "/v1/internal/flows/pickups/" + pickupID + "/cancel"
}

// AttemptPickupPath is where AttemptPickup is served (POST). Make one attempt, if it is due, and email
// the owner once it settles. Answers a PickupStepResp.
func AttemptPickupPath(pickupID string) string {
	return "/v1/internal/flows/pickups/" + pickupID + "/attempt"
}

// WriteLanePath is where WriteLane is served (POST). Store the checked lane under its id. Run again,
// it answers the lane it stored. Takes a TakeLane, answers a LaneStepResp.
func WriteLanePath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/write"
}

// UpdateLanePath is where UpdateLane is served (POST). Pause, resume or stop a lane, or change where
// its owner hears of it. Takes a UpdateLane, answers a LaneStepResp.
func UpdateLanePath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/update"
}

// StartLanePath is where StartLane is served (POST). write_lane, as it was asked for before TakeLane.
// Takes a StartLane, answers a LaneStepResp.
//
// Deprecated: it is going away.
func StartLanePath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/start"
}

// ChangeLanePath is where ChangeLane is served (POST). update_lane, as it was asked for before
// UpdateLane. Takes a ChangeLane, answers a LaneStepResp.
//
// Deprecated: it is going away.
func ChangeLanePath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/change"
}

// DecideLanesPath is where DecideLanes is served (POST). Make the team's due decisions: each lane
// keeps its player for the day, or schedules a switch. Answers a LaneStepResp.
func DecideLanesPath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/decide"
}

// WriteAskPath is where WriteAsk is served (POST). Store the ask under its id. Run again, it answers
// as it did. Takes a TakeAsk, answers an AskStepResp.
func WriteAskPath(teamID string) string {
	return "/v1/internal/flows/asks/" + teamID + "/write"
}

// StoreAskPath is where StoreAsk is served (POST). write_ask, as it was asked for before TakeAsk.
// Takes a ScheduleAsk, answers an AskStepResp.
//
// Deprecated: it is going away.
func StoreAskPath(teamID string) string {
	return "/v1/internal/flows/asks/" + teamID + "/store"
}

// CancelAskPath is where CancelAsk is served (POST). Call the ask off, if it is the team's and hasn't
// run. Takes a CancelAsk, answers an AskStepResp.
func CancelAskPath(teamID string) string {
	return "/v1/internal/flows/asks/" + teamID + "/cancel"
}

// RunAsksPath is where RunAsks is served (POST). Start the team's oldest ask that is due, as a
// check-in that goes on by itself. Answers an AskStepResp.
func RunAsksPath(teamID string) string {
	return "/v1/internal/flows/asks/" + teamID + "/run"
}

// AnswerLateScratchPath is where AnswerLateScratch is served (POST). Make, or suggest, the swap a
// verdict change calls for on every team that wants one, once each. Takes a ScratchedPlayer, answers a
// ScratchStepResp.
func AnswerLateScratchPath() string {
	return "/v1/internal/flows/late-scratches/answer"
}

// TakeFactsPath is where TakeFacts is served (POST). Say whose teams the verdicts, the news and a
// change to the schedule are about. Run again, it says the same. Takes a CameIn, answers a
// FactsStepResp.
func TakeFactsPath() string {
	return "/v1/internal/flows/facts"
}

// LookAtTeamPath is where LookAtTeam is served (POST). Look at a team: make its daily actions and set
// or suggest its lineup when they are due, record what came in about its players, start a check-in
// that is due, and say when to look next. Takes a LookAtTeam, answers a TeamStepResp.
func LookAtTeamPath(teamID string) string {
	return "/v1/internal/flows/teams/" + teamID + "/look"
}

// RunCheckinPath is where RunCheckin is served (POST). Run a claimed check-in to its end, minutes at
// most. Asked again while it runs, it waits for that end; asked again after its process died, it runs
// it again. Takes a RunCheckin, answers a CheckinStepResp.
func RunCheckinPath(checkinID string) string {
	return "/v1/internal/flows/checkins/" + checkinID + "/run"
}

// WriteSettingsPath is where WriteSettings is served (POST). Store the settings a user saved, and say
// which objects have to look again. Run again, it answers as it did. Takes a TakeSettings, answers a
// SettingsStepResp.
func WriteSettingsPath(userID string) string {
	return "/v1/internal/flows/accounts/" + userID + "/write"
}

// SaveSettingsPath is where SaveSettings is served (POST). write_settings, as it was asked for before
// TakeSettings. Takes a SaveSettings, answers a SettingsStepResp.
//
// Deprecated: it is going away.
func SaveSettingsPath(userID string) string {
	return "/v1/internal/flows/accounts/" + userID + "/save"
}

// RedactOldQuestionsPath is where RedactOldQuestions is served (POST). Clear the text and context of
// every question past its 90 days, and say when the next sweep is. Answers a RetentionStepResp.
func RedactOldQuestionsPath() string {
	return "/v1/internal/flows/questions/redact"
}

// ReadTimersPath is where ReadTimers is served (POST). Every timer the rows call for, for the flows
// service to set the ones it doesn't hold. Answers a TimersStepResp.
func ReadTimersPath() string {
	return "/v1/internal/flows/timers"
}
