// Code generated from schemas/metrics.json by python -m gen. DO NOT EDIT.

// Package metrics is the contract of the metrics proxy. Takes what every service measures, keeps it,
// answers what it holds, and says when something is wrong.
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

// Order: Which points come first.
type Order string

const (
	// The last ones that happened.
	OrderNewest Order = "newest"

	// The ones with the largest value.
	OrderSlowest Order = "slowest"
)

// Apart: Something that totals can be told apart by.
type Apart string

const (
	// Who sent them.
	ApartService Apart = "service"

	// What was measured.
	ApartMetric Apart = "metric"

	// Which one of them: the job, the route, the check.
	ApartSubject Apart = "subject"

	// How they went.
	ApartOutcome Apart = "outcome"

	// Why they were refused or failed.
	ApartWhy Apart = "why"
)

// Read: Where an answer comes from.
type Read string

const (
	// Every point was read.
	ReadPoints Read = "points"

	// There are too many of them to read, or some are gone, so these are the daily totals. A size is
	// within 5% then, the window is whole UTC days, a slice of time is a day at least, and what the
	// totals don't know (first, last, different, maps) is left out.
	ReadDays Read = "days"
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

	// Anything that helps to look into it. It is kept as it came. Nothing here goes by it. Whoever reads
	// the totals can have an entry that is a map of numbers added up, by its name.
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

// AskMetrics is a message.
type AskMetrics struct {
	// How many UTC days, today's included.
	Days int `json:"days"`

	// Only these.
	Metrics []string `json:"metrics,omitzero"`

	// Only what these measure.
	Services []string `json:"services,omitzero"`
}

// MetricsMeasured is a message.
type MetricsMeasured struct {
	// The open ones, then those that closed in the window, each the newest first.
	Alerts []Alert `json:"alerts"`

	// How many closed in the window, which can be more than are here.
	Closed int `json:"closed"`

	// By service and name, the ones that nobody measures any more last.
	Metrics []Measured `json:"metrics"`

	// (YYYY-MM-DD)
	Since string `json:"since"`

	// (YYYY-MM-DD)
	Until string `json:"until"`
}

// Alert is a message.
type Alert struct {
	ClosedAt *time.Time `json:"closed_at,omitzero"`

	// well: it went well again. rule gone: nothing measures it now.
	ClosedBy *string `json:"closed_by,omitzero"`

	Do string `json:"do"`

	Failures int `json:"failures"`

	ID int `json:"id"`

	// Of the rule that opened it.
	Kind RuleKind `json:"kind"`

	// When it last happened.
	LastAt time.Time `json:"last_at"`

	Level Level `json:"level"`

	Metric string `json:"metric"`

	OpenedAt time.Time `json:"opened_at"`

	// A warning that came back within a day, so nobody is told again.
	Quiet bool `json:"quiet"`

	Service string `json:"service"`

	// Empty when the rule goes across subjects.
	Subject string `json:"subject"`

	Title string `json:"title"`

	// When somebody was told.
	ToldOpenAt *time.Time `json:"told_open_at,omitzero"`

	// Of the last failure.
	Why *string `json:"why,omitzero"`
}

// Measured is a message.
type Measured struct {
	// What one point of it is.
	About string `json:"about"`

	// Every day of the window, the oldest first, also one without a point.
	Days []Day `json:"days"`

	Failed int `json:"failed"`

	// Its service no longer measures it since then.
	GoneAt *time.Time `json:"gone_at,omitzero"`

	// The last day that it had a point, however long ago. (YYYY-MM-DD)
	LastDay *string `json:"last_day,omitzero"`

	Longest *float64 `json:"longest,omitzero"`

	Name string `json:"name"`

	Ok int `json:"ok"`

	// Within 5%, as it is read from the daily totals.
	P50 *float64 `json:"p50,omitzero"`

	// Within 5%, as it is read from the daily totals.
	P95 *float64 `json:"p95,omitzero"`

	Refused int `json:"refused"`

	Rules []Rule `json:"rules,omitzero"`

	Service string `json:"service"`

	// What its subjects are: job, route, check.
	Subject *string `json:"subject,omitzero"`

	// What its value is in: ms, rows, usd.
	Unit *string `json:"unit,omitzero"`
}

// Day is a message.
type Day struct {
	// (YYYY-MM-DD)
	Day string `json:"day"`

	Failed int `json:"failed"`

	Ok int `json:"ok"`

	Refused int `json:"refused"`
}

// Now is a message.
type Now struct {
	// The open ones, the newest first.
	Alerts []Alert `json:"alerts"`

	// The ones that had a point, by service and name.
	Metrics []Lately `json:"metrics"`

	// Every service that measures something, also one that said nothing lately.
	Services []string `json:"services"`

	Since time.Time `json:"since"`

	Until time.Time `json:"until"`
}

// Lately is a message.
type Lately struct {
	Failed int `json:"failed"`

	// How many of those failed.
	FailedHours []int `json:"failed_hours"`

	// How many in each hour, the oldest first.
	Hours []int `json:"hours"`

	LastAt time.Time `json:"last_at"`

	Longest *float64 `json:"longest,omitzero"`

	// The metric's.
	Name string `json:"name"`

	Ok int `json:"ok"`

	P50 *float64 `json:"p50,omitzero"`

	P95 *float64 `json:"p95,omitzero"`

	Refused int `json:"refused"`

	Service string `json:"service"`

	Unit *string `json:"unit,omitzero"`
}

// AskPoints is a message.
type AskPoints struct {
	// Only the newest of each subject.
	Each *bool `json:"each,omitzero"`

	// Only those whose detail has an entry of this name.
	Has *string `json:"has,omitzero"`

	// Only those with these labels.
	Labels map[string]string `json:"labels,omitzero"`

	Limit int `json:"limit"`

	// Only these. All of them, when it is left out.
	Metrics []string `json:"metrics,omitzero"`

	// The newest first, when it is left out.
	Order *Order `json:"order,omitzero"`

	// Only those that went like this.
	Outcomes []Outcome `json:"outcomes,omitzero"`

	// Only what these sent. Everybody's, when it is left out.
	Services []string `json:"services,omitzero"`

	Since time.Time `json:"since"`

	// Only of this one.
	Subject *string `json:"subject,omitzero"`

	// Up to here and not including it. Now, when it is left out.
	Until *time.Time `json:"until,omitzero"`
}

// PointsKept is a message.
type PointsKept struct {
	Points []Kept `json:"points"`

	// How far back they were looked for: later than was asked when reading further back would have been
	// too much.
	Since time.Time `json:"since"`

	Until time.Time `json:"until"`
}

// Kept is a message.
type Kept struct {
	At time.Time `json:"at"`

	Detail json.RawMessage `json:"detail,omitzero"`

	ID string `json:"id"`

	Labels map[string]string `json:"labels,omitzero"`

	Metric string `json:"metric"`

	Outcome Outcome `json:"outcome"`

	Service string `json:"service"`

	StandsFor int `json:"stands_for"`

	Subject string `json:"subject"`

	Value *float64 `json:"value,omitzero"`

	Why *string `json:"why,omitzero"`
}

// AskTotals is a message.
type AskTotals struct {
	// What to tell them apart by. With nothing named here or below it is one total for all of them.
	By []Apart `json:"by,omitzero"`

	// And by these labels.
	ByLabels []string `json:"by_labels,omitzero"`

	// Count how many different ones of this label there are.
	Different *string `json:"different,omitzero"`

	// Only those whose detail has an entry of this name.
	Has *string `json:"has,omitzero"`

	// Only those with these labels.
	Labels map[string]string `json:"labels,omitzero"`

	// The maps of numbers in their detail to add up.
	Maps []string `json:"maps,omitzero"`

	// Only these. All of them, when it is left out.
	Metrics []string `json:"metrics,omitzero"`

	// The number in their detail that the sizes are of. Their value, when it is left out.
	Of *string `json:"of,omitzero"`

	// Only those that went like this.
	Outcomes []Outcome `json:"outcomes,omitzero"`

	// Only what these sent. Everybody's, when it is left out.
	Services []string `json:"services,omitzero"`

	Since time.Time `json:"since"`

	// And by slices of time, so many seconds each.
	Slice *int `json:"slice,omitzero"`

	// Only of this one.
	Subject *string `json:"subject,omitzero"`

	// Up to here and not including it. Now, when it is left out.
	Until *time.Time `json:"until,omitzero"`
}

// Totals is a message.
type Totals struct {
	Read Read `json:"read"`

	Since time.Time `json:"since"`

	// How many seconds a slice of time is, when there are any.
	Slice *int `json:"slice,omitzero"`

	// The ones with the most points first, or by time when there are slices.
	Totals []Total `json:"totals"`

	Until time.Time `json:"until"`
}

// Total is a message.
type Total struct {
	// The start of its slice of time.
	At *time.Time `json:"at,omitzero"`

	// How many different ones of the label that was asked about.
	Different *int `json:"different,omitzero"`

	Failed int `json:"failed"`

	// The first of the points. Not from daily totals.
	First *time.Time `json:"first,omitzero"`

	Labels map[string]string `json:"labels,omitzero"`

	// The last of the points. Not from daily totals.
	Last *time.Time `json:"last,omitzero"`

	// (YYYY-MM-DD)
	LastDay string `json:"last_day"`

	Longest *float64 `json:"longest,omitzero"`

	// The maps that were asked for, by name.
	Maps map[string]Added `json:"maps,omitzero"`

	Mean *float64 `json:"mean,omitzero"`

	Metric *string `json:"metric,omitzero"`

	Ok int `json:"ok"`

	Outcome *Outcome `json:"outcome,omitzero"`

	P50 *float64 `json:"p50,omitzero"`

	P75 *float64 `json:"p75,omitzero"`

	P95 *float64 `json:"p95,omitzero"`

	P99 *float64 `json:"p99,omitzero"`

	Refused int `json:"refused"`

	Service *string `json:"service,omitzero"`

	Subject *string `json:"subject,omitzero"`

	Why *string `json:"why,omitzero"`
}

// Added is a message.
type Added struct {
	// How many of the points had the map.
	Points int `json:"points"`

	// Each of its entries, added up over them.
	Sums map[string]float64 `json:"sums"`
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

// ReadMetricsPath is where ReadMetrics is served (POST).  Takes an AskMetrics, answers a
// MetricsMeasured.
func ReadMetricsPath() string {
	return "/v1/read/metrics"
}

// ReadNowPath is where ReadNow is served (POST).  Answers a Now.
func ReadNowPath() string {
	return "/v1/read/now"
}

// ReadPointsPath is where ReadPoints is served (POST).  Takes an AskPoints, answers a PointsKept.
func ReadPointsPath() string {
	return "/v1/read/points"
}

// ReadTotalsPath is where ReadTotals is served (POST).  Takes an AskTotals, answers a Totals.
func ReadTotalsPath() string {
	return "/v1/read/totals"
}

// ReadTimersPath is where ReadTimers is served (POST).  Answers a Timers.
func ReadTimersPath() string {
	return "/v1/timers"
}
