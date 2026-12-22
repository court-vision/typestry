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

	// cancel, attempt: no such pickup of this team's that the flow times
	PickupOutcomeNotFound PickupOutcome = "not_found"

	// attempt: this call ran the attempt (the row says how it went)
	PickupOutcomeAttempted PickupOutcome = "attempted"

	// attempt: not due yet, or another attempt holds it
	PickupOutcomeWaiting PickupOutcome = "waiting"

	// attempt: it had already ended
	PickupOutcomeSettled PickupOutcome = "settled"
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
	DropPlayerID *ESPNPlayerID `json:"drop_player_id,omitempty"`

	// the add's name, for the emails and the desk
	AddName string `json:"add_name"`

	// the add's NBA team, abbreviated
	AddTeam *string `json:"add_team,omitempty"`

	// the drop's name
	DropName *string `json:"drop_name,omitempty"`

	// the drop's NBA team, abbreviated
	DropTeam *string `json:"drop_team,omitempty"`

	// the day the pickup is for
	ScoringPeriodID ESPNDayID `json:"scoring_period_id"`

	// that day on the calendar (YYYY-MM-DD)
	NBADate string `json:"nba_date"`

	// when the first attempt is made
	NotBeforeAt time.Time `json:"not_before_at"`

	// the day's first tip, after which it has expired; none: until the day passes
	DeadlineAt *time.Time `json:"deadline_at,omitempty"`

	// whether Dime scheduled it
	MadeByAutopilot bool `json:"made_by_autopilot"`
}

// PickupAnswer: What a step or a command answers about one pickup.
type PickupAnswer struct {
	// what happened
	Outcome PickupOutcome `json:"outcome"`

	// the pickup as the desk shows it (a ScheduledPickup), passed on unread
	Pickup json.RawMessage `json:"pickup,omitempty"`

	// when the next attempt is due, while it is pending: the flow's timer
	DueAt *time.Time `json:"due_at,omitempty"`

	// duplicate, refused, conflict: why
	Error *PickupRefusal `json:"error,omitempty"`
}

// PickupRefusal: Why a pickup wasn't stored, for the desk to show.
type PickupRefusal struct {
	// the API's code for it
	ErrorCode string `json:"error_code"`

	// the sentence the desk shows
	Message string `json:"message"`

	// what the desk needs to explain it
	Data json.RawMessage `json:"data,omitempty"`
}

// CancelPickup: Call a pickup off, if it is this team's and nothing is making it right now.
type CancelPickup struct {
	// the team the caller owns
	TeamID TeamID `json:"team_id"`
}

// PickupStepResp: The envelope around a pickup step's answer.
type PickupStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *PickupAnswer `json:"data,omitempty"`

	ErrorCode *string `json:"error_code,omitempty"`

	Timestamp *string `json:"timestamp,omitempty"`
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

// AttemptPickupPath is where AttemptPickup is served (POST). Make one attempt, as the executor makes
// one, and email the owner once it settles. Answers a PickupStepResp.
func AttemptPickupPath(pickupID string) string {
	return "/v1/internal/flows/pickups/" + pickupID + "/attempt"
}
