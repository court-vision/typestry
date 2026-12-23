// Code generated from schemas/backend.json by python -m gen. DO NOT EDIT.

// Package backend is the contract of the Court Vision backend. What the backend serves other services,
// and the commands it sends the durable flows.
package backend

import (
	"encoding/json"
	"time"
)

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

// PickupID is a scheduled pickup (usr.scheduled_pickups.id).
type PickupID int

// AskID is something a user asked Dime to do at a time (usr.ai_asks.id).
type AskID int

// ConversationID is a conversation with Dime (usr.ai_conversations.id).
type ConversationID int

// PickupOutcome: What a step did about a pickup. An answer, never an error, so nothing retries a step
// that gave one.
type PickupOutcome string

const (
	// write: the row is in (this call's, or an earlier run of it)
	PickupOutcomeStored PickupOutcome = "stored"

	// write: that player already has a pending pickup on the team
	PickupOutcomeDuplicate PickupOutcome = "duplicate"

	// write: the player to drop holds an active stream lane
	PickupOutcomeRefused PickupOutcome = "refused"

	// write: the id is another pickup's, or one the table's sequence never handed out
	PickupOutcomeConflict PickupOutcome = "conflict"

	// cancel: it was pending, and now it is off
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
	// start: the lane is in (this call's, or an earlier run of it)
	LaneOutcomeStored LaneOutcome = "stored"

	// start: that spot already has an open lane
	LaneOutcomeExists LaneOutcome = "exists"

	// start: the team has as many open lanes as it may
	LaneOutcomeLimit LaneOutcome = "limit"

	// change: done (by this call, or an earlier run of it)
	LaneOutcomeChanged LaneOutcome = "changed"

	// change: the lane's pickup is being made right now, so it can't be called off
	LaneOutcomeBusy LaneOutcome = "busy"

	// change: the lane had already ended
	LaneOutcomeEnded LaneOutcome = "ended"

	// change: no such lane of this team's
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
	// schedule: the ask is in (this call's, or an earlier run of it)
	AskOutcomeStored AskOutcome = "stored"

	// schedule: the team has as many asks waiting as it may
	AskOutcomeLimit AskOutcome = "limit"

	// cancel: it was waiting, and now it is off (by this call, or an earlier run of it)
	AskOutcomeCancelled AskOutcome = "cancelled"

	// cancel: it had already run or closed
	AskOutcomeClosed AskOutcome = "closed"

	// cancel: no such ask of this team's
	AskOutcomeNotFound AskOutcome = "not_found"

	// schedule: the caller had stopped waiting by the time it ran, so nothing was done
	AskOutcomeLate AskOutcome = "late"

	// run: the asks that were due have started, closed, or wait for the check-in running now
	AskOutcomeLooked AskOutcome = "looked"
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
)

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

// CancelPickup: Call a pickup off, if it is this team's and nothing is making it right now.
type CancelPickup struct {
	// the team the caller owns
	TeamID TeamID `json:"team_id"`
}

// StartLane: A stream lane the backend has checked and planned, to store and to decide day by day.
type StartLane struct {
	// the id it will have, taken from the table's sequence before the call
	LaneID LaneID `json:"lane_id"`

	// whose lane it is
	UserID UserID `json:"user_id"`

	// the team it is on
	TeamID TeamID `json:"team_id"`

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

	// when the caller stops waiting: a write that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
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

// ChangeLane: Pause, resume or stop one of the team's stream lanes, or change where its owner hears of
// it.
type ChangeLane struct {
	// which lane
	LaneID LaneID `json:"lane_id"`

	// the team the caller owns
	TeamID TeamID `json:"team_id"`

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

	// when the caller stops waiting: a change that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
}

// ScheduleAsk: Something the user asked Dime to do at a time, checked by the backend, to store and to
// run then.
type ScheduleAsk struct {
	// the id it will have, taken from the table's sequence before the call
	AskID AskID `json:"ask_id"`

	// who asked
	UserID UserID `json:"user_id"`

	// the team it is about
	TeamID TeamID `json:"team_id"`

	// the chat it was asked in
	ConversationID ConversationID `json:"conversation_id"`

	// what to do, in the user's words
	What string `json:"what"`

	// when to do it
	DueAt time.Time `json:"due_at"`

	// when the caller stops waiting: a write that would land later doesn't
	GoodUntil time.Time `json:"good_until"`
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

// Timer: When an object has to look next, as the database has it.
type Timer struct {
	// which kind of object
	Object TimedObject `json:"object"`

	// which one
	Key string `json:"key"`

	// when it is due
	DueAt time.Time `json:"due_at"`
}

// PickupObject is the Restate object that these commands go to.
const PickupObject = "Pickup"

// The commands the Court Vision backend sends to Pickup, by the handler that takes each.
const (
	// Store the pickup and time its first attempt. Takes a SchedulePickup, answers a PickupAnswer.
	PickupScheduleCommand = "schedule"

	// Call it off and drop its timer. Takes a CancelPickup, answers a PickupAnswer.
	PickupCancelCommand = "cancel"
)

// PickupCommands is every one of them, for the service that serves Pickup to check itself against.
var PickupCommands = []string{PickupScheduleCommand, PickupCancelCommand}

// LaneObject is the Restate object that these commands go to.
const LaneObject = "Lane"

// The commands the Court Vision backend sends to Lane, by the handler that takes each.
const (
	// Store the lane and time the team's next decision. Takes a StartLane, answers a LaneAnswer.
	LaneStartCommand = "start"

	// Pause, resume or stop a lane, and time what is left. A pause or a stop calls off its pickup. Takes
	// a ChangeLane, answers a LaneAnswer.
	LaneChangeCommand = "change"
)

// LaneCommands is every one of them, for the service that serves Lane to check itself against.
var LaneCommands = []string{LaneStartCommand, LaneChangeCommand}

// AskObject is the Restate object that these commands go to.
const AskObject = "Ask"

// The commands the Court Vision backend sends to Ask, by the handler that takes each.
const (
	// Store the ask and time it. Takes a ScheduleAsk, answers an AskAnswer.
	AskScheduleCommand = "schedule"

	// Call the ask off and time what is left. Takes a CancelAsk, answers an AskAnswer.
	AskCancelCommand = "cancel"

	// Run the team's asks that are due: its check-in has ended, so the ones that waited for it can go.
	// Takes a Look, answers an AskAnswer.
	AskLookCommand = "look"
)

// AskCommands is every one of them, for the service that serves Ask to check itself against.
var AskCommands = []string{AskScheduleCommand, AskCancelCommand, AskLookCommand}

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

// StartLanePath is where StartLane is served (POST). Store the checked lane under its id. Run again,
// it answers the lane it stored. Takes a StartLane, answers a LaneStepResp.
func StartLanePath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/start"
}

// ChangeLanePath is where ChangeLane is served (POST). Pause, resume or stop a lane, or change where
// its owner hears of it. Takes a ChangeLane, answers a LaneStepResp.
func ChangeLanePath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/change"
}

// DecideLanesPath is where DecideLanes is served (POST). Make the team's due decisions: each lane
// keeps its player for the day, or schedules a switch. Answers a LaneStepResp.
func DecideLanesPath(teamID string) string {
	return "/v1/internal/flows/lanes/" + teamID + "/decide"
}

// StoreAskPath is where StoreAsk is served (POST). Store the ask under its id. Run again, it answers
// as it did. Takes a ScheduleAsk, answers an AskStepResp.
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
