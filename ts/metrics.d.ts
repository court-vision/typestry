// Generated from schemas/metrics.json by python -m gen. Do not edit.

/**
 * The contract of the metrics proxy. Takes what every service measures, keeps it, answers what it
 * holds, and says when something is wrong.
 */

/** Work that comes round by the calendar. */
export type Job =
  /** One email with the warnings that nobody has heard of yet. None when there are none. */
  | "metrics-morning"
  /** The points of the days that are too long ago go. The daily totals stay. */
  | "metrics-clean-up"
  /**
   * Something may have been silent for too long: it is due when the first one can be. Not among the
   * timers while no metric has a rule for that.
   */
  | "metrics-silence";

/** What a rule looks for. */
export type RuleKind =
  /** So many failures one after another, with nothing that went well in between. */
  | "in_a_row"
  /**
   * So many failures among the last ones, whatever went well in between. It is over once there are
   * half as many.
   */
  | "often"
  /**
   * So many of the last ones that went well had a value over a limit: it works, and it is slow. It is
   * over once there are half as many.
   */
  | "over"
  /** Nothing for so many hours, not even a failure: it no longer runs. The next one ends it. */
  | "silent";

/** How loud an alert is. */
export type Level =
  /** Something to look at. It waits for the morning's email. */
  | "warning"
  /** Something to stop for. It is sent at once, and so is the word that it recovered. */
  | "critical";

/** How the thing that a point is about went. */
export type Outcome =
  /** It went as it should. */
  | "ok"
  /** A normal no. It is kept and counted, and no rule takes it for a failure. */
  | "refused"
  /** It went wrong. The rules count these. */
  | "failed";

/** Which points come first. */
export type Order =
  /** The last ones that happened. */
  | "newest"
  /** The ones with the largest value. */
  | "slowest";

/** Something that totals can be told apart by. */
export type Apart =
  /** Who sent them. */
  | "service"
  /** What was measured. */
  | "metric"
  /** Which one of them: the job, the route, the check. */
  | "subject"
  /** How they went. */
  | "outcome"
  /** Why they were refused or failed. */
  | "why";

/** Where an answer comes from. */
export type Read =
  /** Every point was read. */
  | "points"
  /**
   * There are too many of them to read, or some are gone, so these are the daily totals. A size is
   * within 5% then, the window is whole UTC days, a slice of time is a day at least, and what the
   * totals don't know (first, last, different, maps) is left out.
   */
  | "days";

export interface JobDone {
  /** What came of it, in a few words, for a log. */
  did: string;
  /** When it comes round again. (RFC 3339) */
  due_at: string;
}

export interface Metrics {
  /**
   * These come on top of what the service said before. Left out, they are all of them, and one that is
   * missing is no longer measured.
   */
  adds?: boolean;
  metrics: Metric[];
  service: string;
}

export interface Metric {
  /** What one point of it is. */
  about: string;
  name: string;
  rules?: Rule[];
  /** What its subjects are: job, route, check. */
  subject?: string;
  /** What its value is in: ms, rows, usd. */
  unit?: string;
}

export interface Rule {
  /**
   * For in_a_row: a label. The failures then have to come from so many different ones of it, whatever
   * their subject. Left out, each subject is looked at by itself.
   */
  across?: string;
  /** How many make a problem: in a row, or for often and over among the last ones. 1 for silent. */
  count: number;
  /** What to do about it. An alert that can't say so is noise. */
  do: string;
  /** For silent: how long nothing may come. */
  hours?: number;
  kind: RuleKind;
  level: Level;
  /** For over: the most that a value should be, in the metric's unit. */
  limit?: number;
  /**
   * For often and over: how many of the last ones are looked at, a week back at most. One that was
   * refused isn't among them.
   */
  of?: number;
  /**
   * Which subjects it is for. A rule that names none is for every subject that no other rule of its
   * kind names, and one for silence that names none is for all of them together. A metric with a rule
   * that goes across a label has no other in_a_row that names any.
   */
  subjects?: string[];
  /** What is wrong, in a few words. */
  title: string;
}

export interface MetricsKnown {
  pace: Pace;
}

