# Generated from schemas/metrics.json by python -m gen. Do not edit.
"""The contract of the metrics proxy. Takes what every service measures, keeps it, answers what it holds,
and says when something is wrong.
"""

from __future__ import annotations

from typing import Any, Literal, NotRequired, TypedDict

from typestry import Route

# Work that comes round by the calendar.
type Job = Literal[
    # One email with the warnings that nobody has heard of yet. None when there are none.
    "metrics-morning",
    # The points of the days that are too long ago go. The daily totals stay.
    "metrics-clean-up",
    # Something may have been silent for too long: it is due when the first one can be. Not among the timers
    # while no metric has a rule for that.
    "metrics-silence",
]

# What a rule looks for.
type RuleKind = Literal[
    # So many failures one after another, with nothing that went well in between.
    "in_a_row",
    # So many failures among the last ones, whatever went well in between. It is over once there are half as
    # many.
    "often",
    # So many of the last ones that went well had a value over a limit: it works, and it is slow. It is over
    # once there are half as many.
    "over",
    # Nothing for so many hours, not even a failure: it no longer runs. The next one ends it.
    "silent",
]

# How loud an alert is.
type Level = Literal[
    # Something to look at. It waits for the morning's email.
    "warning",
    # Something to stop for. It is sent at once, and so is the word that it recovered.
    "critical",
]

# How the thing that a point is about went.
type Outcome = Literal[
    # It went as it should.
    "ok",
    # A normal no. It is kept and counted, and no rule takes it for a failure.
    "refused",
    # It went wrong. The rules count these.
    "failed",
]

# Which points come first.
type Order = Literal[
    # The last ones that happened.
    "newest",
    # The ones with the largest value.
    "slowest",
]

# Something that totals can be told apart by.
type Apart = Literal[
    # Who sent them.
    "service",
    # What was measured.
    "metric",
    # Which one of them: the job, the route, the check.
    "subject",
    # How they went.
    "outcome",
    # Why they were refused or failed.
    "why",
]

# Where an answer comes from.
type Read = Literal[
    # Every point was read.
    "points",
    # There are too many of them to read, or some are gone, so these are the daily totals. A size is within 5%
    # then, the window is whole UTC days, a slice of time is a day at least, and what the totals don't know
    # (first, last, different, maps) is left out.
    "days",
]


class JobDone(TypedDict):
    # What came of it, in a few words, for a log.
    did: str
    # When it comes round again. (RFC 3339)
    due_at: str


class Metrics(TypedDict):
    # These come on top of what the service said before. Left out, they are all of them, and one that is
    # missing is no longer measured.
    adds: NotRequired[bool]
    metrics: list[Metric]
    service: str


class Metric(TypedDict):
    # What one point of it is.
    about: str
    name: str
    rules: NotRequired[list[Rule]]
    # What its subjects are: job, route, check.
    subject: NotRequired[str]
    # What its value is in: ms, rows, usd.
    unit: NotRequired[str]


class Rule(TypedDict):
    # For in_a_row: a label. The failures then have to come from so many different ones of it, whatever their
    # subject. Left out, each subject is looked at by itself.
    across: NotRequired[str]
    # How many make a problem: in a row, or for often and over among the last ones. 1 for silent.
    count: int
    # What to do about it. An alert that can't say so is noise.
    do: str
    # For silent: how long nothing may come.
    hours: NotRequired[int]
    kind: RuleKind
    level: Level
    # For over: the most that a value should be, in the metric's unit.
    limit: NotRequired[float]
    # For often and over: how many of the last ones are looked at, a week back at most. One that was refused
    # isn't among them.
    of: NotRequired[int]
    # Which subjects it is for. A rule that names none is for every subject that no other rule of its kind
    # names, and one for silence that names none is for all of them together. A metric with a rule that goes
    # across a label has no other in_a_row that names any.
    subjects: NotRequired[list[str]]
    # What is wrong, in a few words.
    title: str


class MetricsKnown(TypedDict):
    pace: Pace


class Pace(TypedDict):
    # How many make a batch that doesn't wait.
    full: int
    # How long to gather points before sending them.
    gather_ms: int
    # How many to hold at most, while nothing takes them.
    hold: int
    # By metric, what share of its successes to send, where that isn't all of them. Everything else is always
    # sent.
    shares: NotRequired[dict[str, float]]


class Points(TypedDict):
    points: list[Point]
    # Who sends it.
    service: str


