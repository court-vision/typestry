// Code generated from schemas/metrics.json by python -m gen. DO NOT EDIT.

// Package metrics is the contract of the metrics proxy. Takes what every service measures, keeps it,
// and says when something is wrong.
package metrics

import (
	"encoding/json"
	"time"
)

// Job: Work that comes round by the calendar.
type Job string

const (
	// One email with the warnings that nobody has heard of yet. None when there are none.
	JobMetricsMorning Job = "metrics-morning"

	// The points of the days that are too long ago go. The daily totals stay.
	JobMetricsCleanUp Job = "metrics-clean-up"

	// Something may have been silent for too long: it is due when the first one can be. Not among the
	// timers while no metric has a rule for that.
	JobMetricsSilence Job = "metrics-silence"
)

// RuleKind: What a rule looks for.
type RuleKind string

const (
	// So many failures one after another, with nothing that went well in between.
	RuleKindInARow RuleKind = "in_a_row"

	// So many failures among the last ones, whatever went well in between. It is over once there are half
	// as many.
	RuleKindOften RuleKind = "often"

	// So many of the last ones that went well had a value over a limit: it works, and it is slow. It is
	// over once there are half as many.
	RuleKindOver RuleKind = "over"

	// Nothing for so many hours, not even a failure: it no longer runs. The next one ends it.
	RuleKindSilent RuleKind = "silent"
)

// Level: How loud an alert is.
type Level string

const (
	// Something to look at. It waits for the morning's email.
	LevelWarning Level = "warning"

	// Something to stop for. It is sent at once, and so is the word that it recovered.
	LevelCritical Level = "critical"
)

// Outcome: How the thing that a point is about went.
type Outcome string

const (
	// It went as it should.
	OutcomeOk Outcome = "ok"

	// A normal no. It is kept and counted, and no rule takes it for a failure.
	OutcomeRefused Outcome = "refused"

	// It went wrong. The rules count these.
	OutcomeFailed Outcome = "failed"
)

// JobDone is a message.
type JobDone struct {
	// What came of it, in a few words, for a log.
	Did string `json:"did"`

	// When it comes round again.
	DueAt time.Time `json:"due_at"`
}

// Metrics is a message.
type Metrics struct {
	// These come on top of what the service said before. Left out, they are all of them, and one that is
	// missing is no longer measured.
	Adds *bool `json:"adds,omitzero"`

	Metrics []Metric `json:"metrics"`

	Service string `json:"service"`
}

// Metric is a message.
type Metric struct {
	// What one point of it is.
	About string `json:"about"`

	Name string `json:"name"`

	Rules []Rule `json:"rules,omitzero"`

	// What its subjects are: job, route, check.
	Subject *string `json:"subject,omitzero"`

	// What its value is in: ms, rows, usd.
	Unit *string `json:"unit,omitzero"`
}

// Rule is a message.
type Rule struct {
	// For in_a_row: a label. The failures then have to come from so many different ones of it, whatever
	// their subject. Left out, each subject is looked at by itself.
	Across *string `json:"across,omitzero"`

	// How many make a problem: in a row, or for often and over among the last ones. 1 for silent.
	Count int `json:"count"`

	// What to do about it. An alert that can't say so is noise.
	Do string `json:"do"`

	// For silent: how long nothing may come.
	Hours *int `json:"hours,omitzero"`

	Kind RuleKind `json:"kind"`

	Level Level `json:"level"`

	// For over: the most that a value should be, in the metric's unit.
	Limit *float64 `json:"limit,omitzero"`

	// For often and over: how many of the last ones are looked at, a week back at most. One that was
	// refused isn't among them.
	Of *int `json:"of,omitzero"`

	// Which subjects it is for. A rule that names none is for every subject that no other rule of its
	// kind names, and one for silence that names none is for all of them together. A metric with a rule
	// that goes across a label has no other in_a_row that names any.
	Subjects []string `json:"subjects,omitzero"`

	// What is wrong, in a few words.
	Title string `json:"title"`
}

// MetricsKnown is a message.
type MetricsKnown struct {
	Pace Pace `json:"pace"`
}

// Pace is a message.
type Pace struct {
	// How many make a batch that doesn't wait.
	Full int `json:"full"`

	// How long to gather points before sending them.
	GatherMs int `json:"gather_ms"`

	// How many to hold at most, while nothing takes them.
	Hold int `json:"hold"`

	// By metric, what share of its successes to send, where that isn't all of them. Everything else is
	// always sent.
	Shares map[string]float64 `json:"shares,omitzero"`
}

// Points is a message.
type Points struct {
	Points []Point `json:"points"`

	// Who sends it.
	Service string `json:"service"`
}

// Point is a message.
type Point struct {
	// When it happened, not when it was sent.
	At time.Time `json:"at"`

	// Anything that helps to look into it. It is kept as it came, and nothing here reads it.
	Detail json.RawMessage `json:"detail,omitzero"`

	// The sender makes it up, so a batch that is sent twice is kept once.
	ID string `json:"id"`

	// What else to tell points apart by. Ids and small sets, never a name or an address.
	Labels map[string]string `json:"labels,omitzero"`

	// What was measured, such as job.run.
	Metric string `json:"metric"`

	Outcome Outcome `json:"outcome"`

	// How many it counts for, when the sender was asked to send only a share. 1 when it is left out.
	StandsFor *int `json:"stands_for,omitzero"`

	// Which one of them: the job, the route, the check. One of a small set.
	Subject *string `json:"subject,omitzero"`

	// The one number, in the metric's unit.
	Value *float64 `json:"value,omitzero"`

	// Why it was refused or failed, in a line.
	Why *string `json:"why,omitzero"`
}

// PointsTaken is a message.
type PointsTaken struct {
	// How many were here already, from a batch whose answer got lost.
	Known int `json:"known"`

	// How many were too old to keep, or from the future.
	LeftOut int `json:"left_out"`

	Pace Pace `json:"pace"`

	Saved int `json:"saved"`

	// Metrics in it that the service hasn't said anything about, so no rule was checked. Say what they
	// are.
	Unsaid []string `json:"unsaid,omitzero"`
}

// Timers is a message.
type Timers struct {
	Timers []Timer `json:"timers"`
}

// Timer is a message.
type Timer struct {
	DueAt time.Time `json:"due_at"`

	Job Job `json:"job"`
}

// RunJobPath is where RunJob is served (POST).  Answers a JobDone.
func RunJobPath(job string) string {
	return "/v1/jobs/" + job
}

// KnowMetricsPath is where KnowMetrics is served (POST).  Takes a Metrics, answers a MetricsKnown.
func KnowMetricsPath() string {
	return "/v1/metrics"
}

// TakePointsPath is where TakePoints is served (POST).  Takes a Points, answers a PointsTaken.
func TakePointsPath() string {
	return "/v1/points"
}

// ReadTimersPath is where ReadTimers is served (POST).  Answers a Timers.
func ReadTimersPath() string {
	return "/v1/timers"
}