export interface Pace {
  /** How many make a batch that doesn't wait. */
  full: number;
  /** How long to gather points before sending them. */
  gather_ms: number;
  /** How many to hold at most, while nothing takes them. */
  hold: number;
  /**
   * By metric, what share of its successes to send, where that isn't all of them. Everything else is
   * always sent.
   */
  shares?: { [key: string]: number };
}

export interface Points {
  points: Point[];
  /** Who sends it. */
  service: string;
}

export interface Point {
  /** When it happened, not when it was sent. (RFC 3339) */
  at: string;
  /**
   * Anything that helps to look into it. It is kept as it came. Nothing here goes by it. Whoever reads
   * the totals can have an entry that is a map of numbers added up, by its name.
   */
  detail?: unknown;
  /** The sender makes it up, so a batch that is sent twice is kept once. */
  id: string;
  /** What else to tell points apart by. Ids and small sets, never a name or an address. */
  labels?: { [key: string]: string };
  /** What was measured, such as job.run. */
  metric: string;
  outcome: Outcome;
  /** How many it counts for, when the sender was asked to send only a share. 1 when it is left out. */
  stands_for?: number;
  /** Which one of them: the job, the route, the check. One of a small set. */
  subject?: string;
  /** The one number, in the metric's unit. */
  value?: number;
  /** Why it was refused or failed, in a line. */
  why?: string;
}

export interface PointsTaken {
  /** How many were here already, from a batch whose answer got lost. */
  known: number;
  /** How many were too old to keep, or from the future. */
  left_out: number;
  pace: Pace;
  saved: number;
  /**
   * Metrics in it that the service hasn't said anything about, so no rule was checked. Say what they
   * are.
   */
  unsaid?: string[];
}

export interface AskMetrics {
  /** How many UTC days, today's included. */
  days: number;
  /** Only these. */
  metrics?: string[];
  /** Only what these measure. */
  services?: string[];
}

export interface MetricsMeasured {
  /** The open ones, then those that closed in the window, each the newest first. */
  alerts: Alert[];
  /** How many closed in the window, which can be more than are here. */
  closed: number;
  /** By service and name, the ones that nobody measures any more last. */
  metrics: Measured[];
  /** (YYYY-MM-DD) */
  since: string;
  /** (YYYY-MM-DD) */
  until: string;
}

export interface Alert {
  /** (RFC 3339) */
  closed_at?: string;
  /** well: it went well again. rule gone: nothing measures it now. */
  closed_by?: string;
  do: string;
  failures: number;
  id: number;
  /** Of the rule that opened it. */
  kind: RuleKind;
  /** When it last happened. (RFC 3339) */
  last_at: string;
  level: Level;
  metric: string;
  /** (RFC 3339) */
  opened_at: string;
  /** A warning that came back within a day, so nobody is told again. */
  quiet: boolean;
  service: string;
  /** Empty when the rule goes across subjects. */
  subject: string;
  title: string;
  /** When somebody was told. (RFC 3339) */
  told_open_at?: string;
  /** Of the last failure. */
  why?: string;
}

export interface Measured {
  /** What one point of it is. */
  about: string;
  /** Every day of the window, the oldest first, also one without a point. */
  days: Day[];
  failed: number;
  /** Its service no longer measures it since then. (RFC 3339) */
  gone_at?: string;
  /** The last day that it had a point, however long ago. (YYYY-MM-DD) */
  last_day?: string;
  longest?: number;
  name: string;
  ok: number;
  /** Within 5%, as it is read from the daily totals. */
  p50?: number;
  /** Within 5%, as it is read from the daily totals. */
  p95?: number;
  refused: number;
  rules?: Rule[];
  service: string;
  /** What its subjects are: job, route, check. */
  subject?: string;
  /** What its value is in: ms, rows, usd. */
  unit?: string;
}

export interface Day {
  /** (YYYY-MM-DD) */
  day: string;
  failed: number;
  ok: number;
  refused: number;
}

export interface Now {
  /** The open ones, the newest first. */
  alerts: Alert[];
  /** The ones that had a point, by service and name. */
  metrics: Lately[];
  /** Every service that measures something, also one that said nothing lately. */
  services: string[];
  /** (RFC 3339) */
  since: string;
  /** (RFC 3339) */
  until: string;
}