class Point(TypedDict):
    # When it happened, not when it was sent. (RFC 3339)
    at: str
    # Anything that helps to look into it. It is kept as it came. Nothing here goes by it. Whoever reads the
    # totals can have an entry that is a map of numbers added up, by its name.
    detail: NotRequired[Any]
    # The sender makes it up, so a batch that is sent twice is kept once.
    id: str
    # What else to tell points apart by. Ids and small sets, never a name or an address.
    labels: NotRequired[dict[str, str]]
    # What was measured, such as job.run.
    metric: str
    outcome: Outcome
    # How many it counts for, when the sender was asked to send only a share. 1 when it is left out.
    stands_for: NotRequired[int]
    # Which one of them: the job, the route, the check. One of a small set.
    subject: NotRequired[str]
    # The one number, in the metric's unit.
    value: NotRequired[float]
    # Why it was refused or failed, in a line.
    why: NotRequired[str]


class PointsTaken(TypedDict):
    # How many were here already, from a batch whose answer got lost.
    known: int
    # How many were too old to keep, or from the future.
    left_out: int
    pace: Pace
    saved: int
    # Metrics in it that the service hasn't said anything about, so no rule was checked. Say what they are.
    unsaid: NotRequired[list[str]]


class AskMetrics(TypedDict):
    # How many UTC days, today's included.
    days: int
    # Only these.
    metrics: NotRequired[list[str]]
    # Only what these measure.
    services: NotRequired[list[str]]


class MetricsMeasured(TypedDict):
    # The open ones, then those that closed in the window, each the newest first.
    alerts: list[Alert]
    # How many closed in the window, which can be more than are here.
    closed: int
    # By service and name, the ones that nobody measures any more last.
    metrics: list[Measured]
    # (YYYY-MM-DD)
    since: str
    # (YYYY-MM-DD)
    until: str


class Alert(TypedDict):
    # (RFC 3339)
    closed_at: NotRequired[str]
    # well: it went well again. rule gone: nothing measures it now.
    closed_by: NotRequired[str]
    do: str
    failures: int
    id: int
    # Of the rule that opened it.
    kind: RuleKind
    # When it last happened. (RFC 3339)
    last_at: str
    level: Level
    metric: str
    # (RFC 3339)
    opened_at: str
    # A warning that came back within a day, so nobody is told again.
    quiet: bool
    service: str
    # Empty when the rule goes across subjects.
    subject: str
    title: str
    # When somebody was told. (RFC 3339)
    told_open_at: NotRequired[str]
    # Of the last failure.
    why: NotRequired[str]


class Measured(TypedDict):
    # What one point of it is.
    about: str
    # Every day of the window, the oldest first, also one without a point.
    days: list[Day]
    failed: int
    # Its service no longer measures it since then. (RFC 3339)
    gone_at: NotRequired[str]
    # The last day that it had a point, however long ago. (YYYY-MM-DD)
    last_day: NotRequired[str]
    longest: NotRequired[float]
    name: str
    ok: int
    # Within 5%, as it is read from the daily totals.
    p50: NotRequired[float]
    # Within 5%, as it is read from the daily totals.
    p95: NotRequired[float]
    refused: int
    rules: NotRequired[list[Rule]]
    service: str
    # What its subjects are: job, route, check.
    subject: NotRequired[str]
    # What its value is in: ms, rows, usd.
    unit: NotRequired[str]


class Day(TypedDict):
    # (YYYY-MM-DD)
    day: str
    failed: int
    ok: int
    refused: int


class Now(TypedDict):
    # The open ones, the newest first.
    alerts: list[Alert]
    # The ones that had a point, by service and name.
    metrics: list[Lately]
    # Every service that measures something, also one that said nothing lately.
    services: list[str]
    # (RFC 3339)
    since: str
    # (RFC 3339)
    until: str


class Lately(TypedDict):
    failed: int
    # How many of those failed.
    failed_hours: list[int]
    # How many in each hour, the oldest first.
    hours: list[int]
    # (RFC 3339)
    last_at: str
    longest: NotRequired[float]
    # The metric's.
    name: str
    ok: int
    p50: NotRequired[float]
    p95: NotRequired[float]
    refused: int
    service: str
    unit: NotRequired[str]


class AskPoints(TypedDict):
    # Only the newest of each subject.
    each: NotRequired[bool]
    # Only those whose detail has an entry of this name.
    has: NotRequired[str]
    # Only those with these labels.
    labels: NotRequired[dict[str, str]]
    limit: int
    # Only these. All of them, when it is left out.
    metrics: NotRequired[list[str]]
    # The newest first, when it is left out.
    order: NotRequired[Order]
    # Only those that went like this.
    outcomes: NotRequired[list[Outcome]]
    # Only what these sent. Everybody's, when it is left out.
    services: NotRequired[list[str]]
    # (RFC 3339)
    since: str
    # Only of this one.
    subject: NotRequired[str]
    # Up to here and not including it. Now, when it is left out. (RFC 3339)
    until: NotRequired[str]


