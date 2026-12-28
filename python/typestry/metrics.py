# Generated from schemas/metrics.json by python -m gen. Do not edit.
"""The contract of the metrics proxy. Takes what every service measures, keeps it, and says when something
is wrong.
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
    # Anything that helps to look into it. It is kept as it came, and nothing here reads it.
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

READ_TIMERS: Route[None, Timers] = Route(
    "read_timers", "POST", "/v1/timers", None, Timers)