export interface Lately {
  failed: number;
  /** How many of those failed. */
  failed_hours: number[];
  /** How many in each hour, the oldest first. */
  hours: number[];
  /** (RFC 3339) */
  last_at: string;
  longest?: number;
  /** The metric's. */
  name: string;
  ok: number;
  p50?: number;
  p95?: number;
  refused: number;
  service: string;
  unit?: string;
}

export interface AskPoints {
  /** Only the newest of each subject. */
  each?: boolean;
  /** Only those whose detail has an entry of this name. */
  has?: string;
  /** Only those with these labels. */
  labels?: { [key: string]: string };
  limit: number;
  /** Only these. All of them, when it is left out. */
  metrics?: string[];
  /** The newest first, when it is left out. */
  order?: Order;
  /** Only those that went like this. */
  outcomes?: Outcome[];
  /** Only what these sent. Everybody's, when it is left out. */
  services?: string[];
  /** (RFC 3339) */
  since: string;
  /** Only of this one. */
  subject?: string;
  /** Up to here and not including it. Now, when it is left out. (RFC 3339) */
  until?: string;
}

export interface PointsKept {
  points: Kept[];
  /**
   * How far back they were looked for: later than was asked when reading further back would have been
   * too much. (RFC 3339)
   */
  since: string;
  /** (RFC 3339) */
  until: string;
}

export interface Kept {
  /** (RFC 3339) */
  at: string;
  detail?: unknown;
  id: string;
  labels?: { [key: string]: string };
  metric: string;
  outcome: Outcome;
  service: string;
  stands_for: number;
  subject: string;
  value?: number;
  why?: string;
}

export interface AskTotals {
  /** What to tell them apart by. With nothing named here or below it is one total for all of them. */
  by?: Apart[];
  /** And by these labels. */
  by_labels?: string[];
  /** Count how many different ones of this label there are. */
  different?: string;
  /** Only those whose detail has an entry of this name. */
  has?: string;
  /** Only those with these labels. */
  labels?: { [key: string]: string };
  /** The maps of numbers in their detail to add up. */
  maps?: string[];
  /** Only these. All of them, when it is left out. */
  metrics?: string[];
  /** The number in their detail that the sizes are of. Their value, when it is left out. */
  of?: string;
  /** Only those that went like this. */
  outcomes?: Outcome[];
  /** Only what these sent. Everybody's, when it is left out. */
  services?: string[];
  /** (RFC 3339) */
  since: string;
  /** And by slices of time, so many seconds each. */
  slice?: number;
  /** Only of this one. */
  subject?: string;
  /** Up to here and not including it. Now, when it is left out. (RFC 3339) */
  until?: string;
}

export interface Totals {
  read: Read;
  /** (RFC 3339) */
  since: string;
  /** How many seconds a slice of time is, when there are any. */
  slice?: number;
  /** The ones with the most points first, or by time when there are slices. */
  totals: Total[];
  /** (RFC 3339) */
  until: string;
}

export interface Total {
  /** The start of its slice of time. (RFC 3339) */
  at?: string;
  /** How many different ones of the label that was asked about. */
  different?: number;
  failed: number;
  /** The first of the points. Not from daily totals. (RFC 3339) */
  first?: string;
  labels?: { [key: string]: string };
  /** The last of the points. Not from daily totals. (RFC 3339) */
  last?: string;
  /** (YYYY-MM-DD) */
  last_day: string;
  longest?: number;
  /** The maps that were asked for, by name. */
  maps?: { [key: string]: Added };
  mean?: number;
  metric?: string;
  ok: number;
  outcome?: Outcome;
  p50?: number;
  p75?: number;
  p95?: number;
  p99?: number;
  refused: number;
  service?: string;
  subject?: string;
  why?: string;
}

export interface Added {
  /** How many of the points had the map. */
  points: number;
  /** Each of its entries, added up over them. */
  sums: { [key: string]: number };
}

export interface Timers {
  timers: Timer[];
}

export interface Timer {
  /** (RFC 3339) */
  due_at: string;
  job: Job;
}