class PointsKept(TypedDict):
    points: list[Kept]
    # How far back they were looked for: later than was asked when reading further back would have been too
    # much. (RFC 3339)
    since: str
    # (RFC 3339)
    until: str


class Kept(TypedDict):
    # (RFC 3339)
    at: str
    detail: NotRequired[Any]
    id: str
    labels: NotRequired[dict[str, str]]
    metric: str
    outcome: Outcome
    service: str
    stands_for: int
    subject: str
    value: NotRequired[float]
    why: NotRequired[str]


class AskTotals(TypedDict):
    # What to tell them apart by. With nothing named here or below it is one total for all of them.
    by: NotRequired[list[Apart]]
    # And by these labels.
    by_labels: NotRequired[list[str]]
    # Count how many different ones of this label there are.
    different: NotRequired[str]
    # Only those whose detail has an entry of this name.
    has: NotRequired[str]
    # Only those with these labels.
    labels: NotRequired[dict[str, str]]
    # The maps of numbers in their detail to add up.
    maps: NotRequired[list[str]]
    # Only these. All of them, when it is left out.
    metrics: NotRequired[list[str]]
    # The number in their detail that the sizes are of. Their value, when it is left out.
    of: NotRequired[str]
    # Only those that went like this.
    outcomes: NotRequired[list[Outcome]]
    # Only what these sent. Everybody's, when it is left out.
    services: NotRequired[list[str]]
    # (RFC 3339)
    since: str
    # And by slices of time, so many seconds each.
    slice: NotRequired[int]
    # Only of this one.
    subject: NotRequired[str]
    # Up to here and not including it. Now, when it is left out. (RFC 3339)
    until: NotRequired[str]


class Totals(TypedDict):
    read: Read
    # (RFC 3339)
    since: str
    # How many seconds a slice of time is, when there are any.
    slice: NotRequired[int]
    # The ones with the most points first, or by time when there are slices.
    totals: list[Total]
    # (RFC 3339)
    until: str


class Total(TypedDict):
    # The start of its slice of time. (RFC 3339)
    at: NotRequired[str]
    # How many different ones of the label that was asked about.
    different: NotRequired[int]
    failed: int
    # The first of the points. Not from daily totals. (RFC 3339)
    first: NotRequired[str]
    labels: NotRequired[dict[str, str]]
    # The last of the points. Not from daily totals. (RFC 3339)
    last: NotRequired[str]
    # (YYYY-MM-DD)
    last_day: str
    longest: NotRequired[float]
    # The maps that were asked for, by name.
    maps: NotRequired[dict[str, Added]]
    mean: NotRequired[float]
    metric: NotRequired[str]
    ok: int
    outcome: NotRequired[Outcome]
    p50: NotRequired[float]
    p75: NotRequired[float]
    p95: NotRequired[float]
    p99: NotRequired[float]
    refused: int
    service: NotRequired[str]
    subject: NotRequired[str]
    why: NotRequired[str]


class Added(TypedDict):
    # How many of the points had the map.
    points: int
    # Each of its entries, added up over them.
    sums: dict[str, float]


class Timers(TypedDict):
    timers: list[Timer]


class Timer(TypedDict):
    # (RFC 3339)
    due_at: str
    job: Job


RUN_JOB: Route[None, JobDone] = Route(
    "run_job", "POST", "/v1/jobs/{job}", None, JobDone)

KNOW_METRICS: Route[Metrics, MetricsKnown] = Route(
    "know_metrics", "POST", "/v1/metrics", Metrics, MetricsKnown)

TAKE_POINTS: Route[Points, PointsTaken] = Route(
    "take_points", "POST", "/v1/points", Points, PointsTaken)

READ_METRICS: Route[AskMetrics, MetricsMeasured] = Route(
    "read_metrics", "POST", "/v1/read/metrics", AskMetrics, MetricsMeasured)

READ_NOW: Route[None, Now] = Route(
    "read_now", "POST", "/v1/read/now", None, Now)

READ_POINTS: Route[AskPoints, PointsKept] = Route(
    "read_points", "POST", "/v1/read/points", AskPoints, PointsKept)

READ_TOTALS: Route[AskTotals, Totals] = Route(
    "read_totals", "POST", "/v1/read/totals", AskTotals, Totals)

READ_TIMERS: Route[None, Timers] = Route(
    "read_timers", "POST", "/v1/timers", None, Timers)
