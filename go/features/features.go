// Code generated from schemas/features.json by python -m gen. DO NOT EDIT.

// Package features is the contract of the features service. The league math, the optimizers and the
// pricing engine.
package features

import (
	"encoding/json"
	"time"
)

// Sport: The sports a league can play. A request that names none is basketball's, as every request was
// before there was a second one.
type Sport string

const (
	SportNBA Sport = "nba"

	SportNfl Sport = "nfl"

	// An answer names it only to a caller that asked about baseball, so nobody meets the word first.
	SportMlb Sport = "mlb"
)

// MatchupStatus: Where a matchup stands.
type MatchupStatus string

const (
	MatchupStatusFinal MatchupStatus = "final"

	MatchupStatusCurrent MatchupStatus = "current"

	MatchupStatusUpcoming MatchupStatus = "upcoming"
)

// MatchupResult: How a finished matchup went for your team.
type MatchupResult string

const (
	MatchupResultW MatchupResult = "W"

	MatchupResultL MatchupResult = "L"

	MatchupResultT MatchupResult = "T"
)

// ScoringFormat: How a league scores.
type ScoringFormat string

const (
	ScoringFormatPoints ScoringFormat = "points"

	ScoringFormatCategories ScoringFormat = "categories"
)

// Statuses: Which status a board reads: ESPN's alone, or our verdicts where we have one.
type Statuses string

const (
	StatusesESPN Statuses = "espn"

	StatusesVerdicts Statuses = "verdicts"
)

// StreamMode: What a streamer list is for: the rest of the week, or one day.
type StreamMode string

const (
	StreamModeWeek StreamMode = "week"

	StreamModeDaily StreamMode = "daily"
)

// SwapBasis: What the dropped player was valued by.
type SwapBasis string

const (
	// His rest-of-season price per game.
	SwapBasisSeason SwapBasis = "season"

	// The season projection, not the board's average.
	SwapBasisProjection SwapBasis = "projection"

	// The board's average.
	SwapBasisAverage SwapBasis = "average"
)

// LinesView: Which estimate a `lines` call reads.
type LinesView string

const (
	// The model: skill, role and games.
	LinesViewProjection LinesView = "projection"

	// Recent form alone, as the stored averages have it. Refused until it is built.
	LinesViewRecentForm LinesView = "recent_form"
)

// StateBasis: How a state came to be.
type StateBasis string

const (
	// Built as the data platform's stored morning came in, beside it and compared with it.
	StateBasisMorning StateBasis = "morning"

	// Rebuilt from what the tables hold then: a verdict, a note, the schedule, a player's team, a game's
	// box score at its final, or the day turning.
	StateBasisRerun StateBasis = "rerun"
)

// NotesRead: Whose notes a build reads.
type NotesRead string

const (
	// The notes written by hand alone.
	NotesReadHand NotesRead = "hand"

	// The analyst's notes laid under the ones written by hand: a player whose note by hand is in force is
	// read off that one alone.
	NotesReadAnalyst NotesRead = "analyst"
)

// LineStep: What a part of the model does to a night.
type LineStep string

const (
	// His season so far, every game alike, and a few games of his preseason projection.
	LineStepUsual LineStep = "usual"

	// His newest games count for more.
	LineStepRecent LineStep = "recent"

	// Who of his teammates is out, held to who was in the games he has played.
	LineStepTeammates LineStep = "teammates"

	// The first games after an absence.
	LineStepBack LineStep = "back"

	// How the league scores against what was projected of it, and how the young get better.
	LineStepLeague LineStep = "league"

	// A note on his minutes or his share of the ball, by hand or the analyst's.
	LineStepNote LineStep = "note"

	// Who the game is against, and where.
	LineStepOpponent LineStep = "opponent"

	// Whether he plays: no step of his line.
	LineStepChance LineStep = "chance"
)

// IdeaVerdict: What a run came to, over the whole board.
type IdeaVerdict string

const (
	IdeaVerdictWorse IdeaVerdict = "worse"

	// Better at something, and worse at nothing by more than `TOLERATED`.
	IdeaVerdictBetter IdeaVerdict = "better"

	// Better at one thing and worse at another, and neither is small beside the other.
	IdeaVerdictMixed IdeaVerdict = "mixed"

	// Nothing that could be told from luck, or that mattered.
	IdeaVerdictSame IdeaVerdict = "same"
)

// BoardWhen: When a night was priced, or what was, for a figure of the board.
type BoardWhen string

const (
	// That morning, on the injury report of the evening before.
	BoardWhenTonight BoardWhen = "tonight"

	// The same nights as the lineups lock, on the day's own report: who is out is mostly known.
	BoardWhenTipoff BoardWhen = "tipoff"

	// Seven days ahead.
	BoardWhenWeek BoardWhen = "week"

	// Twenty-eight days ahead.
	BoardWhenMonth BoardWhen = "month"

	// All the games left.
	BoardWhenRestOfSeason BoardWhen = "rest_of_season"
)

// BoardFigure: What the board judges.
type BoardFigure string

const (
	BoardFigureMinutes BoardFigure = "minutes"

	// The typical miss of a line, in points.
	BoardFigurePoints BoardFigure = "points"

	// The typical miss in points had his minutes been known.
	BoardFigurePointsAtHisMinutes BoardFigure = "points_at_his_minutes"

	// Brier's score of the chance to play.
	BoardFigureChance BoardFigure = "chance"

	// The typical miss in games played.
	BoardFigureGames BoardFigure = "games"

	// The points a night's three best pickups came to, each. Higher is better.
	BoardFigurePickups BoardFigure = "pickups"

	// The share of close start-or-sit calls it had right. Higher is better.
	BoardFigureCloseCalls BoardFigure = "close_calls"
)

// BoardReads: What a comparison comes to.
type BoardReads string

const (
	BoardReadsBetter BoardReads = "better"

	BoardReadsSame BoardReads = "same"

	BoardReadsMaybeWorse BoardReads = "maybe_worse"

	BoardReadsWorse BoardReads = "worse"

	// More than luck usually does, and not enough to act on: one in twenty of these is luck.
	BoardReadsMaybeBetter BoardReads = "maybe_better"
)

// TrialOutcome: Where a trial stands.
type TrialOutcome string

const (
	// Fewer nights than a trial takes, so far.
	TrialOutcomeRunning TrialOutcome = "running"

	// Worse at nothing, as far as the nights can tell: it may go live.
	TrialOutcomeHeld TrialOutcome = "held"

	// Worse at something, by more than 0.2% and by more than luck usually does.
	TrialOutcomeHarmed TrialOutcome = "harmed"
)

// IdeaKind: Whether an idea adds to the live model or takes a part of it away.
type IdeaKind string

const (
	// Something the live model does not do.
	IdeaKindNew IdeaKind = "new"

	// Something it does, taken away.
	IdeaKindLive IdeaKind = "live"
)

// IdeaAim: What an idea is meant to move. Its values are picked on this, and it is judged on the whole
// board.
type IdeaAim string

const (
	IdeaAimPoints IdeaAim = "points"

	IdeaAimMinutes IdeaAim = "minutes"

	IdeaAimChance IdeaAim = "chance"
)

// LineupMode: How days ahead are lined up: as set on ESPN (carried forward) or the best fit for each
// day's games.
type LineupMode string

const (
	LineupModeESPN LineupMode = "espn"

	LineupModeBest LineupMode = "best"
)

// GameStatus: Where a game stands.
type GameStatus string

const (
	GameStatusScheduled GameStatus = "scheduled"

	GameStatusLive GameStatus = "live"

	GameStatusFinal GameStatus = "final"
)

// PreviewedSeat: Whose spot a previewed free agent may have on a day whose lineup is set.
type PreviewedSeat string

const (
	// Whichever is worth most: the user sets the lineup around him himself.
	PreviewedSeatBest PreviewedSeat = "best"

	// An open one, else that of a starter with no game: how a pickup scheduled to start is seated when it
	// is made. A starter who plays never sits for him, and he stays on the bench when a better player of
	// yours there would have the spot.
	PreviewedSeatIdle PreviewedSeat = "idle"

	// An open one only: nobody moves for him.
	PreviewedSeatOpen PreviewedSeat = "open"
)

// DayKind: Whether a day is over, today, or still to come.
type DayKind string

const (
	DayKindPast DayKind = "past"

	DayKindToday DayKind = "today"

	DayKindFuture DayKind = "future"
)

// RowKind: What a row holds: a player, an open spot, or a previewed add.
type RowKind string

const (
	RowKindPlayer RowKind = "player"

	RowKindOpen RowKind = "open"

	RowKindIncoming RowKind = "incoming"
)

// CellState: How a player's day stands.
type CellState string

const (
	CellStateNone CellState = "none"

	CellStateFinal CellState = "final"

	CellStateLive CellState = "live"

	CellStateUpcoming CellState = "upcoming"

	CellStateOut CellState = "out"

	CellStateDnp CellState = "dnp"

	// His team plays and he isn't expected to: a starting pitcher between two turns. Said only of a sport
	// whose players take turns.
	CellStateRests CellState = "rests"
)

// CellTag: Why a game doesn't count.
type CellTag string

const (
	CellTagBENCH CellTag = "BENCH"

	CellTagSITS CellTag = "SITS"

	CellTagIR CellTag = "IR"

	CellTagDROP CellTag = "DROP"

	// A start the league's limit has no room for by then. Said only in a league with one.
	CellTagLIMIT CellTag = "LIMIT"
)

// SeatGroup: Which part of the lineup a spot is in.
type SeatGroup string

const (
	SeatGroupActive SeatGroup = "active"

	SeatGroupBench SeatGroup = "bench"

	SeatGroupIr SeatGroup = "ir"

	SeatGroupDrop SeatGroup = "drop"
)

// AddsPer: What the league's limit is counted over.
type AddsPer string

const (
	AddsPerMatchup AddsPer = "matchup"

	AddsPerGameDay AddsPer = "game_day"
)

// LineupMoveRole: What a move does: bench to a starting slot, anything to the bench, or the rest (one
// starting slot to another, and IR). In the order moves are sent.
type LineupMoveRole string

const (
	LineupMoveRoleStart LineupMoveRole = "start"

	LineupMoveRoleShift LineupMoveRole = "shift"

	LineupMoveRoleBench LineupMoveRole = "bench"
)

// LaneState: How a lane's day went, or is planned to.
type LaneState string

const (
	// A switch that went through.
	LaneStateMade LaneState = "made"

	// A switch whose pickup is pending.
	LaneStateScheduled LaneState = "scheduled"

	// A switch that didn't go through: the spot's player stayed.
	LaneStateFailed LaneState = "failed"

	// The lane decided to keep him.
	LaneStateKept LaneState = "kept"

	// No decision was made in time.
	LaneStateMissed LaneState = "missed"

	// The plan ahead, which can change.
	LaneStateProjected LaneState = "projected"
)

// AddsLimitKind: How the league sets the matchup's adds: a known total, one whose days aren't counted
// yet, or no limit.
type AddsLimitKind string

const (
	AddsLimitKindTotal AddsLimitKind = "total"

	AddsLimitKindUncounted AddsLimitKind = "uncounted"

	AddsLimitKindNone AddsLimitKind = "none"
)

// RacePointKind: What a point of the race is: its start, a finished day, now, or a day ahead.
type RacePointKind string

const (
	RacePointKindStart RacePointKind = "start"

	RacePointKindFinal RacePointKind = "final"

	RacePointKindNow RacePointKind = "now"

	RacePointKindProjected RacePointKind = "projected"
)

// DayTotalsFrom: Where a finished day's totals came from: ESPN's nightly snapshot, or the week's own
// day totals.
type DayTotalsFrom string

const (
	DayTotalsFromESPN DayTotalsFrom = "espn"

	DayTotalsFromWeek DayTotalsFrom = "week"
)

// Leader: Who is ahead.
type Leader string

const (
	LeaderYou Leader = "you"

	LeaderOpp Leader = "opp"

	LeaderTie Leader = "tie"
)

// FreeAgentDay: A free agent's day at a glance: a game that lands in an open spot, one that benches
// somebody, one too soon to count, or none.
type FreeAgentDay string

const (
	FreeAgentDayNone FreeAgentDay = "none"

	FreeAgentDayPast FreeAgentDay = "past"

	FreeAgentDayOpen FreeAgentDay = "open"

	FreeAgentDayBusy FreeAgentDay = "busy"
)

// MacroName: A macro, without its `@`.
type MacroName string

const (
	// The top free agents, by what each adds to the week.
	MacroNameFa MacroName = "fa"

	// The cheapest player to give up that can be dropped now.
	MacroNameWorst MacroName = "worst"

	// Your players ruled out on the day.
	MacroNameOut MacroName = "out"

	// Your starters with no game on the day.
	MacroNameIdle MacroName = "idle"

	// Your bench players with a game on the day, none of them ruled out.
	MacroNameBench MacroName = "bench"

	// The opponent's roster.
	MacroNameOpp MacroName = "opp"
)

// WaiverStatus: Only those on waivers, or only those free to add now.
type WaiverStatus string

const (
	WaiverStatusWaivers WaiverStatus = "waivers"

	WaiverStatusFree WaiverStatus = "free"
)

// NightGameState: Where a game stands.
type NightGameState string

const (
	NightGameStatePre NightGameState = "pre"

	NightGameStateLive NightGameState = "live"

	NightGameStateFinal NightGameState = "final"
)

// Refreshed: What one refresh did.
//
// It is passed on unread. Its outcome says which message it is: RefreshedMorning ("morning"),
// RefreshedRerun ("rerun"), RefreshedUnchanged ("unchanged"), RefreshedReplaced ("replaced"),
// RefreshedNoSnapshot ("no_snapshot").
type Refreshed = json.RawMessage

// DeskAct: One press on the desk.
//
// It is passed on unread. Its do says which message it is: DeskActMove ("move"), DeskActUnmove
// ("unmove"), DeskActClear ("clear"), DeskActRow ("row"), DeskActUnrow ("unrow"), DeskActRows
// ("rows"), DeskActAutoslot ("autoslot"), DeskActDrop ("drop"), DeskActUndrop ("undrop"), DeskActAdd
// ("add"), DeskActSent ("sent"), DeskActReset ("reset").
type DeskAct = json.RawMessage

// PoolAsk: What to weigh the free agents for.
//
// It is passed on unread. Its ask says which message it is: PoolAskWeek ("week"), PoolAskDay ("day"),
// PoolAskDrops ("drops"), PoolAskReplace ("replace").
type PoolAsk = json.RawMessage

// ReadAsk: What to read.
//
// It is passed on unread. Its what says which message it is: ReadAskPickups ("pickups"),
// ReadAskMatchup ("matchup"), ReadAskFreeAgents ("free_agents"), ReadAskRoster ("roster"),
// ReadAskGames ("games").
type ReadAsk = json.RawMessage

// TerminalRead: What was read, under the ask's own word.
//
// It is passed on unread. Its what says which message it is: TerminalReadMatchup ("matchup"),
// TerminalReadFreeAgents ("free_agents"), TerminalReadRoster ("roster"), TerminalReadGames ("games"),
// TerminalReadPickups ("pickups").
type TerminalRead = json.RawMessage

// WriteOp: A write, its players by ESPN id.
//
// It is passed on unread. Its kind says which message it is: WriteOpSwap ("swap"), WriteOpStart
// ("start"), WriteOpBench ("bench"), WriteOpDrop ("drop"), WriteOpAdd ("add"), WriteOpIr ("ir"),
// WriteOpAuto ("auto"), WriteOpCancel ("cancel"), WriteOpSet ("set").
type WriteOp = json.RawMessage

// PlannedWrite: The write that makes a plan, as the backend's write paths take it.
//
// It is passed on unread. Its kind says which message it is: PlannedWriteLineup ("lineup"),
// PlannedWriteLineups ("lineups"), PlannedWriteTransact ("transact"), PlannedWriteSchedule
// ("schedule"), PlannedWriteCancel ("cancel").
type PlannedWrite = json.RawMessage

// PlanRequest: Several streamed roster spots to plan together over the days left. Mappings travel as
// lists of pairs, because their order sets the order of the model's rows.
type PlanRequest struct {
	// Each spot's player now.
	Holders []PlanStreamer `json:"holders"`

	// The free agents who could take one.
	Candidates []PlanStreamer `json:"candidates"`

	// The rest of the roster on each day.
	RestByDay [][]RestPlayer `json:"rest_by_day"`

	// The sport whose slots these are; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// Each lineup slot and how many the league has.
	SlotCounts [][2]int `json:"slot_counts"`

	// The adds left; None: no limit.
	Adds *int `json:"adds,omitzero"`

	// How many more starts the league's limit has room for when the first day begins (`stream_limit`);
	// None: no limit.
	StartsLeft *float64 `json:"starts_left,omitzero"`

	// The adds each day allows; None: no limit.
	DayLimits []*int `json:"day_limits,omitzero"`

	// Days before a player the plan drops can hold a spot again. Left out, it reads as 2.
	ReholdAfter *int `json:"rehold_after,omitzero"`

	// For each position with a limit, the players the spots may hold at it on each day.
	PositionRoom []json.RawMessage `json:"position_room,omitzero"`

	// Seconds before a plan is returned as found. Left out, it reads as 10.0.
	TimeLimit *float64 `json:"time_limit,omitzero"`
}

// PlanStreamer: A player who could hold a spot.
type PlanStreamer struct {
	PlayerID int `json:"player_id"`

	// What he is worth on each day if he plays: 0 with no game, or out.
	Values []float64 `json:"values"`

	// The active slots he may fill.
	Eligible []int `json:"eligible"`

	// The first day he can take a spot (waivers clearing); 0 for a spot's player now.
	AvailableFrom int `json:"available_from"`

	// His default position, for the position limits.
	Position *int `json:"position,omitzero"`

	// The days he may not be added. Left out, it reads as [].
	NoAdd []int `json:"no_add,omitzero"`

	// The days he may not leave his spot; a free agent's are ignored. Left out, it reads as [].
	Kept []int `json:"kept,omitzero"`

	// The chance that he starts on each day, for a pitcher in a league that limits starts
	// (`starts_left`); none without. Left out, it reads as [].
	Starts []float64 `json:"starts,omitzero"`
}

// RestPlayer: A player in the rest of the roster on one day.
type RestPlayer struct {
	PlayerID int `json:"player_id"`

	Value float64 `json:"value"`

	Eligible []int `json:"eligible"`

	// The chance that he starts that day, as a spot's player has it (`PlanStreamer`).
	Starts float64 `json:"starts"`
}

// StreamPlan: Who should hold each streamed spot on each day.
type StreamPlan struct {
	// Each spot's player now.
	HolderIds []int `json:"holder_ids"`

	// `spots[k][d]`: who holds spot k on day d.
	Spots [][]int `json:"spots"`

	// Per spot, its players as runs in day order.
	Stretches [][]PlanStretch `json:"stretches"`

	// What the spots' players add to each day's best lineup.
	DayValues []float64 `json:"day_values"`

	// Their sum.
	Value float64 `json:"value"`

	// The same with the spots' players now kept every day.
	HoldValue float64 `json:"hold_value"`

	Adds int `json:"adds"`

	// In day order.
	Switches []PlanSwitch `json:"switches"`

	// Proven best; false is the best found in the time limit.
	Optimal bool `json:"optimal"`

	// `marginals[k][d]`: the stretches' values, day by day.
	Marginals [][]float64 `json:"marginals"`

	// Per spot, what its player now would add if kept every day, the other spots as planned.
	HoldValues []float64 `json:"hold_values"`

	// The free agents who could add to a day in a spot, by id.
	Considered []int `json:"considered"`
}

// PlanStretch: One player holding a spot, from day `start` up to `end` (not included).
type PlanStretch struct {
	PlayerID int `json:"player_id"`

	Start int `json:"start"`

	End int `json:"end"`

	// What he adds to each day's best lineup with the other spots' players in it, summed. Two spots
	// competing for one seat can each be worth less than their players are together.
	Value float64 `json:"value"`
}

// PlanSwitch: A spot changing hands: `drop_id` out, `add_id` in, from `day` on.
type PlanSwitch struct {
	Day int `json:"day"`

	Spot int `json:"spot"`

	DropID int `json:"drop_id"`

	AddID int `json:"add_id"`
}

// LeagueRequest: One league, as the backend read it.
type LeagueRequest struct {
	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// The lineup day we are in (ESPN's, from 3 AM Eastern; in football the Tuesday the week opened on):
	// the first day projected. (YYYY-MM-DD)
	Today string `json:"today"`

	// The league's points per stat, by the sport's stat keys (basketball's are the engine's, and `min`,
	// `dd` and `td`).
	Weights map[string]float64 `json:"weights"`

	// Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out,
	// it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`

	// Every week of the season calendar.
	Weeks []WeekSpan `json:"weeks"`

	// Matchup period -> the calendar weeks it is played over (a two-week playoff round is two). Left out,
	// it reads as {}.
	Periods map[int][]int `json:"periods,omitzero"`

	CurrentMatchup int `json:"current_matchup"`

	RegularSeasonMatchups int `json:"regular_season_matchups"`

	PlayoffTeams int `json:"playoff_teams"`

	// The survivors of each playoff round are paired again by seed.
	Reseed bool `json:"reseed"`

	// The league team that is the user's; None when the backend could not tell.
	Mine *int `json:"mine,omitzero"`

	// ESPN slot name -> count, bench and IR included.
	RosterSlots map[string]int `json:"roster_slots"`

	// Each NBA team whose game today has started -> the share of it still to play (1 at the tip, 0 once
	// final). None: the current matchup's score is ESPN's settled one, and today counts whole.
	TodayLeft map[string]float64 `json:"today_left,omitzero"`

	// Left out, it reads as [].
	Standings []Standing `json:"standings,omitzero"`

	// Left out, it reads as [].
	Schedule []Pairing `json:"schedule,omitzero"`

	Rosters []RosterIn `json:"rosters"`

	// The free agents read (values and moves price them too). Left out, it reads as [].
	FreeAgents []PlayerIn `json:"free_agents,omitzero"`

	// The seed of the season's runs: the same league on the same day plays the same runs.
	Seed int `json:"seed"`

	// Left out, it reads as 10000.
	Runs *int `json:"runs,omitzero"`
}

// WeekSpan: One week of the season calendar: its number, first day and length in lineup days
// (basketball's All-Star week is longer; a football week is one, its Tuesday). Which teams play each
// day comes from the model's schedule, not the calendar.
type WeekSpan struct {
	Number int `json:"number"`

	// (YYYY-MM-DD)
	Start string `json:"start"`

	Days int `json:"days"`
}

// Standing: A team's record before the current matchup, as ESPN reports it.
type Standing struct {
	LeagueTeamID int `json:"league_team_id"`

	TeamName string `json:"team_name"`

	Rank int `json:"rank"`

	Wins int `json:"wins"`

	Losses int `json:"losses"`

	Ties int `json:"ties"`

	PointsFor float64 `json:"points_for"`

	PointsAgainst float64 `json:"points_against"`
}

// Pairing: One matchup of the league's schedule: its teams and, once scored, their scores. The current
// matchup carries the live score (ESPN's settled score plus tonight's so far) when the backend could
// read it, else the settled score.
type Pairing struct {
	Matchup int `json:"matchup"`

	Home int `json:"home"`

	// None: a bye.
	Away *int `json:"away,omitzero"`

	HomeScore *float64 `json:"home_score,omitzero"`

	AwayScore *float64 `json:"away_score,omitzero"`

	// `home`, `away` or `tie`, once final.
	Winner *string `json:"winner,omitzero"`
}

// RosterIn: One team's roster.
type RosterIn struct {
	LeagueTeamID int `json:"league_team_id"`

	TeamName string `json:"team_name"`

	Players []PlayerIn `json:"players"`
}

// PlayerIn: One player on a roster or among the free agents.
type PlayerIn struct {
	Name string `json:"name"`

	ESPNID *int `json:"espn_id,omitzero"`

	// NBA id: how the engine knows him.
	PlayerID *int `json:"player_id,omitzero"`

	// His NBA team's tricode as ESPN lists it; the engine's own team wins where it has one.
	Team *string `json:"team,omitzero"`

	// The ESPN lineup slots he can start in, by name. Left out, it reads as [].
	Slots []string `json:"slots,omitzero"`

	// The ESPN lineup slot he is in now; None when not known (a free agent).
	Slot *string `json:"slot,omitzero"`

	Fallback *Fallback `json:"fallback,omitzero"`
}

// Fallback: What the backend values a player at when the engine has no projection of him: his
// stored-stats points per game under the league's scoring, and his chance per game (0 when ESPN lists
// him OUT or he hasn't played this season, else 1).
type Fallback struct {
	Value float64 `json:"value"`

	Chance float64 `json:"chance"`

	// He hasn't played this season, so he plays no games until he does.
	Unplayed bool `json:"unplayed"`
}

// LeagueProjection: A league projected: every roster's weeks ahead, the benchmarks, the matchups and
// the odds.
type LeagueProjection struct {
	CurrentMatchup int `json:"current_matchup"`

	RegularSeasonMatchups int `json:"regular_season_matchups"`

	PlayoffMatchups []int `json:"playoff_matchups"`

	// The calendar weeks the playoffs are played over.
	PlayoffWeeks []int `json:"playoff_weeks"`

	// Weeks with games the NBA hasn't set yet.
	IncompleteWeeks []int `json:"incomplete_weeks"`

	// The median roster's points in a whole week.
	TypicalWeek float64 `json:"typical_week"`

	// The seasons played out for the odds; 0 once the playoffs are on.
	Simulations int `json:"simulations"`

	InPlayoffs bool `json:"in_playoffs"`

	Benchmarks Benchmarks `json:"benchmarks"`

	// Best place in the standings first.
	Teams []TeamProjection `json:"teams"`

	Matchups []MatchupProjection `json:"matchups"`

	// The engine state it was priced from.
	Engine EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// Benchmarks: An average week still to come, across the league.
type Benchmarks struct {
	RegularSeason Benchmark `json:"regular_season"`

	Playoffs Benchmark `json:"playoffs"`
}

// Benchmark: One measure across the league, and where your team stands in it. Null where there is
// nothing to measure.
type Benchmark struct {
	You *float64 `json:"you"`

	// 1 is best.
	Rank *int `json:"rank"`

	Median *float64 `json:"median"`

	// The 25th percentile.
	Low *float64 `json:"low"`

	// The 75th percentile.
	High *float64 `json:"high"`

	// The playoff line: the last playoff place's value.
	Line *float64 `json:"line"`

	Best *float64 `json:"best"`

	Worst *float64 `json:"worst"`

	Average *float64 `json:"average"`

	// The teams measured.
	Teams int `json:"teams"`
}

// TeamProjection: A roster's weeks ahead and its odds. The odds are null once the playoffs are on.
type TeamProjection struct {
	LeagueTeamID int `json:"league_team_id"`

	TeamName string `json:"team_name"`

	Mine bool `json:"mine"`

	// Its place in the league's standings.
	Standing *int `json:"standing"`

	Wins int `json:"wins"`

	Losses int `json:"losses"`

	Ties int `json:"ties"`

	PointsFor *float64 `json:"points_for"`

	PointsAgainst *float64 `json:"points_against"`

	// Its average whole week still to come in the regular season.
	RegularSeasonWeek *float64 `json:"regular_season_week"`

	RegularSeasonRank *int `json:"regular_season_rank"`

	// Its average week in the playoffs.
	PlayoffWeek *float64 `json:"playoff_week"`

	PlayoffRank *int `json:"playoff_rank"`

	ProjectedWins *float64 `json:"projected_wins"`

	PlayoffOdds *float64 `json:"playoff_odds"`

	TitleOdds *float64 `json:"title_odds"`

	// Its chance of each playoff seed, the first seed first.
	SeedOdds []float64 `json:"seed_odds"`

	PlayersProjected int `json:"players_projected"`

	// The names of the players the engine carries no projection for.
	PlayersUnprojected []string `json:"players_unprojected"`
}

// MatchupProjection: One matchup of the season: the league's scores once it is final, its projections
// until then.
type MatchupProjection struct {
	Matchup int `json:"matchup"`

	// The calendar weeks it is played over.
	Weeks []int `json:"weeks"`

	// (YYYY-MM-DD)
	Start *string `json:"start"`

	// (YYYY-MM-DD)
	End *string `json:"end"`

	Status MatchupStatus `json:"status"`

	Playoffs bool `json:"playoffs"`

	// Whether one of its weeks has games the NBA hasn't set yet.
	ScheduleIncomplete bool `json:"schedule_incomplete"`

	You *float64 `json:"you"`

	// 1 is best.
	Rank *int `json:"rank"`

	Median *float64 `json:"median"`

	// The 25th percentile.
	Low *float64 `json:"low"`

	// The 75th percentile.
	High *float64 `json:"high"`

	// The playoff line: the last playoff place's value.
	Line *float64 `json:"line"`

	Best *float64 `json:"best"`

	Worst *float64 `json:"worst"`

	Average *float64 `json:"average"`

	// The teams measured.
	Teams int `json:"teams"`

	// Your opponent's name; null when it isn't known yet.
	Opponent *string `json:"opponent"`

	OpponentLeagueTeamID *int `json:"opponent_league_team_id"`

	OpponentScore *float64 `json:"opponent_score"`

	// Null until it is final.
	Result *MatchupResult `json:"result"`

	// Your chance to win; null once it is final.
	WinChance *float64 `json:"win_chance"`

	// What every roster has or is heading for, in the rosters' order: what the benchmark is of.
	Scores []TeamScore `json:"scores"`
}

// TeamScore: A roster's points in one matchup.
type TeamScore struct {
	LeagueTeamID int `json:"league_team_id"`

	// Its score once it is final; before that, what it has and what the rest is expected to add.
	Score float64 `json:"score"`

	// What of that it has already.
	SoFar float64 `json:"so_far"`
}

// EngineState: The engine state an answer was priced from.
type EngineState struct {
	Version int `json:"version"`

	// The fantasy day it prices from. (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// When it was built, in UTC.
	BuiltAt string `json:"built_at"`

	// The stored snapshot it sat beside.
	StoredRun *string `json:"stored_run"`
}

// ValuesRequest: Every player in a league priced over a window.
type ValuesRequest struct {
	League LeagueRequest `json:"league"`

	// Left out, it reads as {"key": null, "first": null, "last": null}.
	Window *WindowIn `json:"window,omitzero"`
}

// WindowIn: A window: a preset (`this_week`, `next_4`, `to_playoffs`, `playoffs`, `rest_of_season`),
// or its first and last matchup, which win over the preset.
type WindowIn struct {
	Key *string `json:"key,omitzero"`

	First *int `json:"first,omitzero"`

	Last *int `json:"last,omitzero"`
}

// LeagueValues: Every player in the league priced over a window and the rest of the season.
type LeagueValues struct {
	Window PricedWindow `json:"window"`

	// The league's last matchup, playoffs included.
	FinalMatchup int `json:"final_matchup"`

	// The last day of the fantasy season. (YYYY-MM-DD)
	SeasonEnd *string `json:"season_end"`

	// A list per roster, in the request's order, a price per player.
	Rostered [][]PlayerPrice `json:"rostered"`

	// In the request's order.
	FreeAgents []PlayerPrice `json:"free_agents"`

	// How many starters the league seats.
	Starters int `json:"starters"`

	// Where your team's points come from, against every roster's. Empty when none of the rosters is
	// yours, or yours has nobody on it.
	Tracks []PointsTrack `json:"tracks"`

	// Null when none of your starters' tiers holds a player of yours.
	Edge *StartersEdge `json:"edge"`

	// Best players first.
	Tiers []Tier `json:"tiers"`

	// The same by what each player adds to his own roster's lineup (`started`): one roster's come to what
	// its lineup scores, so what is ahead or behind here is of the teams' points.
	LineupTiers []Tier `json:"lineup_tiers"`

	// The engine state it was priced from.
	Engine EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// PricedWindow: The window that was priced, as the league's calendar has it.
type PricedWindow struct {
	// The preset that was asked for, if one was.
	Key *string `json:"key"`

	FirstMatchup int `json:"first_matchup"`

	LastMatchup int `json:"last_matchup"`

	// Its calendar weeks.
	Weeks []int `json:"weeks"`

	// Its first day from today on. (YYYY-MM-DD)
	Start *string `json:"start"`

	// (YYYY-MM-DD)
	End *string `json:"end"`

	Days int `json:"days"`

	// Whether it reaches into the playoffs.
	Playoffs bool `json:"playoffs"`

	ScheduleIncomplete bool `json:"schedule_incomplete"`

	// Its weeks with games the NBA hasn't set yet.
	IncompleteWeeks []int `json:"incomplete_weeks"`
}

// PlayerPrice: One player priced over the window and the rest of the season.
type PlayerPrice struct {
	PerGame float64 `json:"per_game"`

	TeamGames int `json:"team_games"`

	Games float64 `json:"games"`

	Value float64 `json:"value"`

	SeasonGames float64 `json:"season_games"`

	SeasonValue float64 `json:"season_value"`

	// In his own roster's lineup; None for a free agent.
	Started *float64 `json:"started"`

	WindowRank int `json:"window_rank"`

	SeasonRank int `json:"season_rank"`

	Projected bool `json:"projected"`

	Unplayed bool `json:"unplayed"`

	// His NBA team, as priced (the engine's where it has one).
	Team *string `json:"team"`
}

// PointsTrack: One place a team's points come from: your team's number among every roster's.
type PointsTrack struct {
	// `lineup`, `guards`, `forwards`, `centers`, `position`, `bench`, `depth` or `missed`.
	ID string `json:"id"`

	// The position a `position` track is about ("QB"), left out of every other one.
	Position *string `json:"position,omitzero"`

	// More is better; false for the bench and missed games, where fewer is.
	Higher bool `json:"higher"`

	You float64 `json:"you"`

	Median float64 `json:"median"`

	// The playoff line: the Nth best, N the league's playoff spots.
	Line float64 `json:"line"`

	Best float64 `json:"best"`

	Worst float64 `json:"worst"`

	// 1 = best; teams level with each other share the better rank.
	Rank int `json:"rank"`

	Teams int `json:"teams"`
}

// StartersEdge: Your starters' tiers against the league's average, added up.
type StartersEdge struct {
	// Your Nth best less the league's average Nth best, over the tiers.
	Total float64 `json:"total"`

	// Tiers where you beat the average, of `tiers`.
	Ahead int `json:"ahead"`

	// Your starters' tiers.
	Tiers int `json:"tiers"`

	// The tier you lead the league by most, when you lead at any.
	Best *int `json:"best"`

	// The tier you trail the league by most, when you trail at any.
	Worst *int `json:"worst"`
}

// Tier: The league's Nth-best players: every roster's Nth-best window value, and yours among them.
type Tier struct {
	// N, from 1.
	Tier int `json:"tier"`

	// Null when your roster has no Nth player.
	You *float64 `json:"you"`

	Rank *int `json:"rank"`

	Average float64 `json:"average"`

	// Yours less the league's average, as both are shown.
	VsAverage *float64 `json:"vs_average"`

	Median float64 `json:"median"`

	Best float64 `json:"best"`

	Worst float64 `json:"worst"`

	// The rosters with an Nth player.
	Teams int `json:"teams"`
}

// MoveRequest: A move to test against a league.
type MoveRequest struct {
	League LeagueRequest `json:"league"`

	Move MoveIn `json:"move"`
}

// MoveIn: A move named by ESPN ids. `partner` is the league team on the other side of a trade.
type MoveIn struct {
	// Left out, it reads as [].
	Give []int `json:"give,omitzero"`

	// Left out, it reads as [].
	Get []int `json:"get,omitzero"`

	// Left out, it reads as [].
	Add []int `json:"add,omitzero"`

	// Left out, it reads as [].
	Drop []int `json:"drop,omitzero"`

	Partner *int `json:"partner,omitzero"`

	// The day it counts from; tomorrow when not given. (YYYY-MM-DD)
	FromDay *string `json:"from_day,omitzero"`
}

// MoveTest: A move tested: the league with and without it, for both teams it touches.
type MoveTest struct {
	// The day the move counts from. (YYYY-MM-DD)
	FromDay string `json:"from_day"`

	Move AppliedMove `json:"move"`

	You MovedTeam `json:"you"`

	// The other side of a trade.
	Partner *MovedTeam `json:"partner"`

	// Your matchups still to be decided.
	Matchups []MovedMatchup `json:"matchups"`

	// The seasons played out for the odds; 0 once the playoffs are on.
	Simulations int `json:"simulations"`

	InPlayoffs bool `json:"in_playoffs"`

	// Weeks with games the NBA hasn't set yet.
	IncompleteWeeks []int `json:"incomplete_weeks"`

	// The engine state it was priced from.
	Engine EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// AppliedMove: The move as it was tested, with what the partner had to do to fit it.
type AppliedMove struct {
	PartnerLeagueTeamID *int `json:"partner_league_team_id"`

	PartnerName *string `json:"partner_name"`

	Give []MovePlayer `json:"give"`

	Get []MovePlayer `json:"get"`

	Add []MovePlayer `json:"add"`

	Drop []MovePlayer `json:"drop"`

	// Whom the partner drops to fit the trade.
	PartnerDrops []MovePlayer `json:"partner_drops"`

	// Whom the partner picks up into a spot the trade opened.
	PartnerAdds []MovePlayer `json:"partner_adds"`

	// Roster spots the move leaves you.
	OpenSpots int `json:"open_spots"`
}

// MovePlayer: A player in a move.
type MovePlayer struct {
	Name string `json:"name"`

	ESPNID *int `json:"espn_id"`

	// His NBA id.
	PlayerID *int `json:"player_id"`

	NBATeam *string `json:"nba_team"`

	Positions []string `json:"positions"`

	// The ESPN lineup slot he is in; null for a free agent.
	Slot *string `json:"slot"`

	PerGame float64 `json:"per_game"`

	// His worth over the rest of the fantasy season; null without an ESPN id.
	SeasonValue *float64 `json:"season_value"`

	// His worth over the window searched; null in a move test, which has no window.
	WindowValue *float64 `json:"window_value"`

	// Whether the engine projects him.
	Projected bool `json:"projected"`
}

// MovedTeam: A team before and after a move.
type MovedTeam struct {
	LeagueTeamID int `json:"league_team_id"`

	TeamName string `json:"team_name"`

	Before Outlook `json:"before"`

	After Outlook `json:"after"`

	Change OutlookChange `json:"change"`
}

// Outlook: A team's average weeks still to come and its odds.
type Outlook struct {
	RegularSeasonWeek *float64 `json:"regular_season_week"`

	RegularSeasonRank *int `json:"regular_season_rank"`

	PlayoffWeek *float64 `json:"playoff_week"`

	PlayoffRank *int `json:"playoff_rank"`

	ProjectedWins *float64 `json:"projected_wins"`

	PlayoffOdds *float64 `json:"playoff_odds"`

	TitleOdds *float64 `json:"title_odds"`
}

// OutlookChange: An outlook after a move less the one before it; null where either is. A rank that
// falls is an improvement.
type OutlookChange struct {
	RegularSeasonWeek *float64 `json:"regular_season_week"`

	RegularSeasonRank *int `json:"regular_season_rank"`

	PlayoffWeek *float64 `json:"playoff_week"`

	PlayoffRank *int `json:"playoff_rank"`

	ProjectedWins *float64 `json:"projected_wins"`

	PlayoffOdds *float64 `json:"playoff_odds"`

	TitleOdds *float64 `json:"title_odds"`
}

// MovedMatchup: One of your matchups before and after a move.
type MovedMatchup struct {
	Matchup int `json:"matchup"`

	Status MatchupStatus `json:"status"`

	Playoffs bool `json:"playoffs"`

	// The calendar weeks it is played over.
	Weeks []int `json:"weeks"`

	// (YYYY-MM-DD)
	Start *string `json:"start"`

	// (YYYY-MM-DD)
	End *string `json:"end"`

	// Whether one of its weeks has games the NBA hasn't set yet.
	ScheduleIncomplete bool `json:"schedule_incomplete"`

	// Your opponent's name; null when it isn't known yet.
	Opponent *string `json:"opponent"`

	OpponentLeagueTeamID *int `json:"opponent_league_team_id"`

	Before MatchupOutlook `json:"before"`

	After MatchupOutlook `json:"after"`
}

// MatchupOutlook: How a matchup looks for you.
type MatchupOutlook struct {
	// Your projected score.
	You *float64 `json:"you"`

	// Its rank in the league; 1 is best.
	Rank *int `json:"rank"`

	OpponentScore *float64 `json:"opponent_score"`

	WinChance *float64 `json:"win_chance"`

	// The projected score of the team you trade with, whoever it plays; null without a trade.
	Partner *float64 `json:"partner"`
}

// LineAsk: The streaming line over a window of a league.
type LineAsk struct {
	League LeagueRequest `json:"league"`

	Line LineIn `json:"line"`
}

// LineIn: What the line needs beside the league: `players` are your roster's, in the request's order,
// and `free_agents` the request's free agents, in its order.
type LineIn struct {
	Matchups []LineMatchupIn `json:"matchups"`

	// (ESPN slot id, count) in the league's own order, which sets the order of the model's rows.
	SlotCounts [][2]int `json:"slot_counts"`

	// Left out, it reads as 2.
	ReholdAfter *int `json:"rehold_after,omitzero"`

	MaxLanes *int `json:"max_lanes,omitzero"`

	Players []LinePlayerIn `json:"players"`

	FreeAgents []LineFreeAgentIn `json:"free_agents,omitzero"`
}

// LineMatchupIn: One matchup of the window: its days (consecutive, ascending) and the adds its lanes
// may use (None: no limit).
type LineMatchupIn struct {
	Days []string `json:"days"`

	Adds *int `json:"adds,omitzero"`
}

// LinePlayerIn: One of your players, as the line needs him beside the league request's row: the active
// slots he may fill (ESPN ids), and whether he is locked or on IR.
type LinePlayerIn struct {
	ESPNID int `json:"espn_id"`

	Eligible []int `json:"eligible"`

	Protected bool `json:"protected"`

	OnIr bool `json:"on_ir"`
}

// LineFreeAgentIn: A free agent a lane could take: his slots, and the first day he can hold a spot
// when waivers hold him.
type LineFreeAgentIn struct {
	ESPNID int `json:"espn_id"`

	Eligible []int `json:"eligible"`

	// (YYYY-MM-DD)
	AvailableOn *string `json:"available_on,omitzero"`
}

// LeagueLine: The streaming line of a window's matchups.
type LeagueLine struct {
	Matchups []MatchupLine `json:"matchups"`

	// The plans it took.
	Solves int `json:"solves"`

	// Your players, in the roster's order.
	Players []ShownPlayer `json:"players"`

	// The engine state it was priced from.
	Engine EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// MatchupLine: One matchup's streaming line: the points a game a pickup is worth to your lineup.
type MatchupLine struct {
	// The days planned.
	Days int `json:"days"`

	// The adds the lanes could use; None: no limit.
	Adds *int `json:"adds"`

	// The team's total with no lanes.
	Base float64 `json:"base"`

	// One per lane count tried, from 1.
	Lanes []LineLane `json:"lanes"`

	// The lanes worth running.
	WorthRunning int `json:"worth_running"`

	// The pickups' points per game; None with no adds, or nobody picked up.
	Line *float64 `json:"line"`

	// The bottom of the band; None: no pickup left there.
	LineLow *float64 `json:"line_low"`

	// The pickups' expected games behind `line`.
	Games float64 `json:"games"`

	// The same for `line_low`.
	LowGames float64 `json:"low_games"`

	// Your players whose spots the plan streams.
	Streamed []int `json:"streamed"`

	// Each player of yours and what he adds to your lineup over the rest of the roster.
	Worth []json.RawMessage `json:"worth"`
}

// LineLane: The kth lane: who holds it now, what the plan with k lanes totals and what the kth adds to
// it.
type LineLane struct {
	Lane int `json:"lane"`

	Holder int `json:"holder"`

	Total float64 `json:"total"`

	Gain float64 `json:"gain"`

	// The adds the plan with k lanes makes.
	Adds int `json:"adds"`

	Optimal bool `json:"optimal"`
}

// ShownPlayer: One of your players as the line's answer shows him.
type ShownPlayer struct {
	ESPNID *int `json:"espn_id"`

	// His NBA id.
	PlayerID *int `json:"player_id"`

	NBATeam *string `json:"nba_team"`

	PerGame float64 `json:"per_game"`

	// Whether the engine projects him.
	Projected bool `json:"projected"`
}

// TradesRequest: A search for the trades both sides gain from.
type TradesRequest struct {
	League LeagueRequest `json:"league"`

	// Left out, it reads as {"key": null, "first": null, "last": null}.
	Window *WindowIn `json:"window,omitzero"`

	Search *SearchIn `json:"search,omitzero"`
}

// SearchIn: The search: your protected players by ESPN id (never offered or dropped), one partner to
// search alone, the day the trade counts from, how many to keep and value in full. Left out of the
// body, it is the same as `{}`.
type SearchIn struct {
	// Left out, it reads as [].
	Protected []int `json:"protected,omitzero"`

	Partner *int `json:"partner,omitzero"`

	// (YYYY-MM-DD)
	FromDay *string `json:"from_day,omitzero"`

	// Left out, it reads as 20.
	Kept *int `json:"kept,omitzero"`

	// Left out, it reads as 400.
	Valued *int `json:"valued,omitzero"`
}

// FoundTrades: The trades both sides gain from over a window, best for you first, and each side's own
// pickups.
type FoundTrades struct {
	// The day a trade counts from. (YYYY-MM-DD)
	FromDay string `json:"from_day"`

	// The window's first and last day from then on. (YYYY-MM-DD)
	Start *string `json:"start"`

	// (YYYY-MM-DD)
	End *string `json:"end"`

	Days int `json:"days"`

	Trades []FoundTrade `json:"trades"`

	// The pickups that gain you the most without a trade.
	FreeAgentMoves []FreeAgentMove `json:"free_agent_moves"`

	// The same for the teams searched.
	PartnerFreeAgentMoves []PartnerFreeAgentMove `json:"partner_free_agent_moves"`

	// Trades looked at, those of them valued in full, and those both sides gain from.
	Tried int `json:"tried"`

	Valued int `json:"valued"`

	BothGain int `json:"both_gain"`

	// Whether every trade worth valuing was valued.
	Complete bool `json:"complete"`

	LineupsValued int `json:"lineups_valued"`

	// The engine state it was priced from.
	Engine EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// FoundTrade: A trade both sides gain from. The gains are points over the window, and a week of it.
type FoundTrade struct {
	// The players each side gives, such as `2-for-1`.
	Kind string `json:"kind"`

	PartnerLeagueTeamID int `json:"partner_league_team_id"`

	PartnerName string `json:"partner_name"`

	Give []MovePlayer `json:"give"`

	Get []MovePlayer `json:"get"`

	// Whom you pick up into a spot the trade opens, and drop to fit it.
	Add []MovePlayer `json:"add"`

	Drop []MovePlayer `json:"drop"`

	// The same for the partner.
	PartnerAdds []MovePlayer `json:"partner_adds"`

	PartnerDrops []MovePlayer `json:"partner_drops"`

	YouGain float64 `json:"you_gain"`

	ThemGain float64 `json:"them_gain"`

	YouGainWeek float64 `json:"you_gain_week"`

	ThemGainWeek float64 `json:"them_gain_week"`
}

// FreeAgentMove: A pickup that gains a team points over the window.
type FreeAgentMove struct {
	Add MovePlayer `json:"add"`

	// Null when there is a spot open for him.
	Drop *MovePlayer `json:"drop"`

	Gain float64 `json:"gain"`

	GainWeek float64 `json:"gain_week"`
}

// PartnerFreeAgentMove: A pickup another team would gain from.
type PartnerFreeAgentMove struct {
	PartnerLeagueTeamID int `json:"partner_league_team_id"`

	PartnerName string `json:"partner_name"`

	Add MovePlayer `json:"add"`

	// Null when there is a spot open for him.
	Drop *MovePlayer `json:"drop"`

	Gain float64 `json:"gain"`

	GainWeek float64 `json:"gain_week"`
}

// DailyRequest: `POST /v1/boards/daily`: both standard boards, as the Draft lab would show them right
// now.
type DailyRequest struct {
	Season string `json:"season"`

	// The fantasy day (ESPN's, 3 AM ET). (YYYY-MM-DD)
	Today string `json:"today"`

	// Whether today is in the regular season: games are then counted from today on, and this season's
	// games fold into every line.
	InSeason bool `json:"in_season"`

	// The whole season, every week, in order.
	Calendar []CalendarWeek `json:"calendar"`

	Scoring StandardScoring `json:"scoring"`

	Projections []ProjectionIn `json:"projections"`

	SeasonRows []SeasonIn `json:"season_rows,omitzero"`

	// Where each player plays now (`nba.player_profiles`). Left out, it reads as {}.
	CurrentTeam map[int]*string `json:"current_team,omitzero"`

	// The freshest live projection (no older than two days); None prices the board on the blend.
	Live *LiveIn `json:"live,omitzero"`
}

// CalendarWeek: One fantasy week of the season calendar: its number, its first day, and the teams that
// play on each of its days (the All-Star week is two weeks long). In baseball a team with two games on
// a day is named twice.
type CalendarWeek struct {
	Number int `json:"number"`

	// (YYYY-MM-DD)
	Start string `json:"start"`

	Days [][]string `json:"days"`
}

// StandardScoring: The standard league's scoring, from cv-core's vocabulary (`scoring_vocab`).
type StandardScoring struct {
	// ESPN's default points weights, in cv-core's order: the points board, and the volume the category
	// board seeds its cohort on.
	Weights []json.RawMessage `json:"weights"`

	// The standard nine categories, each with the makes and attempts of a rate.
	Categories []Category `json:"categories"`

	// How many regular-season games one fantasy-playoff game counts as; snapped to the steps a drafter
	// can pick. None is the default.
	PlayoffWeight *float64 `json:"playoff_weight,omitzero"`
}

// Category: One of a league's categories as the request names it: a counting stat, or a rate with the
// makes and attempts it is made of.
type Category struct {
	Key string `json:"key"`

	// Left out, it reads as true.
	HigherIsBetter *bool `json:"higher_is_better,omitzero"`

	Numerator *string `json:"numerator,omitzero"`

	Denominator *string `json:"denominator,omitzero"`

	// What a rate is counted per: 27 for an ERA, which is the earned runs of 27 outs. 1 when it isn't
	// said.
	Per *float64 `json:"per,omitzero"`

	// A second rate that is added to it: slugging, where the first is on-base and the category OPS.
	Plus *Ratio `json:"plus,omitzero"`
}

// Ratio: One stat over another, `per` times.
type Ratio struct {
	Numerator string `json:"numerator"`

	Denominator string `json:"denominator"`

	Per *float64 `json:"per,omitzero"`
}

// ProjectionIn: One player's preseason projection (`nba.player_projections`, source `cv`).
type ProjectionIn struct {
	PlayerID int `json:"player_id"`

	// Per game, by canonical key.
	Line map[string]float64 `json:"line"`

	ProjectedGp *int `json:"projected_gp,omitzero"`

	DdRate *float64 `json:"dd_rate,omitzero"`

	TdRate *float64 `json:"td_rate,omitzero"`

	// The team of his last qualifying season (the board's stand-in where no profile says).
	Team *string `json:"team,omitzero"`
}

// SeasonIn: One player's season so far (his newest `nba.player_season_stats` row of the season).
type SeasonIn struct {
	PlayerID int `json:"player_id"`

	Gp int `json:"gp"`

	// Season totals, by canonical key.
	Totals map[string]float64 `json:"totals"`

	// Season fantasy points under the house weights (the stored `fpts`).
	Fpts float64 `json:"fpts"`

	Team *string `json:"team,omitzero"`
}

// LiveIn: The morning's live projection.
type LiveIn struct {
	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	Rows []LiveRowIn `json:"rows"`
}

// LiveRowIn: One player's row of the morning's live projection, as stored.
type LiveRowIn struct {
	PlayerID int `json:"player_id"`

	// The team the projection placed him on (`raw.team`).
	Team *string `json:"team,omitzero"`

	// His line in a game he plays, per game.
	Line map[string]float64 `json:"line"`

	// `raw.timeline`: `[first day, last day, games, chance, minutes, usage]` per run of his team's games.
	// Read leniently: an entry that can't be read is left out.
	Timeline json.RawMessage `json:"timeline,omitzero"`
}

// DailyAnswer: The standard league's two boards, points and nine categories, as of today.
type DailyAnswer struct {
	Season string `json:"season"`

	// The fantasy day games are counted from. (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	InSeason bool `json:"in_season"`

	Model string `json:"model"`

	// The morning of the live projection behind the board; None on the blend. (YYYY-MM-DD)
	LiveAsOf *string `json:"live_as_of"`

	PriorGames int `json:"prior_games"`

	LeagueSize int `json:"league_size"`

	Rounds int `json:"rounds"`

	PlayoffWeight float64 `json:"playoff_weight"`

	PlayoffWeeks []int `json:"playoff_weeks"`

	Counts PoolCounts `json:"counts"`

	// In points-board order.
	Players []BoardRow `json:"players"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// PoolCounts: How the pool was built.
type PoolCounts struct {
	Pool int `json:"pool"`

	Live int `json:"live"`

	Blended int `json:"blended"`

	SeasonOnly int `json:"season_only"`
}

// BoardRow: One player on both boards.
type BoardRow struct {
	PlayerID int `json:"player_id"`

	// live | projection | season: where his line came from.
	LineSource string `json:"line_source"`

	Team *string `json:"team"`

	// Games played this season; None before opening night.
	SeasonGp *int `json:"season_gp"`

	Points BoardPlace `json:"points"`

	Categories BoardPlace `json:"categories"`
}

// BoardPlace: One player's place on one board.
type BoardPlace struct {
	Rank int `json:"rank"`

	// The per-game number the board shows: fantasy points, or the 9-cat index.
	Value float64 `json:"value"`

	// What the rank is ordered by.
	Score float64 `json:"score"`

	// The games he is expected to play from here.
	Games float64 `json:"games"`
}

// StandardRequest: `POST /v1/boards/standard`: the editor's pool on both standard boards.
type StandardRequest struct {
	Calendar []CalendarWeek `json:"calendar"`

	Scoring StandardScoring `json:"scoring"`

	Players []StandardIn `json:"players"`
}

// StandardIn: One player as the projections editor holds him.
type StandardIn struct {
	PlayerID int `json:"player_id"`

	Line map[string]float64 `json:"line"`

	// Expected games; None is "nobody projects them" (valued at 65).
	Games *float64 `json:"games,omitzero"`

	Team *string `json:"team,omitzero"`

	DdRate *float64 `json:"dd_rate,omitzero"`

	TdRate *float64 `json:"td_rate,omitzero"`
}

// StandardAnswer: Where each player sent ranks in the standard league, on both boards.
type StandardAnswer struct {
	LeagueSize int `json:"league_size"`

	Rounds int `json:"rounds"`

	PlayoffWeight float64 `json:"playoff_weight"`

	PlayoffWeeks []int `json:"playoff_weeks"`

	// One per player sent, in the order sent.
	Players []StandardRank `json:"players"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// StandardRank: One projection's place in the standard league, both formats.
type StandardRank struct {
	PlayerID int `json:"player_id"`

	PointsRank int `json:"points_rank"`

	PointsValue float64 `json:"points_value"`

	PointsSeason float64 `json:"points_season"`

	CategoryRank int `json:"category_rank"`

	CategoryValue float64 `json:"category_value"`

	CategoryScore float64 `json:"category_score"`

	// Effective games in the standard league.
	Games float64 `json:"games"`
}

// LedgerRequest: Roster moves to score, and the box scores to score them from.
type LedgerRequest struct {
	Scoring LedgerScoring `json:"scoring"`

	// The last day with box scores (None before the first). (YYYY-MM-DD)
	StatsThrough *string `json:"stats_through,omitzero"`

	Games []LedgerGameIn `json:"games,omitzero"`

	Moves []LedgerMoveIn `json:"moves"`
}

// LedgerScoring: The league's scoring (`cv_core.league_scoring`): its points weights, and its
// categories when it plays categories.
type LedgerScoring struct {
	Format ScoringFormat `json:"format"`

	// The weights a points league scores, in the league's order, zeros and rate stats left out. Left out,
	// it reads as [].
	PointWeights []json.RawMessage `json:"point_weights,omitzero"`

	// Left out, it reads as [].
	Categories []Category `json:"categories,omitzero"`
}

// LedgerGameIn: One box score line of a player.
type LedgerGameIn struct {
	PlayerID int `json:"player_id"`

	// (YYYY-MM-DD)
	Date string `json:"date"`

	// The stat table's columns, by name; the double-double flags are made here.
	Line map[string]float64 `json:"line"`
}

// LedgerMoveIn: One move: the day it counted, the last day of that matchup, and its sides.
type LedgerMoveIn struct {
	// (YYYY-MM-DD)
	Day string `json:"day"`

	// (YYYY-MM-DD)
	MatchupEnd *string `json:"matchup_end,omitzero"`

	Add *LedgerAddIn `json:"add,omitzero"`

	Drop *LedgerDropIn `json:"drop,omitzero"`
}

// LedgerAddIn: The added player: his NBA id (None when it isn't known: no games) and the days he sat
// in an active slot on this team.
type LedgerAddIn struct {
	PlayerID *int `json:"player_id,omitzero"`

	// Left out, it reads as [].
	ActiveDays []string `json:"active_days,omitzero"`
}

// LedgerDropIn: The dropped player: his NBA id (None when it isn't known: no games).
type LedgerDropIn struct {
	PlayerID *int `json:"player_id,omitzero"`
}

// LedgerAnswer: What each move gained over its windows.
type LedgerAnswer struct {
	// One per move sent, in the order sent.
	Moves []LedgerWindows `json:"moves"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// LedgerWindows: A move's three windows.
type LedgerWindows struct {
	Day LedgerWindow `json:"day"`

	Matchup LedgerWindow `json:"matchup"`

	TwoWeeks LedgerWindow `json:"two_weeks"`
}

// LedgerWindow: One window's result.
type LedgerWindow struct {
	// (YYYY-MM-DD)
	Start string `json:"start"`

	// (YYYY-MM-DD)
	End string `json:"end"`

	Complete bool `json:"complete"`

	Add *LedgerSide `json:"add"`

	Drop *LedgerSide `json:"drop"`

	Net *float64 `json:"net,omitzero"`

	Edge *LedgerEdge `json:"edge,omitzero"`
}

// LedgerSide: One side of a window: its games and points (a points league) or category totals.
type LedgerSide struct {
	Games int `json:"games"`

	Points *float64 `json:"points,omitzero"`

	Totals map[string]float64 `json:"totals,omitzero"`

	CountedGames *int `json:"counted_games,omitzero"`

	CountedPoints *float64 `json:"counted_points,omitzero"`

	CountedTotals map[string]float64 `json:"counted_totals,omitzero"`
}

// LedgerEdge: The categories the add won, lost and tied against the drop.
type LedgerEdge struct {
	Won []string `json:"won"`

	Lost []string `json:"lost"`

	Tied []string `json:"tied"`
}

// DayRequest: One board and the plans asked of it.
type DayRequest struct {
	// The board's fantasy day. (YYYY-MM-DD)
	Day string `json:"day"`

	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// A points league's weights, by the sport's stat keys; none for a category league.
	Weights map[string]float64 `json:"weights,omitzero"`

	// Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out,
	// it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`

	// A category league's categories. With neither, every player keeps the backend's value.
	Categories []Category `json:"categories,omitzero"`

	Rules BoardRules `json:"rules"`

	// Slot id -> how many the league has.
	SlotCounts map[int]int `json:"slot_counts"`

	Players []DayPlayer `json:"players"`

	// Dime's pins for the day: locked for the fill. Left out, it reads as [].
	Pinned []int `json:"pinned,omitzero"`

	// Players Dime expects to miss the day: out for the fill. Left out, it reads as [].
	Sitting []int `json:"sitting,omitzero"`

	// Your limit on a stat in the day's matchup, in a league that has one: a pitching staff's starts.
	Limit *LimitAhead `json:"limit,omitzero"`

	Fill *FillAsk `json:"fill,omitzero"`

	Ir *IrAsk `json:"ir,omitzero"`

	Reaction *ReactionAsk `json:"reaction,omitzero"`
}

// BoardRules: The board's vocabulary, as cv-core spells it (`cv_core.espn_vocab`): the slot ids that
// score, the bench's and IR's, the slots nothing edits, and which status words are out, may go to IR,
// and are doubtful.
type BoardRules struct {
	Active []int `json:"active"`

	Bench int `json:"bench"`

	Ir int `json:"ir"`

	// Left out, it reads as [].
	Untouchable []int `json:"untouchable,omitzero"`

	Out []string `json:"out"`

	IrStatuses []string `json:"ir_statuses"`

	Doubtful []string `json:"doubtful"`
}

// DayPlayer: One player on the board, as ESPN has him.
type DayPlayer struct {
	// ESPN id: how the board and its moves name him.
	PlayerID int `json:"player_id"`

	// NBA id: how the engine knows him.
	NBAID *int `json:"nba_id,omitzero"`

	Name string `json:"name"`

	SlotID int `json:"slot_id"`

	// Left out, it reads as [].
	EligibleSlotIds []int `json:"eligible_slot_ids,omitzero"`

	HasGame bool `json:"has_game"`

	Locked bool `json:"locked"`

	// ESPN's `injured` flag: its IR rule.
	Injured bool `json:"injured"`

	// "vs LAL · 7:30 PM", the note on a start.
	GameNote *string `json:"game_note,omitzero"`

	// ESPN's status word.
	Status *string `json:"status,omitzero"`

	// Our verdict, where the backend put one on him.
	Verdict *StatusIn `json:"verdict,omitzero"`

	// The backend's value for him (the stored average, or the category value): his worth wherever the
	// engine doesn't price him.
	Value float64 `json:"value"`
}

// StatusIn: Our verdict as the planner's status word, and the one before it (out before doubtful is an
// upgrade).
type StatusIn struct {
	Status *string `json:"status,omitzero"`

	Previous *string `json:"previous,omitzero"`
}

// LimitAhead: Your side's limit in the matchup a day is in.
type LimitAhead struct {
	Limit StatLimit `json:"limit"`

	// The matchup's last day: what isn't used by then is lost. (YYYY-MM-DD)
	LastDay string `json:"last_day"`
}

// StatLimit: The most of a stat a side may use in a matchup, and what it has used.
type StatLimit struct {
	// The stat, as a player's line names it: a pitcher's starts.
	Stat string `json:"stat"`

	// The day that begins with this many used, or more, counts none of it.
	Most float64 `json:"most"`

	// Used on the days before today (before the board's day, on a day's board).
	Before float64 `json:"before"`

	// Used today so far: a start does once its game has begun.
	Today float64 `json:"today"`
}

// FillAsk: Ask for the day's best lineup.
type FillAsk struct {
	Statuses Statuses `json:"statuses"`

	// Plan on `ir_first`'s board (needs the `ir` ask).
	IrFirst bool `json:"ir_first"`
}

// IrAsk: Ask for the moves to and from IR.
type IrAsk struct {
	// Whose statuses say who plays today (one expected to play stays off IR). IR's own moves read ESPN's
	// statuses, since ESPN enforces them.
	Playing Statuses `json:"playing"`
}

// ReactionAsk: Ask how to cover one player who turned out not to play.
type ReactionAsk struct {
	TriggerPlayerID int `json:"trigger_player_id"`

	Statuses Statuses `json:"statuses"`
}

// DayAnswer: What was asked of the board, and each player's worth to it. A plan that wasn't asked for
// is null.
type DayAnswer struct {
	Values []DayValue `json:"values"`

	Fill *DayPlan `json:"fill"`

	Ir []IrAction `json:"ir"`

	Reaction *DayPlan `json:"reaction"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// DayValue: What a player is worth to the plans: on the board's day, and per game of his team ahead.
type DayValue struct {
	PlayerID int `json:"player_id"`

	Day float64 `json:"day"`

	Ahead float64 `json:"ahead"`

	// Priced by the engine (false: the backend's value).
	Projected bool `json:"projected"`
}

// DayPlan: Lineup moves for the day, and the players it found no spot for.
type DayPlan struct {
	Moves []DayMove `json:"moves"`

	Unfilled []Unfilled `json:"unfilled"`

	Summary string `json:"summary"`
}

// DayMove: One player moved between two slots.
type DayMove struct {
	PlayerID int `json:"player_id"`

	FromSlotID int `json:"from_slot_id"`

	ToSlotID int `json:"to_slot_id"`

	// start | bench | shift
	Role string `json:"role"`

	Note *string `json:"note"`
}

// Unfilled: A player with a game the plan could not start.
type Unfilled struct {
	PlayerID int `json:"player_id"`

	Name string `json:"name"`

	SlotID int `json:"slot_id"`

	// no_eligible_slot | slot_holder_locked
	Reason string `json:"reason"`
}

// IrAction: A player who should go to IR, or come back from it.
type IrAction struct {
	// ir_in (an active or bench slot -> IR) | ir_out (IR -> an open active slot or the bench)
	Kind string `json:"kind"`

	PlayerID int `json:"player_id"`

	// None when the roster has no spot for the player coming back.
	Move *DayMove `json:"move"`

	// roster_full
	BlockedReason *string `json:"blocked_reason"`
}

// DraftRequest: `POST /v1/draft/board`.
type DraftRequest struct {
	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	Season string `json:"season"`

	// The day an in-season board counts from (the backend's rule: after opening night, and not an
	// imported room or one that started before it); None values the preseason. (YYYY-MM-DD)
	FirstDay *string `json:"first_day,omitzero"`

	// The whole season, every week, in order. Left out, it reads as [].
	Calendar []CalendarWeek `json:"calendar,omitzero"`

	League LeagueIn `json:"league"`

	// The pool before this season's games, in the backend's order. Basketball's only, like `season_rows`:
	// any other sport's players are priced here, and sending some is refused.
	Players []PriorIn `json:"players,omitzero"`

	SeasonRows []SeasonRowIn `json:"season_rows,omitzero"`

	People []PersonIn `json:"people,omitzero"`

	// Today's injury report, in season: every player not cleared to play. None before it.
	LiveInjury map[int]string `json:"live_injury,omitzero"`

	Room *RoomIn `json:"room,omitzero"`
}

// LeagueIn: The league the room drafts for.
type LeagueIn struct {
	// points | categories | roto
	Format string `json:"format"`

	// A points league's own weights, in its order. Left out, it reads as [].
	Weights []json.RawMessage `json:"weights,omitzero"`

	// What it pays a position in place of those, by the position's name. Basketball pays every position
	// alike. Left out, it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`

	// ESPN's default points weights: every row's points per game, and the volume a category board seeds
	// its cohort on.
	DefaultWeights []json.RawMessage `json:"default_weights"`

	Categories []CategoryIn `json:"categories,omitzero"`

	// Teams in the draft (the room's pick order, else the league's); None when neither says.
	LeagueSize *int `json:"league_size,omitzero"`

	// Draftable roster spots (the room's rounds, else the lineup's); None when neither says.
	Rounds *int `json:"rounds,omitzero"`

	// The lineup the room drafts for, in the league's order; empty for a league whose settings never
	// synced. Left out, it reads as [].
	RosterSlots []json.RawMessage `json:"roster_slots,omitzero"`

	// Hard caps by primary position. Left out, it reads as {}.
	PositionLimits map[string]int `json:"position_limits,omitzero"`

	Provider *string `json:"provider,omitzero"`

	// The league's matchup periods as synced: where its playoffs fall is read off them.
	MatchupPeriods json.RawMessage `json:"matchup_periods,omitzero"`

	// How many regular-season games one playoff-week game counts as; snapped to the steps offered.
	PlayoffWeight *float64 `json:"playoff_weight,omitzero"`
}

// CategoryIn: One of the league's categories, with the label the room shows.
type CategoryIn struct {
	Key string `json:"key"`

	Label *string `json:"label,omitzero"`

	// Left out, it reads as true.
	HigherIsBetter *bool `json:"higher_is_better,omitzero"`

	Numerator *string `json:"numerator,omitzero"`

	Denominator *string `json:"denominator,omitzero"`

	// What a rate is counted per: 27 for an ERA. Basketball's are all 1. Left out, it reads as 1.0.
	Per *float64 `json:"per,omitzero"`

	// A second rate that is added to it: slugging, where the category is OPS. Basketball has none.
	Plus *Ratio `json:"plus,omitzero"`
}

// PriorIn: One player of the pool before this season's games: a projection, else his last season.
type PriorIn struct {
	PlayerID int `json:"player_id"`

	// Per game, by canonical key.
	Line map[string]float64 `json:"line"`

	// projection | baseline
	Source string `json:"source"`

	// A projection's games; None where nothing projects them.
	ProjectedGp *int `json:"projected_gp,omitzero"`

	// A baseline row's stored points per game; None is worked out from the line.
	FptsAvg *float64 `json:"fpts_avg,omitzero"`

	DdRate *float64 `json:"dd_rate,omitzero"`

	TdRate *float64 `json:"td_rate,omitzero"`

	// The team of his last qualifying season.
	Team *string `json:"team,omitzero"`
}

// SeasonRowIn: One player's season so far, per game.
type SeasonRowIn struct {
	PlayerID int `json:"player_id"`

	Gp int `json:"gp"`

	Line map[string]float64 `json:"line"`

	// Fantasy points per game under the house weights, as stored.
	FptsAvg float64 `json:"fpts_avg"`

	Team *string `json:"team,omitzero"`
}

// PersonIn: What is on file about one player beside his line.
type PersonIn struct {
	PlayerID int `json:"player_id"`

	// Where he plays now (`nba.player_profiles`).
	CurrentTeam *string `json:"current_team,omitzero"`

	// His coarse position in basketball (G, F-C): what a cap falls back to.
	Coarse *string `json:"coarse,omitzero"`

	// ESPN's market snapshot carries him.
	InMarket bool `json:"in_market"`

	// ESPN's rank on this league's board: this morning's in season, the snapshot's before. For a recap,
	// that of the day the room was drafted.
	Rank *int `json:"rank,omitzero"`

	// The snapshot's rank. Nothing reads it any more: `rank` is the snapshot's before the season.
	//
	// Deprecated: it is going away.
	SnapshotRank *int `json:"snapshot_rank,omitzero"`

	// The preseason crowd's average draft position. In season it decides nothing.
	Adp *float64 `json:"adp,omitzero"`

	// ESPN's auction value on the same list as `rank`: what the recap prices a pick on.
	Auction *float64 `json:"auction,omitzero"`

	// His ESPN primary position (PG ... C, or his sport's own).
	Primary *string `json:"primary,omitzero"`

	// The lineup slots he can start in, by ESPN's names.
	Slots []string `json:"slots,omitzero"`

	// The market snapshot's injury flag; None is healthy.
	Injury *string `json:"injury,omitzero"`
}

// RoomIn: The room: who is drafted, by which seat, and whose pick is next.
type RoomIn struct {
	MySlot *int `json:"my_slot,omitzero"`

	// Left out, it reads as [].
	Punts []string `json:"punts,omitzero"`

	// cv | espn: what orders the pick cards. Left out, it reads as "cv".
	RankSource *string `json:"rank_source,omitzero"`

	// ESPN ranks somebody: without it the cards are ordered by the room score whatever was asked.
	HasMarket bool `json:"has_market"`

	// One past the last pick made on the clock.
	Front *int `json:"front,omitzero"`

	// My next turn, counted from the front.
	MyNextPick *int `json:"my_next_pick,omitzero"`

	// Drafted by anyone. Left out, it reads as [].
	Picked []int `json:"picked,omitzero"`

	// Drafted by me. Left out, it reads as [].
	Mine []int `json:"mine,omitzero"`

	// My picks of players the database doesn't know yet, by pick number: they fill a slot too. Left out,
	// it reads as [].
	Unlisted []int `json:"unlisted,omitzero"`

	// Seat -> the players it has drafted, every seat. Left out, it reads as {}.
	Seats map[int][]int `json:"seats,omitzero"`
}

// DraftAnswer: The room's board: every player valued, the pick cards, and what they were scored on.
type DraftAnswer struct {
	// Every valued player, best first (the order `cv_rank` counts).
	Players []DraftPlayer `json:"players"`

	// In the order sent.
	MarketOnly []MarketOnlyOut `json:"market_only"`

	Recommendations []PickCard `json:"recommendations"`

	// What ordered the cards (the room's ask, or cv with no market to order by).
	RankSource string `json:"rank_source"`

	// None in a points league.
	Fit *FitOut `json:"fit"`

	// My players in the league's lineup.
	Lineup DraftLineup `json:"lineup"`

	Congestion CongestionOut `json:"congestion"`

	Playoffs *PlayoffsOut `json:"playoffs"`

	PlayoffWeight float64 `json:"playoff_weight"`

	InSeason *InSeasonOut `json:"in_season"`

	Counts DraftCounts `json:"counts"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// DraftPlayer: One valued player, in big-board order.
type DraftPlayer struct {
	PlayerID int `json:"player_id"`

	// His place over the full pool, drafted players included.
	CvRank int `json:"cv_rank"`

	// Not drafted by anyone.
	Available bool `json:"available"`

	// Points per game under the league's weights, or the category index.
	Value float64 `json:"value"`

	SeasonValue float64 `json:"season_value"`

	// His season's value over that of the last starter the league has at his position, before anybody is
	// drafted: what the board is ordered by where no slot takes everybody. Left out in basketball, where
	// it goes by `season_value`.
	Over *float64 `json:"over,omitzero"`

	// projection | baseline | season | live
	ValueSource string `json:"value_source"`

	Team *string `json:"team"`

	// Effective games behind the value.
	SeasonGames float64 `json:"season_games"`

	FptsAvg float64 `json:"fpts_avg"`

	// Games played this season and points per game in them; None before opening night.
	SeasonGp *int `json:"season_gp"`

	SeasonFptsAvg *float64 `json:"season_fpts_avg"`

	Playoff *PlayoffGames `json:"playoff"`

	MarketDelta *int `json:"market_delta"`

	FitValue *float64 `json:"fit_value"`

	FitRank *int `json:"fit_rank"`

	Availability *string `json:"availability"`

	CapBlocked bool `json:"cap_blocked"`

	RoomRank *int `json:"room_rank"`

	RoomScore *float64 `json:"room_score"`

	InjuryStatus *string `json:"injury_status"`

	// Per game in basketball, and over his season in baseball.
	Categories map[string]*float64 `json:"categories"`

	CategoryZ map[string]float64 `json:"category_z"`

	Score *float64 `json:"score"`

	// What the live projection read about him, where it priced him.
	LiveParts json.RawMessage `json:"live_parts,omitzero"`
}

// PlayoffGames: His team's games inside the league's playoff weeks.
type PlayoffGames struct {
	Games int `json:"games"`

	// On light nights.
	Light int `json:"light"`

	PerWeek []int `json:"per_week"`
}

// MarketOnlyOut: A player ESPN ranks that no stat line can value.
type MarketOnlyOut struct {
	PlayerID int `json:"player_id"`

	Team *string `json:"team"`

	Playoff *PlayoffGames `json:"playoff"`

	Availability *string `json:"availability"`

	CapBlocked bool `json:"cap_blocked"`

	InjuryStatus *string `json:"injury_status"`
}

// PickCard: One pick card: a candidate with the whole score taken apart.
type PickCard struct {
	PlayerID int `json:"player_id"`

	PrimaryPosition *string `json:"primary_position"`

	Value float64 `json:"value"`

	SeasonValue float64 `json:"season_value"`

	Vorp float64 `json:"vorp"`

	Score float64 `json:"score"`

	// What ordered the cards: cv | espn.
	Source string `json:"source"`

	MarketRank *int `json:"market_rank"`

	CvRank int `json:"cv_rank"`

	Components []PickCardComponent `json:"components"`

	// One sentence on what drove the pick; the backend puts his name in front.
	Reason string `json:"reason"`
}

// PickCardComponent: One term of a pick card.
type PickCardComponent struct {
	Key string `json:"key"`

	Label string `json:"label"`

	Value float64 `json:"value"`

	InScore bool `json:"in_score"`

	Detail string `json:"detail"`
}

// FitOut: Where the roster stands in each category, against an average team's pace.
type FitOut struct {
	Needs []CategoryNeed `json:"needs"`

	Punts []string `json:"punts"`

	PaceSource string `json:"pace_source"`

	SeatsDrafted int `json:"seats_drafted"`
}

// CategoryNeed: One category's standing on this roster, and what fit does about it.
type CategoryNeed struct {
	Key string `json:"key"`

	Label string `json:"label"`

	// The summed score this roster holds in the category.
	Mine float64 `json:"mine"`

	// What an average team holds after the same number of picks.
	Pace float64 `json:"pace"`

	// `(pace - mine) / spread`, clamped: positive is behind pace.
	Need float64 `json:"need"`

	// 0 when punted, else `1 + FIT_GAIN x need`.
	Weight float64 `json:"weight"`

	Punted bool `json:"punted"`

	// Where this roster stands among the seats, 1 = holds the most; None when they can't be read.
	MyRank *int `json:"my_rank"`

	Seats *int `json:"seats"`
}

// DraftLineup: My drafted players in the league's lineup.
type DraftLineup struct {
	// Every slot of the league, the most specific first and the bench last; empty when its lineup isn't
	// known.
	Seats []DraftSeat `json:"seats"`

	// Players no slot is left for.
	Overflow []DraftedPlayer `json:"overflow"`

	// The starting slots still empty.
	Open []OpenSeats `json:"open"`

	// My players at each capped primary position.
	Caps []PositionCap `json:"caps"`
}

// DraftSeat: One slot of the league's lineup, and who sits in it.
type DraftSeat struct {
	Slot string `json:"slot"`

	// None: the slot is open.
	Holder *DraftedPlayer `json:"holder"`
}

// DraftedPlayer: A drafted player: by his id, or by my pick that took him when the database doesn't
// know him yet.
type DraftedPlayer struct {
	PlayerID *int `json:"player_id"`

	// The pick's number, only for a player with no id.
	Pick *int `json:"pick"`
}

// OpenSeats: The seats still empty at one starting slot.
type OpenSeats struct {
	Slot string `json:"slot"`

	Count int `json:"count"`
}

// PositionCap: How many of my players are at a capped position, and how many the league allows.
type PositionCap struct {
	Position string `json:"position"`

	Count int `json:"count"`

	Limit int `json:"limit"`
}

// CongestionOut: The roster's own lineup pressure.
type CongestionOut struct {
	BenchedPerWeek float64 `json:"benched_per_week"`

	BenchedSeason float64 `json:"benched_season"`

	SampleWeeks []int `json:"sample_weeks"`

	SeasonWeeks int `json:"season_weeks"`

	Slots int `json:"slots"`

	Stacks []StackOut `json:"stacks"`

	NoTeam []int `json:"no_team"`

	// How many candidates the room scored.
	Evaluated int `json:"evaluated"`
}

// StackOut: The roster's players on one NBA team, who play the same nights.
type StackOut struct {
	Team string `json:"team"`

	Count int `json:"count"`

	PlayerIds []int `json:"player_ids"`
}

// PlayoffsOut: The league's playoff weeks and the games in them.
type PlayoffsOut struct {
	Weeks []int `json:"weeks"`

	Rounds [][]int `json:"rounds"`

	Label string `json:"label"`

	Source string `json:"source"`

	Weight float64 `json:"weight"`

	Weights []float64 `json:"weights"`

	GamesMin int `json:"games_min"`

	GamesMax int `json:"games_max"`

	GamesMean float64 `json:"games_mean"`
}

// InSeasonOut: What a board held in season valued differently.
type InSeasonOut struct {
	// (YYYY-MM-DD)
	GamesFrom string `json:"games_from"`

	// What built the values: the live projection's name, or the blend's.
	Model string `json:"model"`

	// (YYYY-MM-DD)
	LiveAsOf *string `json:"live_as_of"`

	LiveVersion *string `json:"live_version"`

	// Players the live projection values.
	Live int `json:"live"`

	PriorGames int `json:"prior_games"`

	Blended int `json:"blended"`

	SeasonOnly int `json:"season_only"`

	// Flagged today and not priced for it: hurt since the projection was made.
	InjuredSinceProjection int `json:"injured_since_projection"`
}

// DraftCounts: Where the pool's lines came from, in players.
type DraftCounts struct {
	Pool int `json:"pool"`

	Projection int `json:"projection"`

	Baseline int `json:"baseline"`
}

// RecapRequest: `POST /v1/draft/recap`.
type RecapRequest struct {
	// The room's facts as its board reads them; `room.my_slot` is my seat.
	Board DraftRequest `json:"board"`

	Picks []RecapPickIn `json:"picks"`

	// snake | auction: an auction's pick number is a nomination order, so nothing is priced by slot. Left
	// out, it reads as "snake".
	DraftType *string `json:"draft_type,omitzero"`

	// cv | espn: whose pricing grades the seats (the backend's rule about whose board the room is). Left
	// out, it reads as "cv".
	GradeBasis *string `json:"grade_basis,omitzero"`
}

// RecapPickIn: One recorded pick.
type RecapPickIn struct {
	OverallPick int `json:"overall_pick"`

	// The seat that made it; None in a room that never learned its pick order.
	Slot *int `json:"slot,omitzero"`

	ByMe bool `json:"by_me"`

	// None for a pick whose player never resolved.
	PlayerID *int `json:"player_id,omitzero"`

	ESPNTeamID *int `json:"espn_team_id,omitzero"`

	// What an auction paid.
	Bid *float64 `json:"bid,omitzero"`
}

// RecapAnswer: A finished draft graded: every pick, every seat, and the season the rosters project to.
type RecapAnswer struct {
	// In pick order.
	Picks []RecapPick `json:"picks"`

	// One per seat that made a pick, by seat.
	Seats []RecapSeat `json:"seats"`

	Standings []RecapStanding `json:"standings"`

	// The quantity a seat's grade ranks on, by name.
	GradedBy string `json:"graded_by"`

	// The picks that nothing values.
	Unscored int `json:"unscored"`

	// The picks that name no seat.
	Unattributed int `json:"unattributed"`

	// The morning of the live projection that priced the pool; None before opening night and on the
	// blend. (YYYY-MM-DD)
	LiveAsOf *string `json:"live_as_of"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// RecapPick: One pick, against the pool's board and the market's.
type RecapPick struct {
	OverallPick int `json:"overall_pick"`

	PlayerID *int `json:"player_id"`

	// The team the pool valued him on.
	Team *string `json:"team"`

	// What our board says he is worth: a game of his in basketball, and in baseball his season over that
	// of the last starter at his position. None when nothing values him.
	Value *float64 `json:"value"`

	CvRank *int `json:"cv_rank"`

	// ESPN's rank, on the list the room is priced on (`rank` as it was sent).
	MarketRank *int `json:"market_rank"`

	Adp *float64 `json:"adp"`

	// Our rank less the pick's number: below zero when he lasted past it.
	SurplusCv *int `json:"surplus_cv"`

	// The same of his ADP.
	SurplusMarket *float64 `json:"surplus_market"`

	// His value less that of the player our board ranks at this pick. None in an auction.
	ValueOverSlot *float64 `json:"value_over_slot"`

	// ESPN's auction value for him.
	MarketValue *float64 `json:"market_value"`

	// ESPN's rank less the pick's number.
	SurplusESPN *int `json:"surplus_espn"`

	// ESPN's auction value for him less that of the player ESPN ranks at this pick. None in an auction.
	MarketValueOverSlot *float64 `json:"market_value_over_slot"`

	// ESPN's auction value for him less what was bid. Only in an auction.
	MarketValueOverBid *float64 `json:"market_value_over_bid"`
}

// RecapSeat: One seat's draft, summed over its picks.
type RecapSeat struct {
	Slot int `json:"slot"`

	ESPNTeamID *int `json:"espn_team_id"`

	IsMe bool `json:"is_me"`

	Picks int `json:"picks"`

	// Its picks that nothing values.
	Unscored int `json:"unscored"`

	TotalValue float64 `json:"total_value"`

	ValueOverSlot *float64 `json:"value_over_slot"`

	// A to F, on where the seat stands among this room's.
	Grade *string `json:"grade"`

	// Its place on what it is graded by, best first; ties share the average place.
	Position float64 `json:"position"`

	// The number of its best pick, by what it is graded by.
	BestPick *int `json:"best_pick"`

	WorstPick *int `json:"worst_pick"`

	MarketValueOverSlot *float64 `json:"market_value_over_slot"`

	MarketValueOverBid *float64 `json:"market_value_over_bid"`

	// Its picks that ESPN has no auction value for.
	Unpriced int `json:"unpriced"`
}

// RecapStanding: Where one seat's roster stands among the others.
type RecapStanding struct {
	Slot int `json:"slot"`

	// Empty in a points league, as `h2h` is.
	Categories []CategoryLine `json:"categories"`

	RotoPoints *float64 `json:"roto_points"`

	RotoRank *float64 `json:"roto_rank"`

	// What its players are worth over the season. Only in a points league, as `value_rank` is.
	SeasonValue *float64 `json:"season_value"`

	ValueRank *float64 `json:"value_rank"`

	// The categories it wins in an average matchup; a tie counts half.
	ExpectedWins *float64 `json:"expected_wins"`

	H2H []H2HCell `json:"h2h"`
}

// CategoryLine: One category of a seat's roster, ranked among the seats.
type CategoryLine struct {
	Key string `json:"key"`

	Label string `json:"label"`

	ZSum float64 `json:"z_sum"`

	Rank float64 `json:"rank"`

	RotoPoints float64 `json:"roto_points"`
}

// H2HCell: A seat's categories against one other seat.
type H2HCell struct {
	OpponentSlot int `json:"opponent_slot"`

	Won int `json:"won"`

	Lost int `json:"lost"`

	Tied int `json:"tied"`
}

// MockRequest: `POST /v1/draft/mock`.
type MockRequest struct {
	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	SessionID int `json:"session_id"`

	// The picks to make, in order: from the front to where the run should stop, the spent ones (keepers,
	// picks already recorded) left out.
	Turns []MockTurn `json:"turns"`

	// Seat -> the players it already holds. Left out, it reads as {}.
	Seats map[int][]int `json:"seats,omitzero"`

	// Hard caps by primary position. Left out, it reads as {}.
	PositionLimits map[string]int `json:"position_limits,omitzero"`

	// The league's lineup, its bench included. Read only in a sport where no slot takes everybody, for a
	// seat to draft a team that can fill it; the sport's usual one when it isn't sent. Left out, it reads
	// as [].
	RosterSlots []json.RawMessage `json:"roster_slots,omitzero"`

	// Each player's primary and coarse position: what a cap counts. And his slots, where `roster_slots`
	// is read.
	People []PersonIn `json:"people,omitzero"`

	// The market's queue, everyone already drafted left out. None with no market snapshot: the queue is
	// then `board`'s pool in our own order.
	Candidates []MockCandidateIn `json:"candidates,omitzero"`

	// Everyone already drafted: left out of our own board's queue. Left out, it reads as [].
	Drafted []int `json:"drafted,omitzero"`

	// The room's board facts, sent only with no market snapshot.
	Board *DraftRequest `json:"board,omitzero"`
}

// MockTurn: One pick to make: its number and the seat on the clock.
type MockTurn struct {
	OverallPick int `json:"overall_pick"`

	Seat *int `json:"seat,omitzero"`
}

// MockCandidateIn: One draftable player as the seats see him: where the market expects him to go,
// lower sooner.
type MockCandidateIn struct {
	PlayerID int `json:"player_id"`

	OrderKey float64 `json:"order_key"`
}

// MockAnswer: The picks the room's empty seats made.
type MockAnswer struct {
	Picks []MockPick `json:"picks"`

	// None when every turn was played.
	Stopped *MockStopped `json:"stopped"`

	// The seats drafted by our own board: there was no market to draft by.
	ByValue bool `json:"by_value"`

	// The morning of the live projection that priced our own board, when it ordered the queue.
	// (YYYY-MM-DD)
	LiveAsOf *string `json:"live_as_of"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// MockPick: One pick made.
type MockPick struct {
	OverallPick int `json:"overall_pick"`

	PlayerID int `json:"player_id"`
}

// MockStopped: A run that stopped before its last turn.
type MockStopped struct {
	// The first pick not made.
	At int `json:"at"`

	// cap_blocked | pool_exhausted
	Reason string `json:"reason"`

	// The seat a cap stop was for.
	Seat *int `json:"seat"`
}

// StatsRequest: A pool of stat lines to score by category.
type StatsRequest struct {
	Categories []Category `json:"categories"`

	Rows []StatsRowIn `json:"rows"`

	Matchup *StatsMatchupIn `json:"matchup,omitzero"`
}

// StatsRowIn: One player of the pool: his line per game, and what orders him among equal scores.
type StatsRowIn struct {
	ID int `json:"id"`

	Line map[string]float64 `json:"line"`

	Tiebreak float64 `json:"tiebreak"`
}

// StatsMatchupIn: The matchup to lean the values toward: every scored category's projected totals, and
// the games one streamed spot plays over the days left.
type StatsMatchupIn struct {
	Margins []MarginIn `json:"margins"`

	Games float64 `json:"games"`
}

// MarginIn: One category's projected totals in the matchup, yours and the opponent's.
type MarginIn struct {
	Key string `json:"key"`

	You float64 `json:"you"`

	Opp float64 `json:"opp"`
}

// StatsAnswer: The pool scored by category.
type StatsAnswer struct {
	// Best first.
	Rows []StatsRow `json:"rows"`

	// In the categories' order; None without a matchup.
	Weights []CategoryWeight `json:"weights"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// StatsRow: One player scored. `values` are what the desk shows beside the z-scores: a counting stat
// per game, a rate as a fraction (None with no attempts).
type StatsRow struct {
	ID int `json:"id"`

	Values map[string]*float64 `json:"values"`

	Z map[string]float64 `json:"z"`

	Score float64 `json:"score"`

	Value float64 `json:"value"`

	MatchupValue *float64 `json:"matchup_value"`
}

// CategoryWeight: One category's place in the matchup: the margin (positive when you lead) and its
// weight.
type CategoryWeight struct {
	Key string `json:"key"`

	Margin float64 `json:"margin"`

	Weight float64 `json:"weight"`
}

// StreamRequest: The free agents of a matchup, to price and put in order.
type StreamRequest struct {
	Mode StreamMode `json:"mode"`

	// The matchup's first day: the game days count from it. (YYYY-MM-DD)
	Start string `json:"start"`

	// The fantasy day: prices run from it. (YYYY-MM-DD)
	Today string `json:"today"`

	// The day the list is for (`live_day` is his price on it). (YYYY-MM-DD)
	OnDay string `json:"on_day"`

	// A day's list: its day index (the next one counts on a back-to-back).
	TargetDay *int `json:"target_day,omitzero"`

	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// A points league's weights (empty for a category league).
	Weights map[string]float64 `json:"weights"`

	// Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out,
	// it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`

	// A category league's categories.
	Categories []Category `json:"categories,omitzero"`

	Players []StreamFreeAgent `json:"players"`

	Swap *SwapAsk `json:"swap,omitzero"`

	// Your limit on a stat in the matchup, in a league that has one: a pitching staff's starts.
	Limit *LimitAhead `json:"limit,omitzero"`

	// With a limit: the players whose starts it is kept for, yours. Left out, it reads as [].
	Staff []StaffIn `json:"staff,omitzero"`
}

// StreamFreeAgent: A free agent as the backend reads him.
type StreamFreeAgent struct {
	ESPNID int `json:"espn_id"`

	NBAID *int `json:"nba_id,omitzero"`

	// His team's game days left in the matchup, as day indexes from the matchup's first day (in football
	// a day is a lineup week).
	GameDays []int `json:"game_days"`

	// Our stored average under the league's scoring; None when we have none.
	Value *float64 `json:"value,omitzero"`

	// ESPN lists him as a free agent (not on waivers): the swap may pick him up.
	FreeAgent bool `json:"free_agent"`

	DefaultPosition *int `json:"default_position,omitzero"`
}

// SwapAsk: The board's side of the day's swap.
type SwapAsk struct {
	// The roster has a seat for a pickup without a drop.
	OpenSeat bool `json:"open_seat"`

	// Who may be dropped (idle today, unlocked, off IR and not headed there, not protected).
	Drops []SwapDropIn `json:"drops"`

	// Every ESPN id on the roster.
	Roster []int `json:"roster"`

	// ESPN's position limits (`rosterSettings.positionLimits`, those above 0), by default position.
	Limits map[int]int `json:"limits"`

	// The roster's players by default position.
	Held map[int]int `json:"held"`

	// A pickup is worth the drop at this share of the drop's value.
	Ratio float64 `json:"ratio"`

	// The facts behind the drops were read (`games`, `projected`); without them the board's averages
	// stand and no rest-of-season price is read.
	Evidence bool `json:"evidence"`

	// A recent average on fewer games counts at the higher of itself and the projection.
	MinGames int `json:"min_games"`
}

// SwapDropIn: A player the swap may drop, with what stands behind his board value.
type SwapDropIn struct {
	ESPNID int `json:"espn_id"`

	NBAID *int `json:"nba_id,omitzero"`

	Name string `json:"name"`

	// His value on the board (the stored average).
	Value float64 `json:"value"`

	// Where that value comes from (`value_source`: "rolling", "baseline", ...); None = no value.
	Source *string `json:"source,omitzero"`

	// His games in the board's window (absent: none).
	Games *int `json:"games,omitzero"`

	// His season projection on the board's scale.
	Projected *float64 `json:"projected,omitzero"`

	DefaultPosition *int `json:"default_position,omitzero"`
}

// StaffIn: One of your players, whose starts use up the league's limit.
type StaffIn struct {
	NBAID int `json:"nba_id"`

	// His game of the fantasy day has begun: a start in it is among those used.
	Begun bool `json:"begun"`
}

// StreamAnswer: The free agents priced, best pickup first, and the day's swap.
type StreamAnswer struct {
	Players []Streamer `json:"players"`

	// How many the engine priced.
	Priced int `json:"priced"`

	// The day's swap, when asked; None: no swap today.
	Swap *Swap `json:"swap"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// Streamer: A free agent priced, in the list's order.
type Streamer struct {
	ESPNID int `json:"espn_id"`

	// Priced by the engine (false: the stored average).
	Projected bool `json:"projected"`

	// Expected points on each of his game days, in `game_days`' order.
	LiveValues []float64 `json:"live_values"`

	LiveWeek *float64 `json:"live_week"`

	LiveDay *float64 `json:"live_day"`

	// What one pickup is expected to score, to one decimal: over the games he has left in a week's list,
	// and that day (and the next on a back-to-back) in a day's. The list is in its order.
	Score float64 `json:"score"`
}

// Swap: One pickup worth making today, and who makes room for him.
type Swap struct {
	Pickup int `json:"pickup"`

	// None when a seat is open.
	Drop *int `json:"drop"`

	DropValue *float64 `json:"drop_value"`

	DropBasis *SwapBasis `json:"drop_basis"`
}

// SeasonRequest: A board's players, for their rest-of-season prices.
type SeasonRequest struct {
	// The fantasy day: the season runs from it. (YYYY-MM-DD)
	Today string `json:"today"`

	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// A points league's weights (empty for a category league).
	Weights map[string]float64 `json:"weights"`

	// Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out,
	// it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`

	// A category league's categories.
	Categories []Category `json:"categories,omitzero"`

	// NBA ids.
	Players []int `json:"players"`

	// Days to price each player on (`nights` in the answer), in order; none leaves the nights out. Left
	// out, it reads as [].
	Days []string `json:"days,omitzero"`
}

// SeasonAnswer: What each player is worth over the rest of the season.
type SeasonAnswer struct {
	// In the request's order.
	Players []SeasonPrice `json:"players"`

	// How many the engine priced.
	Priced int `json:"priced"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// SeasonPrice: One player's price over the rest of the season.
type SeasonPrice struct {
	NBAID int `json:"nba_id"`

	// Expected points per game over his team's nights left; None: the engine doesn't price him.
	PerGame *float64 `json:"per_game"`

	// With the request's `days`: his expected points on each. Left out when no days were asked or the
	// engine doesn't price him.
	Nights []*float64 `json:"nights,omitzero"`

	// In a sport whose players take turns: what he is on each of `nights`.
	NightsAs []*NightAs `json:"nights_as,omitzero"`
}

// NightAs: What a player is on a night, in a sport whose players take turns.
type NightAs struct {
	// The kind of player whose slots he is worth it in (`sport::slots::Slots::player_kind`): of
	// baseball's, 0 for the hitters' and 1 for the pitchers'.
	Kind int `json:"kind"`

	// The chance that he starts the game, for a pitcher who is there to start.
	Starts float64 `json:"starts"`
}

// MatchupRequest: A matchup under way, and the roster moves to try on it.
type MatchupRequest struct {
	// The matchup's first day: game days and move days count from it. (YYYY-MM-DD)
	Start string `json:"start"`

	// The fantasy day: prices run from it. (YYYY-MM-DD)
	Today string `json:"today"`

	// The matchup's last day, as a day index.
	LastDay int `json:"last_day"`

	// The sport the league plays; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// A points league's weights (empty for a category league).
	Weights map[string]float64 `json:"weights"`

	// Points per stat for one position only, in place of `weights`' own; empty in most leagues. Left out,
	// it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`

	// A category league's categories.
	Categories []Category `json:"categories,omitzero"`

	// A category league: each side's totals so far, yours and the opponent's.
	Base []SideTotals `json:"base,omitzero"`

	// The scores so far: yours, the opponent's.
	Current []float64 `json:"current"`

	You []SidePlayer `json:"you"`

	Opponent []SidePlayer `json:"opponent"`

	// The players the moves add, by NBA id. Left out, it reads as [].
	Adds []SidePlayer `json:"adds,omitzero"`

	// Left out, it reads as [].
	Moves []WhatifMoveIn `json:"moves,omitzero"`

	// Each side's limit on a stat, yours and the opponent's, in a league that has one: a pitching staff's
	// starts.
	Limit []StatLimit `json:"limit,omitzero"`

	// A category league's least of a stat, where it has one: its innings.
	Minimum *StatMinimum `json:"minimum,omitzero"`
}

// SideTotals: A side's totals so far, as the matchup read holds them.
type SideTotals struct {
	// Each category's total so far (a rate as a fraction).
	Totals map[string]float64 `json:"totals"`

	// The makes and attempts behind the rates, when the read carries them.
	Raw map[string]float64 `json:"raw,omitzero"`
}

// SidePlayer: A player as the projection sees him.
type SidePlayer struct {
	// NBA id; None when the provider's player is unmapped (never priced, never moved).
	PlayerID *int `json:"player_id,omitzero"`

	Name string `json:"name"`

	// Our stored average per game under the league's scoring.
	Value float64 `json:"value"`

	// The matchup days (0-based from `start`, each a week in football), today on, that his team plays.
	GameDays []int `json:"game_days"`

	// Off IR and not injured: counts toward the projection. Left out, it reads as true.
	Counts *bool `json:"counts,omitzero"`

	// A category league: our stored line per game (stat key -> per game), what each of his games adds
	// when the engine doesn't price them. None adds nothing. With a `limit` it says in any league how
	// much of the limited stat they use.
	Line map[string]float64 `json:"line,omitzero"`

	// His game on the fantasy day is in progress: the share of it still to play (0 to 1). That game
	// counts for this share of it (what he has scored so far is in the score). None: it counts in full.
	TonightLeft *float64 `json:"tonight_left,omitzero"`
}

// WhatifMoveIn: One roster move: from `day` on, `add` (one of the request's `adds`) is on the roster
// and `drop` is off it. Either may be absent.
type WhatifMoveIn struct {
	Day int `json:"day"`

	Add *int `json:"add,omitzero"`

	Drop *int `json:"drop,omitzero"`
}

// StatMinimum: The least of a stat a side has to reach in a matchup.
type StatMinimum struct {
	// The stat, as a player's line names it: a pitcher's outs.
	Stat string `json:"stat"`

	Least float64 `json:"least"`

	// What each side has so far: yours, the opponent's.
	SoFar []float64 `json:"so_far"`

	// The categories a side that ends short of it loses.
	Loses []string `json:"loses"`
}

// MatchupAnswer: Both sides' projected finals and the chance of winning, with and without the moves.
type MatchupAnswer struct {
	You YourFinal `json:"you"`

	// The opponent's projected final.
	Opponent float64 `json:"opponent"`

	WinChance WinChance `json:"win_chance"`

	// In day order, as applied.
	Moves []WhatifMove `json:"moves"`

	// How many players (both sides and the adds) the engine priced.
	Priced int `json:"priced"`

	Players int `json:"players"`

	// A category league's totals and records; None in a points league.
	Categories *CategoryFigures `json:"categories"`

	// What each side is projected to use of the limited stat, when the request has a limit.
	Limit *CategoryRow `json:"limit,omitzero"`

	// What each side is projected to end with of the stat it needs the least of, when the request has a
	// minimum.
	Minimum *CategoryRow `json:"minimum,omitzero"`

	// The engine state it was priced from.
	Engine *EngineState `json:"engine"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// YourFinal: Your side's projected final, before and after the moves.
type YourFinal struct {
	Before float64 `json:"before"`

	After float64 `json:"after"`
}

// WinChance: The chance the matchup is won; None with nothing scored or projected yet.
type WinChance struct {
	Before *float64 `json:"before"`

	After *float64 `json:"after"`
}

// WhatifMove: A move as applied: who came in and went out, the games that changed hands and what they
// are expected to score.
type WhatifMove struct {
	Day int `json:"day"`

	Add *int `json:"add"`

	// The games the add counts for (0 when he does not count).
	AddGames int `json:"add_games"`

	AddPoints float64 `json:"add_points"`

	Drop *int `json:"drop"`

	// The games the drop stops counting for.
	DropGames int `json:"drop_games"`

	// What those games were expected to score for you (0 when he does not count: off the projection
	// already, so dropping him takes nothing from it).
	DropPoints float64 `json:"drop_points"`
}

// CategoryFigures: A category league's projected totals and records.
type CategoryFigures struct {
	// In the request's order.
	Rows []CategoryRow `json:"rows"`

	// Your record against the opponent's projected totals, before and after the moves.
	Before CategoryRecord `json:"before"`

	After CategoryRecord `json:"after"`
}

// CategoryRow: One category's projected totals: yours before and after the moves, the opponent's.
type CategoryRow struct {
	Key string `json:"key"`

	YouBefore float64 `json:"you_before"`

	YouAfter float64 `json:"you_after"`

	Opponent float64 `json:"opponent"`
}

// CategoryRecord: Categories won, lost and level.
type CategoryRecord struct {
	Wins int `json:"wins"`

	Losses int `json:"losses"`

	Ties int `json:"ties"`
}

// ChanceRequest: One NBA game: both teams' records and the scores along the way.
type ChanceRequest struct {
	Home GameSide `json:"home"`

	Away GameSide `json:"away"`

	Moments []ScoreMoment `json:"moments,omitzero"`
}

// GameSide: A side's record this season before the game, and last season's.
type GameSide struct {
	Season GameRecord `json:"season"`

	LastSeason *GameRecord `json:"last_season,omitzero"`
}

// GameRecord: Games played and the points scored minus allowed over them, summed.
type GameRecord struct {
	Games int `json:"games"`

	Margin float64 `json:"margin"`
}

// ScoreMoment: One score snapshot: the period (1-4, then overtimes), the clock as the league's feed
// has it (`PT05M12.00S`), the score, and the status (1 scheduled, 2 in play, 3 final).
type ScoreMoment struct {
	Period *int `json:"period,omitzero"`

	Clock *string `json:"clock,omitzero"`

	HomeScore int `json:"home_score"`

	AwayScore int `json:"away_score"`

	Status int `json:"status"`
}

// ChanceAnswer: The home side's chance of winning, before the tip and at each moment.
type ChanceAnswer struct {
	// The home side's expected margin before the tip.
	ExpectedMargin float64 `json:"expected_margin"`

	// The home side's chance before the tip.
	Pregame float64 `json:"pregame"`

	// The home side's chance at each moment, in the request's order; null where its clock can't be read.
	Chances []*float64 `json:"chances"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// LinesRequest: Players to price over a run of nights.
type LinesRequest struct {
	// NBA player ids.
	Players []int `json:"players"`

	// The first and last night, both included. (YYYY-MM-DD)
	Start string `json:"start"`

	// (YYYY-MM-DD)
	End string `json:"end"`

	// One number per stat of a line (`pts`, `reb`, ...); with them each night carries a value, without
	// them the line itself.
	Weights map[string]float64 `json:"weights,omitzero"`

	// Left out, it reads as "projection".
	View *LinesView `json:"view,omitzero"`

	// Each night also names the minutes each absent teammate's expected absence adds to his (`owed` on
	// the night) and his minutes with every regular available.
	Owed *bool `json:"owed,omitzero"`
}

// LinesResponse: What each player is expected to do on each night.
type LinesResponse struct {
	State StateRef `json:"state"`

	// In the order asked.
	Players []PlayerLines `json:"players"`
}

// StateRef: The state an answer was priced against.
type StateRef struct {
	Version int `json:"version"`

	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	BuiltAt string `json:"built_at"`

	// The stored snapshot it was built beside.
	StoredRun *string `json:"stored_run"`

	Basis StateBasis `json:"basis"`

	// The morning it stands on, and whether that matched the stored snapshot.
	Morning *MorningRef `json:"morning"`
}

// MorningRef: The stored morning a state stands on.
type MorningRef struct {
	// The state built as it came in.
	Version int `json:"version"`

	// The stored morning's day (a state can be on a later one: the day turns before it is stored).
	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// The stored snapshot it was built beside.
	StoredRun *string `json:"stored_run"`

	// Every player's row the same as the stored one, built on the same day: the engine's build is the
	// data platform's. A check on the port, not a gate.
	Matched bool `json:"matched"`
}

// PlayerLines: One player over the range.
type PlayerLines struct {
	PlayerID int `json:"player_id"`

	// Why he could not be estimated; when set, nothing else is.
	Absent *string `json:"absent,omitzero"`

	Team *string `json:"team"`

	// Each of his team's game nights in the range.
	Nights []ProjectedNight `json:"nights"`

	Window *ProjectedWindow `json:"window"`
}

// ProjectedNight: One of his team's games.
type ProjectedNight struct {
	// (YYYY-MM-DD)
	Date string `json:"date"`

	Opponent *string `json:"opponent"`

	// The injury status standing on the night, as a source states it; none when he carries no tag. From
	// the availability feed and the notes today (`out`); the other statuses arrive with the verdict
	// reads.
	Status *string `json:"status"`

	// The chance he plays.
	Chance float64 `json:"chance"`

	// His minutes if he plays.
	Minutes float64 `json:"minutes"`

	// His line if he plays (no weights on the request).
	Line *StatLine `json:"line,omitzero"`

	// The line weighted (weights on the request).
	Value *float64 `json:"value,omitzero"`

	// `chance` times `line`, or times `value`.
	ExpectedLine *StatLine `json:"expected_line,omitzero"`

	ExpectedValue *float64 `json:"expected_value,omitzero"`

	// With `owed` on the request: the minutes each teammate's expected absence adds to his that night,
	// largest first. They sum to `minutes` less `available_minutes`. A night the morning's projection
	// does not hold (one added since) owes nothing.
	Owed []OwedMinutes `json:"owed,omitzero"`

	// With `owed` on the request: his minutes that night were every regular of his team available.
	AvailableMinutes *float64 `json:"available_minutes,omitzero"`
}

// StatLine: A line by stat name, as stored and as served.
type StatLine struct {
	Pts float64 `json:"pts"`

	Reb float64 `json:"reb"`

	Ast float64 `json:"ast"`

	Stl float64 `json:"stl"`

	Blk float64 `json:"blk"`

	Tov float64 `json:"tov"`

	Fgm float64 `json:"fgm"`

	Fga float64 `json:"fga"`

	Fg3M float64 `json:"fg3m"`

	Fg3A float64 `json:"fg3a"`

	Ftm float64 `json:"ftm"`

	Fta float64 `json:"fta"`
}

// OwedMinutes: One teammate's share of the minutes his absence leaves to a player.
type OwedMinutes struct {
	PlayerID int `json:"player_id"`

	Minutes float64 `json:"minutes"`
}

// ProjectedWindow: The range's totals.
type ProjectedWindow struct {
	// His team's games in the range.
	TeamGames int `json:"team_games"`

	// The games he is expected to play in it.
	Games float64 `json:"games"`

	// The expected line summed, or the expected value summed.
	Line *StatLine `json:"line,omitzero"`

	Value *float64 `json:"value,omitzero"`
}

// MorningRequest: A morning to build.
type MorningRequest struct {
	Season string `json:"season"`

	// The day to price from: its games count as played once their lines are in the game log. (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// The builds to answer with, each at most once. Left out, it reads as ["hand"].
	Notes []NotesRead `json:"notes,omitzero"`

	// Whether to answer with the season as the model reads it.
	Reading bool `json:"reading"`

	// Whether to answer with everything the build read, to be stored beside its rows.
	Inputs bool `json:"inputs"`
}

// MorningAnswer: A morning, built.
type MorningAnswer struct {
	Season string `json:"season"`

	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// What every row's `raw.version` says: the coefficients, and the status table read.
	Version string `json:"version"`

	Coefficients string `json:"coefficients"`

	Read MorningRead `json:"read"`

	// The season as the model reads it, when asked for.
	Reading *MorningReading `json:"reading,omitzero"`

	Builds MorningBuilds `json:"builds"`

	// Everything the builds read, when asked for: the engine's own document, to be stored whole and
	// handed back to a replay (`replay::saved`).
	Inputs json.RawMessage `json:"inputs,omitzero"`

	// How long reading the tables took, in milliseconds.
	ReadMs float64 `json:"read_ms"`

	// How long the build took, in milliseconds.
	BuildMs float64 `json:"build_ms"`
}

// MorningRead: What the build read, whichever notes it was asked with.
type MorningRead struct {
	// This season's box-score lines through the day, and the newest one's date.
	Lines int `json:"lines"`

	// (YYYY-MM-DD)
	NewestLine *string `json:"newest_line"`

	// Players with a preseason projection, and the source it came from.
	Projected int `json:"projected"`

	Prior *string `json:"prior"`

	// Players with a standing verdict that carries a chance, and the adopted status table the chances
	// were read from (none: the hand-set ones).
	Statuses int `json:"statuses"`

	StatusTable *int `json:"status_table"`

	// Teams with a game left from the day on.
	TeamsAhead int `json:"teams_ahead"`
}

// MorningReading: The season as the model reads it on the morning, before any note: the same whichever
// builds are asked for.
type MorningReading struct {
	// Every player the model holds, in its order: first appearance in the box scores, then the projected
	// players still waiting for a first game.
	Players []PlayerRead `json:"players"`

	// Each team's regulars, the ones who played its last game first.
	Regulars map[string][]TeamRegular `json:"regulars"`

	// The games each team has left from the day on, the day's own included unless it is over.
	GamesLeft map[string]int `json:"games_left"`
}

// PlayerRead: One player as the model reads him on the morning.
type PlayerRead struct {
	PlayerID int `json:"player_id"`

	// The team the model projects him under.
	Team *string `json:"team"`

	// His games this season.
	GamesPlayed int `json:"games_played"`

	// His established minutes a game: this season's, with his preseason projection counted as five games
	// more. What makes a regular, and what a teammate's absence is weighed by.
	UsualMinutes float64 `json:"usual_minutes"`

	// The minutes of his last games this season, five at most, oldest first.
	LastMinutes []float64 `json:"last_minutes"`

	// His team's games he has missed in a row (0: he played its last one).
	MissedInARow int `json:"missed_in_a_row"`

	// Projected, and yet to play this season.
	NotYetPlayed bool `json:"not_yet_played"`
}

// TeamRegular: One of a team's regulars: a player established at twenty minutes a game or more. He is
// one of the reading's `players`, read under this team, and says of him what that record says: the
// data platform refuses a reading where the two differ.
type TeamRegular struct {
	PlayerID int `json:"player_id"`

	UsualMinutes float64 `json:"usual_minutes"`

	MissedInARow int `json:"missed_in_a_row"`

	NotYetPlayed bool `json:"not_yet_played"`
}

// MorningBuilds: The builds asked for.
type MorningBuilds struct {
	Hand *MorningBuild `json:"hand,omitzero"`

	Analyst *MorningBuild `json:"analyst,omitzero"`
}

// MorningBuild: One build of the morning.
type MorningBuild struct {
	// Every projected player's row, in the order the model holds its players.
	Rows []ProjectionRow `json:"rows"`

	// The season notes read, how many of them are in force, and how many are the analyst's.
	Notes int `json:"notes"`

	NotesInForce int `json:"notes_in_force"`

	AnalystNotes int `json:"analyst_notes"`

	// Players with something known about an absence, the notes' games parts laid over the feed.
	KnownAbsences int `json:"known_absences"`
}

// ProjectionRow: One player's projection as his `nba.player_projections` row (less `pipeline_run_id`).
type ProjectionRow struct {
	Player int `json:"player"`

	Season string `json:"season"`

	Source string `json:"source"`

	// (YYYY-MM-DD)
	AsOfDate string `json:"as_of_date"`

	Pts float64 `json:"pts"`

	Reb float64 `json:"reb"`

	Ast float64 `json:"ast"`

	Stl float64 `json:"stl"`

	Blk float64 `json:"blk"`

	Tov float64 `json:"tov"`

	Fgm float64 `json:"fgm"`

	Fga float64 `json:"fga"`

	Fg3M float64 `json:"fg3m"`

	Fg3A float64 `json:"fg3a"`

	Ftm float64 `json:"ftm"`

	Fta float64 `json:"fta"`

	Min float64 `json:"min"`

	ProjectedGp int `json:"projected_gp"`

	Raw ProjectionRaw `json:"raw"`
}

// ProjectionRaw: What the row keeps in `raw`.
type ProjectionRaw struct {
	Version string `json:"version"`

	Games float64 `json:"games"`

	Team *string `json:"team"`

	// Per minute over the rest of the season.
	Rates StatLine `json:"rates"`

	// Per minute now, when the coefficients have it.
	Near *StoredNear `json:"near,omitzero"`

	// The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage.
	Timeline []json.RawMessage `json:"timeline"`

	Parts ProjectionParts `json:"parts"`

	Prior *string `json:"prior"`
}

// StoredNear: What he does per minute on the row's own day, counting half as much every
// `half_life_days` after it, where the season's rates take over.
type StoredNear struct {
	Rates StatLine `json:"rates"`

	HalfLifeDays float64 `json:"half_life_days"`
}

// ProjectionParts: What each part of the model read, kept on the stored row for the reasons shown
// later.
type ProjectionParts struct {
	GamesPlayed int `json:"games_played"`

	SeasonMinutes *float64 `json:"season_minutes"`

	RecentMinutes *float64 `json:"recent_minutes"`

	PriorMinutes *float64 `json:"prior_minutes"`

	PriorGames *float64 `json:"prior_games"`

	MissingSoFar *float64 `json:"missing_so_far"`

	MissingAhead *float64 `json:"missing_ahead"`

	Slope *float64 `json:"slope"`

	Streak int `json:"streak"`

	NotYetPlayed bool `json:"not_yet_played"`

	TeamGamesLeft int `json:"team_games_left"`

	Note *NotePart `json:"note,omitzero"`

	Known *KnownPart `json:"known,omitzero"`
}

// NotePart: The season note whose role part was priced.
type NotePart struct {
	ID int `json:"id"`

	Kind string `json:"kind"`

	Minutes *float64 `json:"minutes"`

	Usage *float64 `json:"usage"`

	// (YYYY-MM-DD)
	Until *string `json:"until"`

	DependsOn *int `json:"depends_on"`

	// His team's games it covers.
	Games float64 `json:"games"`

	// The last day it is more likely than not still holding. (YYYY-MM-DD)
	Through *string `json:"through"`
}

// KnownPart: What was known about his absence, and the note it was read from.
type KnownPart struct {
	OutNext bool `json:"out_next"`

	OutForSeason bool `json:"out_for_season"`

	// (YYYY-MM-DD)
	ReturnDate *string `json:"return_date"`

	Note *int `json:"note,omitzero"`
}

// TryRequest: One player, and the note to try on him.
type TryRequest struct {
	Season string `json:"season"`

	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// Whether "as he stands" reads the analyst's notes under the ones written by hand, as the projection
	// everybody is shown does once the analyst is live.
	AnalystNotes bool `json:"analyst_notes"`

	PlayerID int `json:"player_id"`

	// Left out: he is priced with no note at all.
	Note *TriedNote `json:"note,omitzero"`
}

// TriedNote: A season note as the data platform stores it, or as the projections editor would save it.
type TriedNote struct {
	// When it was saved, or would be, Eastern wall-clock time.
	Written string `json:"written"`

	// (YYYY-MM-DD)
	ReviewDate string `json:"review_date"`

	// Minutes a game while its role part holds.
	Minutes *float64 `json:"minutes,omitzero"`

	// His share of the offense against his usual one while it holds.
	Usage *float64 `json:"usage,omitzero"`

	// The season is written off.
	OutForSeason bool `json:"out_for_season"`

	// The likely first game back: out until then. (YYYY-MM-DD)
	ReturnDate *string `json:"return_date,omitzero"`

	// The minutes and usage hold through this day... (YYYY-MM-DD)
	UntilDate *string `json:"until_date,omitzero"`

	// ... or until this teammate plays again, whichever comes first.
	DependsOn *int `json:"depends_on,omitzero"`
}

// TryAnswer: One player before and after a note.
type TryAnswer struct {
	PlayerID int `json:"player_id"`

	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// As he stands this morning. None: the model does not project him (no game this season and no
	// preseason projection).
	Before *PreviewSide `json:"before"`

	// With the note in the request, or with none at all.
	After *PreviewSide `json:"after"`

	// How the tried note stands this morning. None: no note was tried.
	Standing *NoteStanding `json:"standing"`

	// How long reading the tables took, in milliseconds.
	ReadMs float64 `json:"read_ms"`

	// How long the build took, in milliseconds.
	BuildMs float64 `json:"build_ms"`
}

// PreviewSide: One side of a preview: the line in a game he plays, the games he is expected to play
// from the day on (unrounded), and the runs of alike games the two are averaged over.
type PreviewSide struct {
	// Per game over the rest of the season.
	Line StoredLine `json:"line"`

	// The games he is expected to play.
	Games float64 `json:"games"`

	// The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage.
	Timeline []json.RawMessage `json:"timeline"`
}

// StoredLine: The stored line: per game when he plays, minutes included.
type StoredLine struct {
	Pts float64 `json:"pts"`

	Reb float64 `json:"reb"`

	Ast float64 `json:"ast"`

	Stl float64 `json:"stl"`

	Blk float64 `json:"blk"`

	Tov float64 `json:"tov"`

	Fgm float64 `json:"fgm"`

	Fga float64 `json:"fga"`

	Fg3M float64 `json:"fg3m"`

	Fg3A float64 `json:"fg3a"`

	Ftm float64 `json:"ftm"`

	Fta float64 `json:"fta"`

	Min float64 `json:"min"`
}

// NoteStanding: How a note stands on a morning, as the editor shows it.
type NoteStanding struct {
	// `in_force`, `review_due` or `ended`.
	State string `json:"state"`

	// Its return date, or written-off season, still applies.
	Games bool `json:"games"`

	// Its minutes and usage still apply.
	Role bool `json:"role"`

	// Why a part, or all of it, no longer does.
	Reasons []string `json:"reasons"`
}

// ScoreRequest: A night to score, on the rows of one morning.
type ScoreRequest struct {
	// The morning the rows were stored on. (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// The night to judge them on: that day or a later one. (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// What a stat is worth in points.
	Weights map[string]float64 `json:"weights"`

	Players []ScoredPlayer `json:"players"`

	// Sent: the steps of every line are worked out too, which takes the morning's build seven times over.
	Steps *StepsOf `json:"steps,omitzero"`
}

// ScoredPlayer: One player whose team played that night: his stored row, and what he did.
type ScoredPlayer struct {
	PlayerID int `json:"player_id"`

	Line StoredLine `json:"line"`

	Raw ScoredRow `json:"raw"`

	Age *float64 `json:"age,omitzero"`

	Average *SeasonAverage `json:"average,omitzero"`

	// His box score. Left out: he did not play.
	Had *StoredLine `json:"had,omitzero"`
}

// ScoredRow: The parts of a row's `raw` that price a day, and what it says of the morning he was
// priced on. A stored row holds more, and older ones less: only the first three are always there.
type ScoredRow struct {
	Version string `json:"version"`

	Rates StatLine `json:"rates"`

	// The games ahead, in runs of alike ones: first day, last day, games, chance, minutes, usage.
	Timeline []json.RawMessage `json:"timeline"`

	Near *StoredNear `json:"near,omitzero"`

	Parts *ScoredParts `json:"parts,omitzero"`
}

// ScoredParts: How he stood that morning, from the row's `parts`.
type ScoredParts struct {
	// His games this season.
	GamesPlayed *int `json:"games_played,omitzero"`

	// His team's games he had missed in a row.
	Streak *int `json:"streak,omitzero"`
}

// SeasonAverage: His average so far this season, as of that morning.
type SeasonAverage struct {
	Games int `json:"games"`

	Line StoredLine `json:"line"`
}

// StepsOf: Which season's tables a morning is put together from when its inputs were not saved.
type StepsOf struct {
	Season string `json:"season"`
}

// ScoreAnswer: How the morning's projections did on the night.
type ScoreAnswer struct {
	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	// (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// What the rows were built with (`raw.version`): one, unless a morning was stored in parts.
	Versions []string `json:"versions"`

	Players int `json:"players"`

	Played int `json:"played"`

	Score NightScore `json:"score"`

	// What the lists of a line hold, in order.
	Figures []string `json:"figures"`

	// Null when they were not asked for, or could not be worked out (`no_steps` says why).
	Steps *NightSteps `json:"steps"`

	NoSteps *string `json:"no_steps"`

	// Every player sent, in the request's order.
	Nights []ScoredNight `json:"nights"`
}

// NightScore: A night's score.
type NightScore struct {
	Points Misses `json:"points"`

	Minutes Misses `json:"minutes"`

	// The line at the minutes he turned out to play: what it misses by per minute.
	PointsAtHisMinutes Misses `json:"points_at_his_minutes"`

	Stats map[string]Misses `json:"stats"`

	AgainstAverage map[string]AgainstAverage `json:"against_average"`

	Chance ChanceTotals `json:"chance"`

	ChanceBins []ChanceBin `json:"chance_bins"`

	Groups []ScoreGroup `json:"groups"`
}

// Misses: A measure summed over the lines it was read on: what was said, what happened, the size of
// each miss and its square.
type Misses struct {
	N int `json:"n"`

	Said float64 `json:"said"`

	Had float64 `json:"had"`

	Off float64 `json:"off"`

	Squared float64 `json:"squared"`
}

// AgainstAverage: The line and his season's average, over the same players.
type AgainstAverage struct {
	Said Misses `json:"said"`

	Average Misses `json:"average"`
}

// ChanceTotals: The chance to play summed: what was said, how many played, and the squared gaps.
type ChanceTotals struct {
	N int `json:"n"`

	Said float64 `json:"said"`

	Played int `json:"played"`

	Squared float64 `json:"squared"`
}

// ChanceBin: The chances said from `from` up to the next bin's.
type ChanceBin struct {
	From float64 `json:"from"`

	N int `json:"n"`

	Said float64 `json:"said"`

	Played int `json:"played"`

	Squared float64 `json:"squared"`
}

// ScoreGroup: The players alike in one way, and how the engine did on them.
type ScoreGroup struct {
	// `minutes` (said), `age`, `games` (played this season) or `missed` (in a row, that morning).
	By string `json:"by"`

	Key string `json:"key"`

	Points Misses `json:"points"`

	Minutes Misses `json:"minutes"`

	Chance ChanceTotals `json:"chance"`
}

// NightSteps: The night's lines after each step, summed over the players who played, a list of
// `figures` a step. Where the last step ends is today's model on that morning: what was said that day
// can differ.
type NightSteps struct {
	Steps []LineStep `json:"steps"`

	Said [][]float64 `json:"said"`

	// The squares of the misses left after it.
	Squared [][]float64 `json:"squared"`
}

// ScoredNight: One player's night, for the list of what was said and what happened.
type ScoredNight struct {
	PlayerID int `json:"player_id"`

	Chance float64 `json:"chance"`

	Minutes float64 `json:"minutes"`

	Points float64 `json:"points"`

	// Null: he did not play.
	HadMinutes *float64 `json:"had_minutes"`

	HadPoints *float64 `json:"had_points"`

	// The whole line, and what he did, in the order of the answer's `figures`.
	Line []float64 `json:"line"`

	Had []float64 `json:"had"`

	// The line after each of the answer's `steps`. Null: not asked for, or the morning has none for him.
	Steps [][]float64 `json:"steps"`
}

// StandingRequest: How some season notes stand on a morning. The data platform stores the notes and
// sends the ones it asks about; when each player last played is read here.
type StandingRequest struct {
	Season string `json:"season"`

	// The morning they are read on: a game of that day counts as played once it is over. (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	Notes []AskedNote `json:"notes"`
}

// AskedNote: A stored note to be told how it stands.
type AskedNote struct {
	PlayerID int `json:"player_id"`

	Note TriedNote `json:"note"`
}

// StandingAnswer: How the notes asked about stand, in the order they were asked about.
type StandingAnswer struct {
	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`

	Standings []NoteStanding `json:"standings"`
}

// StatusFitRequest: The samples of the last weeks to fit the chance behind each injury status on.
type StatusFitRequest struct {
	Samples []StatusSample `json:"samples"`
}

// StatusSample: One player on one game date: the status he had that morning, and whether he played.
type StatusSample struct {
	PlayerID int `json:"player_id"`

	// (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	Status string `json:"status"`

	Played bool `json:"played"`
}

// StatusFit: The chance behind each status, by role (`regular` and `other`), and how it did against
// the hand-set ones.
type StatusFit struct {
	// Role, then status, to the chance he plays. A status that too few had is not in it.
	Chances map[string]map[string]float64 `json:"chances"`

	// Role, then every status seen.
	Samples map[string]map[string]StatusSeen `json:"samples"`

	// The players it was scored on, and both scores on them: how far off the hand-set chances were, and
	// these. None: there was nobody to score it on.
	TestPlayers int `json:"test_players"`

	BrierFixed *float64 `json:"brier_fixed"`

	BrierFitted *float64 `json:"brier_fitted"`

	// It beat the hand-set chances, and there is a number in it: mornings may price on it.
	Adopted bool `json:"adopted"`
}

// StatusSeen: How many players had a status, and how many of them played.
type StatusSeen struct {
	Players int `json:"players"`

	Played int `json:"played"`
}

// RefitRequest: What a refit is asked with (`POST /v1/refit`): the facts of the seasons are in the
// tables.
type RefitRequest struct {
	// The seasons to fit on (`2023-24`), two or more.
	Seasons []string `json:"seasons"`

	// What each stat is worth in points: the scoreboard's points are counted in them. The fit itself
	// counts every stat alike.
	Weights map[string]float64 `json:"weights"`

	// The preseason projection's own coefficients: a past season's is made again on them.
	Preseason CoefficientsDoc `json:"preseason"`
}

// CoefficientsDoc: Everything fitted or chosen, as the data platform's coefficients file names it.
type CoefficientsDoc struct {
	Version string `json:"version"`

	// Bucket (`exp1`..`exp3`, `age22`..`age37`) -> a factor per stat and the minutes delta under `MPG`.
	// Anything else a step carries (the fit's sample size) is not read.
	Curve map[string]map[string]float64 `json:"curve"`

	GpBeta []float64 `json:"gp_beta"`

	Weights []float64 `json:"weights"`

	RegMinutes float64 `json:"reg_minutes"`

	RegGames float64 `json:"reg_games"`

	GpMean float64 `json:"gp_mean"`

	GpShrink float64 `json:"gp_shrink"`

	ESPNWeight float64 `json:"espn_weight"`

	RookieGpMean float64 `json:"rookie_gp_mean"`
}

// Refit: The model's numbers fitted again, and how they did on seasons they had not seen.
type Refit struct {
	// The coefficients this build of the engine carries. The version is worth something only as long as
	// the engine still carries these.
	Base string `json:"base"`

	// The coefficients that were live, which it started from and was held to.
	HeldTo string `json:"held_to"`

	// The coefficients it comes to, whole: the engine's own document, to be stored as it is.
	Weights json.RawMessage `json:"weights"`

	// Every number that moved, the furthest first.
	Moved []MovedNumber `json:"moved"`

	Seasons []string `json:"seasons"`

	// The nights priced on their own morning, and the lines of players who played on them.
	Nights int `json:"nights"`

	Lines int `json:"lines"`

	Verdict IdeaVerdict `json:"verdict"`

	// Whether it may go live: better at something, and worse at nothing and for no group of players by
	// more than 0.2%.
	Passes bool `json:"passes"`

	// Each season on the numbers the other seasons ask for, held to the live ones.
	Board []BoardMark `json:"board"`

	Groups []GroupMark `json:"groups"`
}

// MovedNumber: One number of the model that a refit moved.
type MovedNumber struct {
	// Where it sits in the coefficients: `minutes.half_life`.
	Name string `json:"name"`

	// In the coefficients it was held to.
	Was float64 `json:"was"`

	// In the ones it comes to.
	Now float64 `json:"now"`

	// How far that is, in steps: 1 is as far as the number could reasonably have been off by.
	Steps float64 `json:"steps"`
}

// BoardMark: One line of the board: an idea held to the model it was tried on.
type BoardMark struct {
	When BoardWhen `json:"when"`

	Figure BoardFigure `json:"figure"`

	// How the base and the idea read.
	Base float64 `json:"base"`

	Idea float64 `json:"idea"`

	// How much better the idea reads, as a share of the base: below 0 is worse.
	Gain float64 `json:"gain"`

	// How far luck alone moves that share: one standard error.
	Noise float64 `json:"noise"`

	// The seasons it is better in.
	Better int `json:"better"`

	// The seasons it is worse in. In one where it changes nothing it is neither.
	Worse int `json:"worse"`

	// How many seasons both were scored on.
	Seasons int `json:"seasons"`

	Reads BoardReads `json:"reads"`
}

// GroupMark: The morning's points again, for the players alike in one way (`scorecard::Group`).
type GroupMark struct {
	By string `json:"by"`

	Key string `json:"key"`

	// How the base and the idea read.
	Base float64 `json:"base"`

	Idea float64 `json:"idea"`

	// How much better the idea reads, as a share of the base: below 0 is worse.
	Gain float64 `json:"gain"`

	// How far luck alone moves that share: one standard error.
	Noise float64 `json:"noise"`

	// The seasons it is better in.
	Better int `json:"better"`

	// The seasons it is worse in. In one where it changes nothing it is neither.
	Worse int `json:"worse"`

	// How many seasons both were scored on.
	Seasons int `json:"seasons"`

	Reads BoardReads `json:"reads"`
}

// TrialRequest: What a trial is asked with (`POST /v1/refit/trial`): the facts of the nights are in
// the tables.
type TrialRequest struct {
	// The refit's number in `nba.model_versions`.
	Version int `json:"version"`

	// The season of the nights (`2026-27`).
	Season string `json:"season"`

	// The nights since it was made that are over. One whose morning was not saved is passed over.
	Nights []string `json:"nights"`

	// What each stat is worth in points: the points are counted in them.
	Weights map[string]float64 `json:"weights"`
}

// Trial: How a refit did beside the numbers in force.
type Trial struct {
	// The refit's coefficients, as the engine names them once they are in force.
	Version string `json:"version"`

	// The coefficients in force, which it was held to.
	HeldTo string `json:"held_to"`

	// The nights both were scored on, and how many it takes.
	Nights []string `json:"nights"`

	Takes int `json:"takes"`

	// The lines of players who played on them.
	Lines int `json:"lines"`

	// Points, minutes and the chance to play, each priced that morning. Empty after one night, which says
	// nothing of how far luck moves them.
	Board []BoardMark `json:"board"`

	Outcome TrialOutcome `json:"outcome"`
}

// RerunRequest: Why the engine is asked to price again. gofer's event bus sends the events it is for,
// and a durable flow says only that it asks. Every call is answered alike (a new stored morning is
// built and compared, anything else reruns on the day as it stands), so what is sent is only counted
// and named in the log.
type RerunRequest struct {
	// Whose prices: each sport has its own tables and its own state. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	Trigger *string `json:"trigger,omitzero"`

	Events []RerunEvent `json:"events,omitzero"`
}

// RerunEvent: An event a rerun is for, by its kind.
type RerunEvent struct {
	Kind *string `json:"kind,omitzero"`
}

// RerunAnswer: What came of asking the engine to price again.
type RerunAnswer struct {
	// Whether the engine has new prices to answer from. gofer has the night's kept when it does.
	NewPrices bool `json:"new_prices"`

	// Why nothing was done: the engine is off.
	Skipped *string `json:"skipped,omitzero"`

	Refreshed Refreshed `json:"refreshed,omitzero"`

	// The state the engine answers from now.
	State *StateRef `json:"state,omitzero"`

	// How many events were sent.
	Events int `json:"events"`

	Ms *float64 `json:"ms,omitzero"`
}

// RefreshedMorning: A newly stored morning, built beside it and compared (`matched` false when the day
// had already turned past it: nothing to compare).
type RefreshedMorning struct {
	// Always "morning".
	Outcome string `json:"outcome"`

	Matched bool `json:"matched"`
}

// RefreshedRerun: Rebuilt from what the tables hold now: `players` rows moved, `teams` had nights or
// opponents change, or the day turned (`as_of`).
type RefreshedRerun struct {
	// Always "rerun".
	Outcome string `json:"outcome"`

	Players int `json:"players"`

	Teams []string `json:"teams"`

	// (YYYY-MM-DD)
	AsOf string `json:"as_of"`
}

// RefreshedUnchanged: Rebuilt, and nothing moved: no new state.
type RefreshedUnchanged struct {
	// Always "unchanged".
	Outcome string `json:"outcome"`
}

// RefreshedReplaced: The stored snapshot was being replaced while it was read: nothing built (ask
// again).
type RefreshedReplaced struct {
	// Always "replaced".
	Outcome string `json:"outcome"`
}

// RefreshedNoSnapshot: No snapshot stored yet, so nothing to build on.
type RefreshedNoSnapshot struct {
	// Always "no_snapshot".
	Outcome string `json:"outcome"`
}

// ExperimentsRequest: Nothing to say: the whole list is the answer.
type ExperimentsRequest struct {
}

// ExperimentsAnswer: Every idea and every run.
type ExperimentsAnswer struct {
	// The coefficients this build prices on.
	Model string `json:"model"`

	// In the order of the file.
	Ideas []ListedIdea `json:"ideas"`

	Earlier []EarlierIdea `json:"earlier"`
}

// ListedIdea: One idea as the route tells it.
type ListedIdea struct {
	ID string `json:"id"`

	Name string `json:"name"`

	// What a live part is called inside its step, the step, and the piece of the coefficients' version
	// that changed when it was adopted (`near` for `near-2026-12-20`).
	Short *string `json:"short"`

	Why string `json:"why"`

	Kind IdeaKind `json:"kind"`

	Step *LineStep `json:"step"`

	Part *string `json:"part"`

	// (YYYY-MM-DD)
	Since *string `json:"since"`

	Aim IdeaAim `json:"aim"`

	Needs *string `json:"needs"`

	// The sets of values a run tries.
	Variants int `json:"variants"`

	// The newest first.
	Runs []IdeaRun `json:"runs"`
}

// IdeaRun: One run of an idea.
type IdeaRun struct {
	Idea string `json:"idea"`

	// (YYYY-MM-DD)
	On string `json:"on"`

	// The coefficients it was held to.
	Model string `json:"model"`

	Seasons []string `json:"seasons"`

	// The nights priced on their own morning, and the lines of players who played on them.
	Nights int `json:"nights"`

	Lines int `json:"lines"`

	// The sets of values it was tried with.
	Variants int `json:"variants"`

	// The best of them over every season: what would go live.
	Values map[string]float64 `json:"values"`

	// The seasons whose values, picked on all the others, were those too.
	Agreed int `json:"agreed"`

	Verdict IdeaVerdict `json:"verdict"`

	// Each season on the values the other seasons picked.
	Board []BoardMark `json:"board"`

	Groups []GroupMark `json:"groups"`
}

// EarlierIdea: An idea measured before the scoreboard: a correction to the next game's line, sized on
// the seasons before the one it was scored on.
type EarlierIdea struct {
	Group string `json:"group"`

	Name string `json:"name"`

	// How much smaller the typical miss was with it, as a share, and the range luck leaves.
	Gain float64 `json:"gain"`

	Low float64 `json:"low"`

	High float64 `json:"high"`
}

// PreseasonRequest: The whole question: the season ahead by the year it starts in, and every fact the
// model reads. The order of `history` is kept: players as they first appear, each one's seasons as
// sent.
type PreseasonRequest struct {
	Target int `json:"target"`

	Coefficients CoefficientsDoc `json:"coefficients"`

	History []HistoryRow `json:"history"`

	ESPN []ESPNLine `json:"espn"`

	Adjustments []Adjustment `json:"adjustments"`

	// Who is in the league now. A retired player keeps his history and gets no projection.
	Roster []int `json:"roster"`
}

// HistoryRow: One regular season's totals for a player (`nba.player_history`), as sent.
type HistoryRow struct {
	PlayerID int `json:"player_id"`

	// The year the season starts in.
	Season int `json:"season"`

	Gp int `json:"gp"`

	Minutes float64 `json:"minutes"`

	// The line's stats plus `dd2` and `td3`; one left out is 0.
	Totals map[string]float64 `json:"totals"`

	Age *float64 `json:"age,omitzero"`

	// The year he entered the league.
	FromYear *int `json:"from_year,omitzero"`
}

// ESPNLine: ESPN's projection for the target season, per game.
type ESPNLine struct {
	PlayerID int `json:"player_id"`

	// The twelve stats of a stored line; one left out is 0.
	PerGame map[string]float64 `json:"per_game"`

	Minutes *float64 `json:"minutes,omitzero"`

	Games *float64 `json:"games,omitzero"`
}

// Adjustment: A curated change, already resolved to numbers by the caller.
type Adjustment struct {
	PlayerID int `json:"player_id"`

	// The stored row's id; none for a change being tried.
	ID *int `json:"id,omitzero"`

	Minutes *float64 `json:"minutes,omitzero"`

	Games *float64 `json:"games,omitzero"`

	// The games his team plays on or after his return date, when one is set.
	GamesAvailable *float64 `json:"games_available,omitzero"`

	Usage *float64 `json:"usage,omitzero"`

	// Multipliers on single stats of the line. Left out, it reads as {}.
	Rates map[string]float64 `json:"rates,omitzero"`
}

// PreseasonAnswer: The whole answer. `players` and `skipped` are, between them, the roster asked
// about, each player once: a caller can tell a whole answer from a part of one without the model.
type PreseasonAnswer struct {
	Target int `json:"target"`

	// The coefficients' version: every stored row carries it.
	Version string `json:"version"`

	Players []PreseasonPlayer `json:"players"`

	Skipped []int `json:"skipped"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// PreseasonPlayer: One player of the answer: his three stages, and what the published one was built
// from.
type PreseasonPlayer struct {
	PlayerID int `json:"player_id"`

	Statistical *PreseasonLine `json:"statistical"`

	Blended PreseasonLine `json:"blended"`

	Final PreseasonLine `json:"final"`

	Age *float64 `json:"age"`

	Seasons []int `json:"seasons"`

	ESPNWeight *float64 `json:"espn_weight"`

	AdjustmentID *int `json:"adjustment_id"`
}

// PreseasonLine: A stage as it is answered: the figures unrounded, the line's stats under their names.
type PreseasonLine struct {
	Minutes float64 `json:"minutes"`

	Games float64 `json:"games"`

	// Each stat a game, by its name.
	PerGame map[string]float64 `json:"per_game"`

	// Double-doubles a game.
	DdRate float64 `json:"dd_rate"`

	// Triple-doubles a game.
	TdRate float64 `json:"td_rate"`
}

// WeekRequest: One team's week: its facts and the what-ifs asked of them.
type WeekRequest struct {
	// Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null},
	// "live": null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
	Facts *WeekFacts `json:"facts,omitzero"`

	// Left out, it reads as {"view_day": null, "mode": "espn", "staged": {}, "dropping": [], "incoming":
	// [], "held": []}.
	Ask *WeekAsk `json:"ask,omitzero"`

	// Also lay the week out for the terminal.
	Terminal *TerminalAsk `json:"terminal,omitzero"`

	// The market's free agents for the week: with `market`, the terminal's layout names them among its
	// players (`marketReady`), for an `add` to name. Left out, it reads as [].
	Pool []MarketFreeAgent `json:"pool,omitzero"`

	Market bool `json:"market"`
}

// WeekFacts: Everything the week reads: the matchup's days, tonight's live overlay (or the plain
// matchup when live could not answer), ESPN's board for today and for each later day, and our
// verdicts.
type WeekFacts struct {
	// The sport the league plays; basketball when it isn't said. Read for a week with no board: a board
	// says its own. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// `GET /matchups/week/{team}`: every day of the period for both sides. Left out, it reads as
	// {"matchup_period": 0, "days": [], "final": null}.
	Week *WeeklyMatchup `json:"week,omitzero"`

	// `GET /matchups/live/{team}`: both rosters with tonight's box scores and the official score.
	Live *Matchup `json:"live,omitzero"`

	// `GET /matchups/current/{team}`: the same rosters without the live overlay, read only when live
	// failed.
	Matchup *Matchup `json:"matchup,omitzero"`

	// ESPN's board for each day by day index (`GET /teams/{team}/lineup`, today's and the later days');
	// None for a day not read. Omitted (Yahoo, the demo): today's roster stands for every day.
	Boards []*LineupState `json:"boards,omitzero"`

	// The day index of ESPN's today, when it falls in this week: its board anchors the lineup (slots,
	// eligibility). Without it, the first day read does.
	TodayDay *int `json:"today_day,omitzero"`

	// Our availability verdicts on both rosters over the days left. Left out, it reads as [].
	Verdicts []Verdict `json:"verdicts,omitzero"`
}

// WeeklyMatchup: Every day of the matchup period, for both sides.
type WeeklyMatchup struct {
	MatchupPeriod int `json:"matchup_period"`

	// Left out, it reads as [].
	Days []DailyMatchup `json:"days,omitzero"`

	// How a finished week ended: its names, scores and categories, with no live or current matchup.
	Final *WeekFinal `json:"final,omitzero"`
}

// DailyMatchup: One day of the matchup, for both sides.
type DailyMatchup struct {
	// YYYY-MM-DD
	Date string `json:"date"`

	// "past", "today" or "future".
	DayType string `json:"day_type"`

	// "Mon"
	DayOfWeek string `json:"day_of_week"`

	DayIndex int `json:"day_index"`

	// Left out, it reads as {"team_name": "", "total_fpts": null, "roster": [], "roster_source": null}.
	YourTeam *DailyTeam `json:"your_team,omitzero"`

	// Left out, it reads as {"team_name": "", "total_fpts": null, "roster": [], "roster_source": null}.
	OpponentTeam *DailyTeam `json:"opponent_team,omitzero"`
}

// DailyTeam: One side's day.
type DailyTeam struct {
	TeamName string `json:"team_name"`

	TotalFpts *float64 `json:"total_fpts,omitzero"`

	// Left out, it reads as [].
	Roster []DayEntry `json:"roster,omitzero"`

	// "snapshot", "provider_history" or "current".
	RosterSource *string `json:"roster_source,omitzero"`
}

// DayEntry: One player on one side's day: a finished day's box score (`had_game`) or a later day's
// schedule (`has_game`). Both kinds share this one shape; `had_game` tells them apart.
type DayEntry struct {
	PlayerID int `json:"player_id"`

	// The id our own tables know him by: his NBA id, or in football his ESPN one.
	NBAPlayerID *int `json:"nba_player_id,omitzero"`

	Name string `json:"name"`

	Team string `json:"team"`

	Position string `json:"position"`

	// Set on a finished day's entry only.
	HadGame *bool `json:"had_game,omitzero"`

	LineupSlotID *int `json:"lineup_slot_id,omitzero"`

	InjuryStatus *string `json:"injury_status,omitzero"`

	Fpts *float64 `json:"fpts,omitzero"`

	Pts *float64 `json:"pts,omitzero"`

	Reb *float64 `json:"reb,omitzero"`

	Ast *float64 `json:"ast,omitzero"`

	Stl *float64 `json:"stl,omitzero"`

	Blk *float64 `json:"blk,omitzero"`

	Tov *float64 `json:"tov,omitzero"`

	Min *float64 `json:"min,omitzero"`

	Fgm *float64 `json:"fgm,omitzero"`

	Fga *float64 `json:"fga,omitzero"`

	Fg3M *float64 `json:"fg3m,omitzero"`

	Fg3A *float64 `json:"fg3a,omitzero"`

	Ftm *float64 `json:"ftm,omitzero"`

	Fta *float64 `json:"fta,omitzero"`

	// His box score in a sport other than basketball: "pass_yds", "rush_td".
	Stats map[string]float64 `json:"stats,omitzero"`

	// Set on a later day's entry only.
	HasGame *bool `json:"has_game,omitzero"`

	Opponent *string `json:"opponent,omitzero"`

	GameTimeEt *string `json:"game_time_et,omitzero"`

	// YYYY-MM-DD: the date his game is on, where a day covers more than one. None: the day's own.
	GameDate *string `json:"game_date,omitzero"`

	// What the day holds for him in a slot for each kind of player, from an asker whose players no model
	// knows: the sample week's. Empty: the sport's model is asked.
	Holds []DayHeld `json:"holds,omitzero"`
}

// DayHeld: What a day holds for a player in a slot for one kind of player.
type DayHeld struct {
	// The kind of player the slot is for, by its place among his sport's: 0 a hitter, 1 a pitcher.
	Kind int `json:"kind"`

	// What a game of his is worth there, and how many he is expected to play.
	Value float64 `json:"value"`

	Chance float64 `json:"chance"`

	// The chance that he starts, for a pitcher.
	Starts float64 `json:"starts"`
}

// WeekFinal: A finished week's result.
type WeekFinal struct {
	YourTeamName string `json:"your_team_name"`

	OpponentTeamName string `json:"opponent_team_name"`

	YourScore float64 `json:"your_score"`

	OpponentScore float64 `json:"opponent_score"`

	// "points" or "categories".
	ScoringFormat string `json:"scoring_format"`

	CategoryComparison *CategoryComparison `json:"category_comparison,omitzero"`
}

// CategoryComparison: The matchup's categories, side against side.
type CategoryComparison struct {
	// Left out, it reads as [].
	Items []CategoryItem `json:"items,omitzero"`
}

// CategoryItem: One category, side against side.
type CategoryItem struct {
	Key string `json:"key"`

	Label string `json:"label"`

	You float64 `json:"you"`

	Opp float64 `json:"opp"`

	HigherIsBetter bool `json:"higher_is_better"`

	IsRate bool `json:"is_rate"`
}

// Matchup: `/matchups/live` or `/matchups/current`: both rosters, live's rows carrying tonight's box
// score.
type Matchup struct {
	// Left out, it reads as {"team_name": "", "current_score": null, "roster": []}.
	YourTeam *MatchupTeam `json:"your_team,omitzero"`

	// Left out, it reads as {"team_name": "", "current_score": null, "roster": []}.
	OpponentTeam *MatchupTeam `json:"opponent_team,omitzero"`

	// Live only: the one day its box scores are from, or in football any date of their week.
	GameDate *string `json:"game_date,omitzero"`

	ScoringFormat *string `json:"scoring_format,omitzero"`

	CategoryComparison *CategoryComparison `json:"category_comparison,omitzero"`

	// The most of a stat a side may use in it, and the least of one it has to reach: a baseball league's
	// starts and innings. None where the league has none.
	Limit *MatchupLimit `json:"limit,omitzero"`

	Minimum *MatchupMinimum `json:"minimum,omitzero"`
}

// MatchupTeam: One side of the matchup.
type MatchupTeam struct {
	TeamName string `json:"team_name"`

	CurrentScore *float64 `json:"current_score,omitzero"`

	// Left out, it reads as [].
	Roster []MatchupPlayer `json:"roster,omitzero"`

	// A category league: its totals so far.
	Categories *SideTotals `json:"categories,omitzero"`
}

// MatchupPlayer: A player on a side's roster.
type MatchupPlayer struct {
	PlayerID int `json:"player_id"`

	NBAPlayerID *int `json:"nba_player_id,omitzero"`

	Name string `json:"name"`

	Team string `json:"team"`

	Position string `json:"position"`

	LineupSlot *string `json:"lineup_slot,omitzero"`

	AvgPoints *float64 `json:"avg_points,omitzero"`

	InjuryStatus *string `json:"injury_status,omitzero"`

	Live *LiveStats `json:"live,omitzero"`
}

// LiveStats: A player's box score tonight.
type LiveStats struct {
	LiveFpts float64 `json:"live_fpts"`

	LivePts float64 `json:"live_pts"`

	LiveReb float64 `json:"live_reb"`

	LiveAst float64 `json:"live_ast"`

	LiveStl float64 `json:"live_stl"`

	LiveBlk float64 `json:"live_blk"`

	LiveTov float64 `json:"live_tov"`

	LiveMin float64 `json:"live_min"`

	LiveFgm float64 `json:"live_fgm"`

	LiveFga float64 `json:"live_fga"`

	LiveFg3M float64 `json:"live_fg3m"`

	LiveFg3A *float64 `json:"live_fg3a,omitzero"`

	LiveFtm float64 `json:"live_ftm"`

	LiveFta float64 `json:"live_fta"`

	// His box score in a sport other than basketball, as `DayEntry` has it.
	Stats map[string]float64 `json:"stats,omitzero"`

	// 1 scheduled, 2 in progress, 3 final.
	GameStatus int `json:"game_status"`

	Period *int `json:"period,omitzero"`

	GameClock *string `json:"game_clock,omitzero"`

	// On the court when his game was last read.
	OnCourt bool `json:"on_court"`
}

// MatchupLimit: The most of a stat each side may use in the matchup (`limits::Limit`).
type MatchupLimit struct {
	Stat string `json:"stat"`

	Label string `json:"label"`

	Most float64 `json:"most"`

	// Left out, it reads as {"before": 0.0, "today": 0.0}.
	You *StatUse `json:"you,omitzero"`

	// Left out, it reads as {"before": 0.0, "today": 0.0}.
	Opponent *StatUse `json:"opponent,omitzero"`
}

// StatUse: What a side has used of a stat its league limits.
type StatUse struct {
	// On the matchup's days before today.
	Before float64 `json:"before"`

	Today float64 `json:"today"`
}

// MatchupMinimum: The least of a stat each side has to reach in the matchup (`limits::Minimum`).
type MatchupMinimum struct {
	Stat string `json:"stat"`

	Label string `json:"label"`

	Least float64 `json:"least"`

	// What each side has so far.
	You float64 `json:"you"`

	Opponent float64 `json:"opponent"`

	// The categories a side that ends short of it loses. Left out, it reads as [].
	Loses []string `json:"loses,omitzero"`
}

// LineupState: ESPN's lineup for one day.
type LineupState struct {
	// The sport whose slot ids it is in; basketball when it isn't said. Left out, it reads as "nba".
	Sport *Sport `json:"sport,omitzero"`

	// The ESPN day this board is for.
	NBADate *string `json:"nba_date,omitzero"`

	ScoringPeriodID *int `json:"scoring_period_id,omitzero"`

	// The first tip on the whole slate that day ("19:00", Eastern).
	FirstGameTimeEt *string `json:"first_game_time_et,omitzero"`

	// YYYY-MM-DD: the date that tip is on, where a day covers more than one. None: the board's own.
	FirstGameDate *string `json:"first_game_date,omitzero"`

	// Whether ESPN takes changes for this team now, and why it doesn't.
	CanWrite bool `json:"can_write"`

	WriteBlockedReason *string `json:"write_blocked_reason,omitzero"`

	// Id-keyed ("11": 3). Left out, it reads as {}.
	SlotCounts map[string]int `json:"slot_counts,omitzero"`

	// Ordered rows for rendering. Left out, it reads as [].
	Slots []LineupSlotDef `json:"slots,omitzero"`

	// Left out, it reads as [].
	Players []LineupPlayer `json:"players,omitzero"`

	// ESPN's version of the board's seating: a write made on it names it, and ESPN refuses one made on a
	// board that moved since. Absent from the desk's sample and from boards made in tests.
	RosterVersion *string `json:"roster_version,omitzero"`
}

// LineupSlotDef: One kind of lineup slot, and how many there are.
type LineupSlotDef struct {
	SlotID int `json:"slot_id"`

	Slot string `json:"slot"`

	Count int `json:"count"`
}

// LineupPlayer: A player on the board, and the slot he is in.
type LineupPlayer struct {
	PlayerID int `json:"player_id"`

	NBAPlayerID *int `json:"nba_player_id,omitzero"`

	Name string `json:"name"`

	Team string `json:"team"`

	LineupSlotID int `json:"lineup_slot_id"`

	// Left out, it reads as [].
	EligibleSlotIds []int `json:"eligible_slot_ids,omitzero"`

	Injured bool `json:"injured"`

	InjuryStatus *string `json:"injury_status,omitzero"`

	HasGameToday bool `json:"has_game_today"`

	Opponent *string `json:"opponent,omitzero"`

	GameTimeEt *string `json:"game_time_et,omitzero"`

	// YYYY-MM-DD: the date his game is on, where a day covers more than one. None: the board's own.
	GameDate *string `json:"game_date,omitzero"`

	GameStarted bool `json:"game_started"`

	// He can't be moved: his game has started, or ESPN locked him.
	Locked bool `json:"locked"`

	AvgPoints float64 `json:"avg_points"`

	LiveSeason *float64 `json:"live_season,omitzero"`

	LiveNight *float64 `json:"live_night,omitzero"`
}

// Verdict: Our verdict on one player's game (`schemas/availability.py`).
type Verdict struct {
	NBAPlayerID int `json:"nba_player_id"`

	// YYYY-MM-DD: the game's own date, or the lineup day it falls in.
	GameDate string `json:"game_date"`

	// out, doubtful, questionable, day_to_day, probable or available.
	Verdict string `json:"verdict"`

	DecidedBy *string `json:"decided_by,omitzero"`

	Reason *string `json:"reason,omitzero"`

	ExpectedReturn *string `json:"expected_return,omitzero"`

	// ISO instant.
	ChangedAt *string `json:"changed_at,omitzero"`
}

// WeekAsk: The desk's what-ifs, kept apart from the facts so a caller holding the facts can ask again
// with new ones. All empty: the week as ESPN holds it.
type WeekAsk struct {
	// The day the roster column describes; default: today (the last day once the period is over).
	ViewDay *int `json:"view_day,omitzero"`

	// Left out, it reads as "espn".
	Mode *LineupMode `json:"mode,omitzero"`

	// Each day's staged moves (day index -> player id -> slot id), on that day's board as it stands once
	// the staged drops have gone. Left out, it reads as {}.
	Staged map[int]map[int]int `json:"staged,omitzero"`

	// Players staged to drop, each gone from his day on. Left out, it reads as [].
	Dropping []StagedDrop `json:"dropping,omitzero"`

	// A previewed add, or a stream lane's chain of them (every stretch replaces the same player). Left
	// out, it reads as [].
	Incoming []PreviewedAdd `json:"incoming,omitzero"`

	// Days autoslot planned whole. Left out, it reads as [].
	Held []int `json:"held,omitzero"`
}

// StagedDrop: A player staged to drop, gone from `from` (a day index) on.
type StagedDrop struct {
	ID int `json:"id"`

	From int `json:"from"`
}

// PreviewedAdd: A free agent previewed in place of a rostered player (one stretch of a stream lane's
// chain).
type PreviewedAdd struct {
	Player SourcePlayerIn `json:"player"`

	// The rostered player he would replace.
	Replaces int `json:"replaces"`

	// The first day the swap applies (a pickup scheduled ahead); None: an add made now.
	From *int `json:"from,omitzero"`

	// The day he leaves again (exclusive), for one stretch of a lane; None: he stays.
	Until *int `json:"until,omitzero"`

	// Left out, it reads as "best".
	Takes *PreviewedSeat `json:"takes,omitzero"`
}

// SourcePlayerIn: One player over the week.
type SourcePlayerIn struct {
	// The provider's id (ESPN's).
	ID int `json:"id"`

	Name string `json:"name"`

	Team string `json:"team"`

	NBAID *int `json:"nbaId,omitzero"`

	// Projected points per game.
	Avg float64 `json:"avg"`

	// His price on each day index where the engine has one (off that day's board); a day without one
	// reads `avg`.
	DayAvg []*float64 `json:"dayAvg,omitzero"`

	// His rest-of-season price, when priced.
	Season *float64 `json:"season,omitzero"`

	Injury *string `json:"injury,omitzero"`

	// Active slot ids he may fill (used when there is no board).
	Eligible []int `json:"eligible"`

	// One entry per day index; None = no game.
	Games []*DayGameIn `json:"games"`
}

// DayGameIn: A player's game on one day.
type DayGameIn struct {
	// "@ LAL" / "vs HOU", when known.
	Opp *string `json:"opp,omitzero"`

	// "19:30" ET, when known.
	Time *string `json:"time,omitzero"`

	// YYYY-MM-DD: the date it is on, where a lineup day covers more than one. None: the day's own.
	Date *string `json:"date,omitzero"`

	Status GameStatus `json:"status"`

	// Final or in-progress fantasy points; None before tip.
	Fpts *float64 `json:"fpts,omitzero"`

	// In progress: "Q3 4:12".
	Clock *string `json:"clock,omitzero"`

	// In progress: he is on the court, as of the last read of his game. Left out when he isn't.
	OnCourt *bool `json:"onCourt,omitzero"`

	// Share of the game still to play: 1 before tip, 0 at the final.
	Remaining float64 `json:"remaining"`

	// Ruled out for this game: our verdict when we hold one, else ESPN's status.
	Out bool `json:"out"`

	Line *BoxScoreIn `json:"line,omitzero"`

	// A category league, a game that isn't over: what he is expected to record in all of it
	// (`week::expected`).
	Expected *BoxScoreIn `json:"expected,omitzero"`

	// The chance that he starts it, for a pitcher in line to.
	Starts *float64 `json:"starts,omitzero"`

	// His team plays, and he isn't expected to: a starting pitcher between two turns.
	Rests *bool `json:"rests,omitzero"`

	Ruling *RulingIn `json:"ruling,omitzero"`
}

// BoxScoreIn: One game's box score (final or so far). The columns are basketball's: in any other sport
// they are 0 and the score is in `stats`.
type BoxScoreIn struct {
	Min *float64 `json:"min,omitzero"`

	Pts float64 `json:"pts"`

	Reb float64 `json:"reb"`

	Ast float64 `json:"ast"`

	Stl float64 `json:"stl"`

	Blk float64 `json:"blk"`

	Tov float64 `json:"tov"`

	Fgm float64 `json:"fgm"`

	Fga float64 `json:"fga"`

	Ftm float64 `json:"ftm"`

	Fta float64 `json:"fta"`

	Fg3M float64 `json:"fg3m"`

	// By the sport's stat keys: "pass_yds", "rush_td". Basketball's has only what a category league
	// scores that has no column: the threes tried ("fg3a") behind its 3P%.
	Stats map[string]float64 `json:"stats,omitzero"`
}

// RulingIn: Our verdict on a player's game, with what decided it.
type RulingIn struct {
	Verdict string `json:"verdict"`

	DecidedBy *string `json:"decidedBy,omitzero"`

	Reason *string `json:"reason,omitzero"`

	ExpectedReturn *string `json:"expectedReturn,omitzero"`

	ChangedAt *string `json:"changedAt,omitzero"`
}

// TerminalAsk: Who the layout is for: the team as our app names it, and the reader's time zone.
type TerminalAsk struct {
	TeamID int `json:"team_id"`

	TeamName string `json:"team_name"`

	// IANA zone ("America/Chicago"); ET when missing or unknown.
	Tz *string `json:"tz,omitzero"`
}

// MarketFreeAgent: A free agent as the backend's search gives him (`StreamerPlayerResp`).
type MarketFreeAgent struct {
	PlayerID int `json:"player_id"`

	NBAPlayerID *int `json:"nba_player_id,omitzero"`

	Name string `json:"name"`

	Team string `json:"team"`

	// Left out, it reads as [].
	ValidPositions []string `json:"valid_positions,omitzero"`

	InjuryStatus *string `json:"injury_status,omitzero"`

	// "free_agent" or "waivers".
	AcquisitionStatus *string `json:"acquisition_status,omitzero"`

	AvgPointsLastN *float64 `json:"avg_points_last_n,omitzero"`

	AvgPointsSeason float64 `json:"avg_points_season"`

	// The days left in the period he plays, by day index. Left out, it reads as [].
	GameDays []int `json:"game_days,omitzero"`

	// His expected points on each of `game_days`, where the engine prices him.
	LiveValues []float64 `json:"live_values,omitzero"`

	GamesRemaining int `json:"games_remaining"`

	// What each of `game_days` holds for him, where the asker knows it better than the sport's model
	// does.
	Holds [][]DayHeld `json:"holds,omitzero"`
}

// WeekAnswer: The matchup's week, worked out.
type WeekAnswer struct {
	Source WeekSource `json:"source"`

	Grid WeekGrid `json:"grid"`

	Terminal *TeamWeek `json:"terminal,omitzero"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// WeekSource: The week's players and days: who is on each roster each day, and each player's game each
// day.
type WeekSource struct {
	// The sport whose slot ids it is in; left out when it is basketball's.
	Sport *Sport `json:"sport,omitzero"`

	Period int `json:"period"`

	Days []WeekDay `json:"days"`

	TodayIndex *int `json:"todayIndex"`

	You SourceSide `json:"you"`

	Opp SourceSide `json:"opp"`

	// Your roster as it stands now.
	Mine []SourcePlayer `json:"mine"`

	// The opponent's roster as it stands now.
	Opponents []SourceOpponent `json:"opponents"`

	// The API's totals for finished days.
	PastTotals DailyPointsPerSide `json:"pastTotals"`

	// Each finished day's lineup as it stood, per side, when on record.
	PastLineups DailyLineupsPerSide `json:"pastLineups"`

	// Players on a finished day's lineup who have left the roster since.
	Gone GonePlayers `json:"gone"`

	// Players on a later day's ESPN roster who aren't on today's.
	Arriving []SourcePlayer `json:"arriving"`

	// Who is on the roster each day as ESPN holds it (None: a day played or not read). Omitted: today's
	// roster stands for every day.
	OnRoster [][]int `json:"onRoster"`

	// Active lineup spots, for teams with no board.
	ActiveSlotCount int `json:"activeSlotCount"`

	// "points" or "categories".
	Format string `json:"format"`

	Categories []MatchupCategory `json:"categories"`

	WeekCategories []WeekCategory `json:"weekCategories"`
}

// WeekDay: One day of the week.
type WeekDay struct {
	Index int `json:"index"`

	// YYYY-MM-DD
	Date string `json:"date"`

	// "Tue"
	Dow string `json:"dow"`

	Kind DayKind `json:"kind"`
}

// SourceSide: A side's name and its score so far.
type SourceSide struct {
	Name string `json:"name"`

	Current *float64 `json:"current"`
}

// SourcePlayer: One player over the week.
type SourcePlayer struct {
	// The provider's id (ESPN's).
	ID int `json:"id"`

	Name string `json:"name"`

	Team string `json:"team"`

	NBAID *int `json:"nbaId"`

	// Projected points per game.
	Avg float64 `json:"avg"`

	// His price on each day index where the engine has one (off that day's board); a day without one
	// reads `avg`.
	DayAvg []*float64 `json:"dayAvg,omitzero"`

	// His rest-of-season price, when priced.
	Season *float64 `json:"season"`

	Injury *string `json:"injury"`

	// Active slot ids he may fill (used when there is no board).
	Eligible []int `json:"eligible"`

	// One entry per day index; None = no game.
	Games []*DayGame `json:"games"`
}

// DayGame: A player's game on one day.
type DayGame struct {
	// "@ LAL" / "vs HOU", when known.
	Opp *string `json:"opp"`

	// "19:30" ET, when known.
	Time *string `json:"time"`

	// YYYY-MM-DD: the date it is on, where a lineup day covers more than one. None: the day's own.
	Date *string `json:"date,omitzero"`

	Status GameStatus `json:"status"`

	// Final or in-progress fantasy points; None before tip.
	Fpts *float64 `json:"fpts"`

	// In progress: "Q3 4:12".
	Clock *string `json:"clock"`

	// In progress: he is on the court, as of the last read of his game. Left out when he isn't.
	OnCourt *bool `json:"onCourt,omitzero"`

	// Share of the game still to play: 1 before tip, 0 at the final.
	Remaining float64 `json:"remaining"`

	// Ruled out for this game: our verdict when we hold one, else ESPN's status.
	Out bool `json:"out"`

	Line *BoxScore `json:"line,omitzero"`

	// A category league, a game that isn't over: what he is expected to record in all of it
	// (`week::expected`).
	Expected *BoxScore `json:"expected,omitzero"`

	// The chance that he starts it, for a pitcher in line to.
	Starts *float64 `json:"starts,omitzero"`

	// His team plays, and he isn't expected to: a starting pitcher between two turns.
	Rests *bool `json:"rests,omitzero"`

	Ruling *Ruling `json:"ruling,omitzero"`
}

// BoxScore: One game's box score (final or so far). The columns are basketball's: in any other sport
// they are 0 and the score is in `stats`.
type BoxScore struct {
	Min *float64 `json:"min"`

	Pts float64 `json:"pts"`

	Reb float64 `json:"reb"`

	Ast float64 `json:"ast"`

	Stl float64 `json:"stl"`

	Blk float64 `json:"blk"`

	Tov float64 `json:"tov"`

	Fgm float64 `json:"fgm"`

	Fga float64 `json:"fga"`

	Ftm float64 `json:"ftm"`

	Fta float64 `json:"fta"`

	Fg3M float64 `json:"fg3m"`

	// By the sport's stat keys: "pass_yds", "rush_td". Basketball's has only what a category league
	// scores that has no column: the threes tried ("fg3a") behind its 3P%.
	Stats map[string]float64 `json:"stats,omitzero"`
}

// Ruling: Our verdict on a player's game, with what decided it.
type Ruling struct {
	Verdict string `json:"verdict"`

	DecidedBy *string `json:"decidedBy"`

	Reason *string `json:"reason"`

	ExpectedReturn *string `json:"expectedReturn"`

	ChangedAt *string `json:"changedAt"`
}

// SourceOpponent: One of the opponent's players over the week.
type SourceOpponent struct {
	ID int `json:"id"`

	Name string `json:"name"`

	Avg float64 `json:"avg"`

	// In an active slot on the opponent's board today.
	Active bool `json:"active"`

	Games []*DayGame `json:"games"`

	Team string `json:"team"`

	NBAID *int `json:"nbaId"`

	// Today's lineup slot ("PG", "UT", "BE", "IR").
	Slot string `json:"slot"`

	Injury *string `json:"injury"`
}

// DailyPointsPerSide: One thing for each side of the matchup: yours and your opponent's.
type DailyPointsPerSide struct {
	You []*float64 `json:"you"`

	Opp []*float64 `json:"opp"`
}

// DailyLineupsPerSide: One thing for each side of the matchup: yours and your opponent's.
type DailyLineupsPerSide struct {
	You [][][2]int `json:"you"`

	Opp [][][2]int `json:"opp"`
}

// GonePlayers: Players on a finished day's lineup who have left the roster since, by side.
type GonePlayers struct {
	Mine []SourcePlayer `json:"mine"`

	Opp []SourceOpponent `json:"opp"`
}

// MatchupCategory: One of the league's categories.
type MatchupCategory struct {
	Key string `json:"key"`

	Label string `json:"label"`

	HigherIsBetter bool `json:"higherIsBetter"`

	IsRate bool `json:"isRate"`
}

// WeekCategory: One category's totals in the matchup so far.
type WeekCategory struct {
	Key string `json:"key"`

	You float64 `json:"you"`

	Opp float64 `json:"opp"`
}

// WeekGrid: The week laid out: a row per player, a cell per day, and each day's totals.
type WeekGrid struct {
	Days []WeekDay `json:"days"`

	ViewDay int `json:"viewDay"`

	Rows []GridRow `json:"rows"`

	Lineups DailyLineups `json:"lineups"`

	You []DayTotal `json:"you"`

	Opp []DayTotal `json:"opp"`

	Now PointsPerSide `json:"now"`

	Projected PointsPerSide `json:"projected"`

	StartsLeft CountPerSide `json:"startsLeft"`

	Limit *WeekLimit `json:"limit,omitzero"`

	Minimum *WeekMinimum `json:"minimum,omitzero"`
}

// GridRow: One row of the grid.
type GridRow struct {
	Key string `json:"key"`

	Kind RowKind `json:"kind"`

	// Slot on the selected day: "PG", "UT", "BE", "IR", "—" or "DROP".
	Slot string `json:"slot"`

	SlotID *int `json:"slotId"`

	PlayerID *int `json:"playerId"`

	Cells []GridCell `json:"cells"`

	Total float64 `json:"total"`

	// A category league: his games that count, added up as a day's are (`DayTotal::line`).
	Line *BoxScore `json:"line,omitzero"`

	Staged bool `json:"staged"`

	Outgoing bool `json:"outgoing"`

	Dropped *bool `json:"dropped,omitzero"`

	Later *bool `json:"later,omitzero"`
}

// GridCell: One player's day.
type GridCell struct {
	State CellState `json:"state"`

	Line *BoxScore `json:"line,omitzero"`

	// A category league, a game to come: what he is expected to record in it.
	Expected *BoxScore `json:"expected,omitzero"`

	// Points (final / live) or the projection (upcoming).
	Value *float64 `json:"value"`

	Opp *string `json:"opp"`

	// Tip time ("19:30" ET) or the game clock.
	Note *string `json:"note"`

	// His game is on and he is on the court, as of the last read of it. Left out when he isn't.
	OnCourt *bool `json:"onCourt,omitzero"`

	// The day the tip is on: the game's own date where it says one, else the lineup day's.
	Date *string `json:"date,omitzero"`

	// A game to come: the chance that he starts it, for a pitcher in line to. `value` is at that chance.
	Starts *float64 `json:"starts,omitzero"`

	Counts bool `json:"counts"`

	Tag *CellTag `json:"tag"`

	Ruling *Ruling `json:"ruling,omitzero"`
}

// DailyLineups: Every day's lineup, spot by spot: `seats[day][row]` is who sits in `slots[row]` that
// day.
type DailyLineups struct {
	Slots []SlotRowDef `json:"slots"`

	Seats [][]*GridSeat `json:"seats"`

	BoardDay *int `json:"boardDay"`

	Editable []bool `json:"editable"`

	AsItStood []bool `json:"asItStood"`
}

// SlotRowDef: One lineup spot: a slot instance (UT has three), a bench spot or an IR spot.
type SlotRowDef struct {
	Key string `json:"key"`

	SlotID int `json:"slotId"`

	Slot string `json:"slot"`

	Group SeatGroup `json:"group"`
}

// GridSeat: Who sits in a spot on one day.
type GridSeat struct {
	PlayerID int `json:"playerId"`

	Cell GridCell `json:"cell"`

	Staged bool `json:"staged"`

	Incoming bool `json:"incoming"`

	Shifted *bool `json:"shifted,omitzero"`

	Outgoing *bool `json:"outgoing,omitzero"`

	Dropped *bool `json:"dropped,omitzero"`
}

// DayTotal: One side's day, in points and starts.
type DayTotal struct {
	Actual *float64 `json:"actual"`

	Projected *float64 `json:"projected"`

	Starts int `json:"starts"`

	// A category league: what the day comes to stat by stat, its box scores with what is expected of the
	// games still to finish.
	Line *BoxScore `json:"line,omitzero"`

	// How many of the league's categories the side leads on that line, the day taken by itself.
	Led *int `json:"led,omitzero"`
}

// PointsPerSide: One thing for each side of the matchup: yours and your opponent's.
type PointsPerSide struct {
	You float64 `json:"you"`

	Opp float64 `json:"opp"`
}

// CountPerSide: One thing for each side of the matchup: yours and your opponent's.
type CountPerSide struct {
	You int `json:"you"`

	Opp int `json:"opp"`
}

// WeekLimit: A stat the league limits over the matchup, as a side's lineups stand: a baseball league's
// starts.
type WeekLimit struct {
	Stat string `json:"stat"`

	// A day that begins with this many used counts no more of it.
	Most float64 `json:"most"`

	// What each side has used so far, and what its lineups are expected to use of it from here.
	Used PointsPerSide `json:"used"`

	ToCome PointsPerSide `json:"toCome"`
}

// WeekMinimum: The least of a stat the league asks of a side over the matchup, or it loses categories:
// a baseball league's outs.
type WeekMinimum struct {
	Stat string `json:"stat"`

	Least float64 `json:"least"`

	// What each side has so far, and what is expected of its lineups from here.
	SoFar PointsPerSide `json:"soFar"`

	ToCome PointsPerSide `json:"toCome"`
}

// TeamWeek: The week laid out for the terminal.
type TeamWeek struct {
	TeamID int `json:"teamId"`

	Failed *string `json:"failed"`

	Label string `json:"label"`

	Period int `json:"period"`

	Range *string `json:"range"`

	You TerminalSide `json:"you"`

	Opp TerminalSide `json:"opp"`

	Projected TerminalPair `json:"projected"`

	Days []TerminalDay `json:"days"`

	Players []ShellPlayer `json:"players"`

	// The free agents are named once the market is read (the terminal's macros read it).
	MarketReady bool `json:"marketReady"`

	Tonight []TerminalTonight `json:"tonight"`

	Dime *string `json:"dime"`
}

// TerminalSide: A side's name and its score now.
type TerminalSide struct {
	Name string `json:"name"`

	Now *float64 `json:"now"`
}

// TerminalPair: Both sides' projected finals.
type TerminalPair struct {
	You *float64 `json:"you"`

	Opp *float64 `json:"opp"`
}

// TerminalDay: One day: both sides' points and your lineup.
type TerminalDay struct {
	Key string `json:"key"`

	Label string `json:"label"`

	Index int `json:"index"`

	Today bool `json:"today"`

	Date string `json:"date"`

	Kind DayKind `json:"kind"`

	Starts int `json:"starts"`

	You TerminalPoints `json:"you"`

	Opp TerminalPoints `json:"opp"`

	Lineup []TerminalSeat `json:"lineup"`

	Dime *string `json:"dime"`
}

// TerminalPoints: One side's points on a day.
type TerminalPoints struct {
	Actual *float64 `json:"actual"`

	Projected *float64 `json:"projected"`
}

// TerminalSeat: One lineup spot on a day.
type TerminalSeat struct {
	Slot string `json:"slot"`

	Active bool `json:"active"`

	Player *TerminalPlayer `json:"player"`

	Game *TerminalGame `json:"game"`

	Value *float64 `json:"value"`

	Played bool `json:"played"`

	Notes []string `json:"notes"`
}

// TerminalPlayer: A player, by name and id.
type TerminalPlayer struct {
	Name string `json:"name"`

	NBAID *int `json:"nbaId"`

	ESPNID *int `json:"espnId"`
}

// TerminalGame: A player's game, in words.
type TerminalGame struct {
	// none, out, dnp, live, final or pre.
	State string `json:"state"`

	Text string `json:"text"`
}

// ShellPlayer: A player the terminal can look up by name.
type ShellPlayer struct {
	Name string `json:"name"`

	Team *string `json:"team"`

	// "PG/SG"
	Pos *string `json:"pos"`

	NBAID *int `json:"nbaId"`

	ESPNID *int `json:"espnId"`

	// roster, opp or fa.
	Where string `json:"where"`
}

// TerminalTonight: A player's game tonight, on either side.
type TerminalTonight struct {
	ESPNID int `json:"espnId"`

	Line *BoxScore `json:"line"`

	Fpts *float64 `json:"fpts"`

	Label string `json:"label"`
}

// DeskRequest: One press on the Week desk: what the backend read, what is staged so far, and what to
// change.
type DeskRequest struct {
	// Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null},
	// "live": null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
	Week *WeekFacts `json:"week,omitzero"`

	Desk *DeskFacts `json:"desk,omitzero"`

	// Left out, it reads as {"staged": {}, "held": [], "drops": [], "add": null, "mode": "espn",
	// "view_day": null}.
	Choices *ChoicesIn `json:"choices,omitzero"`

	Act DeskAct `json:"act,omitzero"`

	Look *DeskLook `json:"look,omitzero"`
}

// DeskFacts: What the desk reads beside the week's own facts.
type DeskFacts struct {
	// The time now, Eastern: after today's first tip an add made now counts from tomorrow.
	Now *string `json:"now,omitzero"`

	// A week opened after it ended: nothing moves, and its race is what it finished at.
	Finished bool `json:"finished"`

	// The sample desk: nothing it stages is ever sent, so ESPN's own gates don't hold it.
	Sample bool `json:"sample"`

	// The free agents the choices and the look name, and the open lanes' projections. Left out, it reads
	// as [].
	FreeAgents []MarketFreeAgent `json:"free_agents,omitzero"`

	// Each named free agent's team's games, by team, for who he plays. Left out, it reads as {}.
	Schedules map[string][]TeamGame `json:"schedules,omitzero"`

	// The team's open stream lanes, and its pickups still to be made. Left out, it reads as [].
	Lanes []StreamLane `json:"lanes,omitzero"`

	// Left out, it reads as [].
	Pickups []PendingPickup `json:"pickups,omitzero"`

	// The players the user protected. Left out, it reads as [].
	Protected []int `json:"protected,omitzero"`

	// The league's add limits and what the team has used of them.
	Adds *Acquisitions `json:"adds,omitzero"`

	// Today's moves, as the backend suggests them.
	Moves []TodayRow `json:"moves,omitzero"`

	// The matchup's stored scores, one a morning. Left out, it reads as [].
	History []ScoreSnapshot `json:"history,omitzero"`

	// A category league's categories, with what each rate is made of: what a day and the week come to is
	// worked out stat by stat from them. Without them only his value is shown. Left out, it reads as [].
	Categories []Category `json:"categories,omitzero"`

	// A points league's weights by the sport's stat keys, and those of one position only: what a day
	// holds for a player is priced with them, in a sport whose players take turns (`week::worth`). Left
	// out, it reads as {}.
	Weights map[string]float64 `json:"weights,omitzero"`

	// Left out, it reads as {}.
	PositionWeights map[string]map[string]float64 `json:"position_weights,omitzero"`
}

// TeamGame: One game of a free agent's team (`ScheduleGame`).
type TeamGame struct {
	// YYYY-MM-DD, a time after it ignored.
	Date string `json:"date"`

	Home bool `json:"home"`

	Opponent string `json:"opponent"`

	Status string `json:"status"`
}

// StreamLane: One lane as the backend stores it: the fields its row and its preview read.
type StreamLane struct {
	ID int `json:"id"`

	// "active", "paused" or "ended".
	Status string `json:"status"`

	// Who holds the spot now, and who held it when the lane started. Left out, it reads as {"player_id":
	// 0, "name": "", "team": null, "nba_player_id": null}.
	Holder *LanePlayerIn `json:"holder,omitzero"`

	// Left out, it reads as {"player_id": 0, "name": "", "team": null, "nba_player_id": null}.
	Original *LanePlayerIn `json:"original,omitzero"`

	// Left out, it reads as [].
	Events []LaneEvent `json:"events,omitzero"`

	Projection *LaneProjection `json:"projection,omitzero"`
}

// LanePlayerIn: A player in a lane.
type LanePlayerIn struct {
	PlayerID int `json:"player_id"`

	Name string `json:"name"`

	Team *string `json:"team,omitzero"`

	NBAPlayerID *int `json:"nba_player_id,omitzero"`
}

// LaneEvent: What a lane did on one day.
type LaneEvent struct {
	ID int `json:"id"`

	Action string `json:"action"`

	NBADate *string `json:"nba_date,omitzero"`

	Add *LanePlayerIn `json:"add,omitzero"`

	PickupStatus *string `json:"pickup_status,omitzero"`

	Reason *string `json:"reason,omitzero"`

	Detail *string `json:"detail,omitzero"`
}

// LaneProjection: What a lane plans for the days ahead.
type LaneProjection struct {
	// Left out, it reads as [].
	Days []LaneDay `json:"days,omitzero"`
}

// LaneDay: Who a lane plans to hold on one day.
type LaneDay struct {
	NBADate string `json:"nba_date"`

	// Left out, it reads as {"player_id": 0, "name": "", "team": null, "nba_player_id": null}.
	Player *LanePlayerIn `json:"player,omitzero"`

	Switch bool `json:"switch"`

	// What he adds to the day's lineup.
	Value float64 `json:"value"`
}

// PendingPickup: A pickup still to be made.
type PendingPickup struct {
	Add NamedPlayer `json:"add"`

	Drop *int `json:"drop,omitzero"`

	// (YYYY-MM-DD)
	Date string `json:"date"`

	// What the backend stores it as, for calling it off.
	ID *int `json:"id,omitzero"`

	// A stream lane's: the lane made it and calls it off.
	Lane bool `json:"lane"`
}

// NamedPlayer: A player a move names.
type NamedPlayer struct {
	ID int `json:"id"`

	Name string `json:"name"`
}

// Acquisitions: ESPN's limits on adds and the team's use of them, as the backend reads them.
type Acquisitions struct {
	Per AddsPer `json:"per"`

	// The matchup's total, once known.
	Limit *int `json:"limit,omitzero"`

	PerGameDay *int `json:"per_game_day,omitzero"`

	GameDays *int `json:"game_days,omitzero"`

	// (YYYY-MM-DD)
	MatchupStart *string `json:"matchup_start,omitzero"`

	// (YYYY-MM-DD)
	MatchupEnd *string `json:"matchup_end,omitzero"`

	MatchupUsed int `json:"matchup_used"`

	SeasonLimit *int `json:"season_limit,omitzero"`

	SeasonUsed int `json:"season_used"`
}

// TodayRow: One of today's moves as the backend gives it (`DailyAction`), the fields staging reads.
type TodayRow struct {
	ID string `json:"id"`

	// "scratch", "start", "ir_in", "ir_out", "add" or "add_drop".
	Kind string `json:"kind"`

	// The lineup moves it stages, its subject's first.
	Moves []TodayRowMove `json:"moves,omitzero"`

	// The pickup an "add" or "add_drop" stages instead.
	Transaction *TodayRowAdd `json:"transaction,omitzero"`

	BlockedReason *string `json:"blocked_reason,omitzero"`
}

// TodayRowMove: A player and the slot he goes to.
type TodayRowMove struct {
	PlayerID int `json:"player_id"`

	ToSlotID int `json:"to_slot_id"`
}

// TodayRowAdd: Who is picked up, and who is dropped for him.
type TodayRowAdd struct {
	Pickup *TodayRowPlayer `json:"pickup,omitzero"`

	DropPlayerID *int `json:"drop_player_id,omitzero"`
}

// TodayRowPlayer: The player picked up.
type TodayRowPlayer struct {
	PlayerID int `json:"player_id"`
}

// ScoreSnapshot: One morning's stored score (`DailyScorePoint`).
type ScoreSnapshot struct {
	// The day of the matchup it was taken on, before that day's games.
	DayOfMatchup int `json:"day_of_matchup"`

	YourScore float64 `json:"your_score"`

	OpponentScore float64 `json:"opponent_score"`

	YourCategories map[string]float64 `json:"your_categories,omitzero"`

	OpponentCategories map[string]float64 `json:"opponent_categories,omitzero"`
}

// ChoicesIn: Everything staged on the desk, none of it on ESPN yet.
type ChoicesIn struct {
	// Each day's staged moves (day index -> player -> slot). A held day's names every player. Left out,
	// it reads as {}.
	Staged map[int]map[int]int `json:"staged,omitzero"`

	// The days autoslot planned whole: each keeps its plan, whatever an earlier day's edit carries in.
	// Left out, it reads as [].
	Held []int `json:"held,omitzero"`

	// The places held days' plans had for the players whom an earlier day's IR move puts elsewhere (day
	// index -> player -> slot). They have them back once that move is taken back.
	BeforeIr map[int]map[int]int `json:"before_ir,omitzero"`

	// The players staged to drop now, in the order they were. Left out, it reads as [].
	Drops []int `json:"drops,omitzero"`

	// The add (and the drop it makes) kept in the tray.
	Add *AddPickIn `json:"add,omitzero"`

	// The lineups on screen: as set on ESPN, or each day's best. Left out, it reads as "espn".
	Mode *LineupMode `json:"mode,omitzero"`

	// The player view's day; the desk's own when none is picked.
	ViewDay *int `json:"view_day,omitzero"`
}

// AddPickIn: A free agent picked up: kept in the tray, or previewed under the pointer.
type AddPickIn struct {
	Player int `json:"player"`

	// Who leaves for him; none into an open spot.
	Drop *int `json:"drop,omitzero"`

	// The day it is scheduled for; none made now.
	From *int `json:"from,omitzero"`

	// Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no
	// game.
	Bench bool `json:"bench"`

	// The staged drop it took over by dropping the same player, given back when it is let go.
	Took *int `json:"took,omitzero"`
}

// DeskActMove: Lineup moves on a day: a drag, the move menu.
type DeskActMove struct {
	// Always "move".
	Do string `json:"do"`

	Day int `json:"day"`

	Moves [][2]int `json:"moves"`
}

// DeskActUnmove: One player's move taken back.
type DeskActUnmove struct {
	// Always "unmove".
	Do string `json:"do"`

	Day int `json:"day"`

	Player int `json:"player"`
}

// DeskActClear: Everything staged on a day let go.
type DeskActClear struct {
	// Always "clear".
	Do string `json:"do"`

	Day int `json:"day"`
}

// DeskActRow: One of today's moves staged, by its row's id.
type DeskActRow struct {
	// Always "row".
	Do string `json:"do"`

	ID string `json:"id"`
}

// DeskActUnrow: One of today's moves taken back.
type DeskActUnrow struct {
	// Always "unrow".
	Do string `json:"do"`

	ID string `json:"id"`
}

// DeskActRows: Every one of today's moves that fits staged together.
type DeskActRows struct {
	// Always "rows".
	Do string `json:"do"`
}

// DeskActAutoslot: Plan these days, and hold them. `today` is the backend's own fill of today's
// lineup, which knows ESPN's locks; without it today is left alone.
type DeskActAutoslot struct {
	// Always "autoslot".
	Do string `json:"do"`

	Days []int `json:"days"`

	Today [][2]int `json:"today,omitzero"`
}

// DeskActDrop: A drop staged.
type DeskActDrop struct {
	// Always "drop".
	Do string `json:"do"`

	Player int `json:"player"`
}

// DeskActUndrop: A staged drop taken back.
type DeskActUndrop struct {
	// Always "undrop".
	Do string `json:"do"`

	Player int `json:"player"`
}

// DeskActAdd: Keep an add in the tray, or let the one there go.
type DeskActAdd struct {
	// Always "add".
	Do string `json:"do"`

	Pick *AddPickIn `json:"pick,omitzero"`
}

// DeskActSent: What a send made: those days' moves, those drops (the one an add rode on among them),
// the add.
type DeskActSent struct {
	// Always "sent".
	Do string `json:"do"`

	Days []int `json:"days"`

	Drops []int `json:"drops"`

	Add bool `json:"add"`
}

// DeskActReset: Let go of everything.
type DeskActReset struct {
	// Always "reset".
	Do string `json:"do"`
}

// DeskLook: What the user is looking at: it changes what is previewed, never what is staged.
type DeskLook struct {
	// The free agent under the pointer, previewed over the one kept in the tray.
	Add *AddPickIn `json:"add,omitzero"`

	// The stream lane whose plan is previewed, with no free agent.
	Lane *int `json:"lane,omitzero"`

	// The matchup view is open.
	Matchup bool `json:"matchup"`

	// A free agent whose stats are open, laid out over the week's days.
	Stats *int `json:"stats,omitzero"`
}

// DeskView: The Week desk after the press.
type DeskView struct {
	// The choices after the act, for the browser to keep and send with the next ask.
	Choices Choices `json:"choices"`

	// The days autoslot changed: none, and there was nothing to change.
	Changed []int `json:"changed"`

	Source WeekSource `json:"source"`

	// The week on screen, its preview included, and the free agents that preview seats.
	Grid WeekGrid `json:"grid"`

	Previewed []SourcePlayer `json:"previewed"`

	Stats *SourcePlayer `json:"stats"`

	Gains Gains `json:"gains"`

	// The first day an add made now counts, once that is no longer today.
	AddsFrom *int `json:"addsFrom"`

	// Today's first tip, Eastern: past it, the desk asks again.
	FirstTip *string `json:"firstTip"`

	// Each day still open to moves -> each player who can move -> where to, and what it does.
	Moves map[int]map[int][]MoveTarget `json:"moves"`

	Roster []RosterMove `json:"roster"`

	Tray []TrayDay `json:"tray"`

	// Why nothing staged can be sent, when ESPN takes no changes for the team.
	Blocked *string `json:"blocked"`

	Rows StagedRows `json:"rows"`

	Lanes []LaneDays `json:"lanes"`

	Adds *MatchupAdds `json:"adds"`

	Race Race `json:"race"`

	// A category league: how the week on screen is projected to end. `grid.projected` there is the
	// categories won so far plus the values of the games ahead, which is only good for telling two
	// lineups apart.
	Finish *CategoryFinish `json:"finish,omitzero"`

	// The matchup view, when it is open.
	Matchup *DeskMatchup `json:"matchup"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// Choices: Everything staged on the desk, none of it on ESPN yet.
type Choices struct {
	// Each day's staged moves (day index -> player -> slot). A held day's names every player.
	Staged map[int]map[int]int `json:"staged"`

	// The days autoslot planned whole: each keeps its plan, whatever an earlier day's edit carries in.
	Held []int `json:"held"`

	// The places held days' plans had for the players whom an earlier day's IR move puts elsewhere (day
	// index -> player -> slot). They have them back once that move is taken back.
	BeforeIr map[int]map[int]int `json:"before_ir,omitzero"`

	// The players staged to drop now, in the order they were.
	Drops []int `json:"drops"`

	// The add (and the drop it makes) kept in the tray.
	Add *AddPick `json:"add"`

	// The lineups on screen: as set on ESPN, or each day's best.
	Mode LineupMode `json:"mode"`

	// The player view's day; the desk's own when none is picked.
	ViewDay *int `json:"view_day"`
}

// AddPick: A free agent picked up: kept in the tray, or previewed under the pointer.
type AddPick struct {
	Player int `json:"player"`

	// Who leaves for him; none into an open spot.
	Drop *int `json:"drop"`

	// The day it is scheduled for; none made now.
	From *int `json:"from"`

	// Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no
	// game.
	Bench bool `json:"bench"`

	// The staged drop it took over by dropping the same player, given back when it is let go.
	Took *int `json:"took"`
}

// Gains: What the desk's changes do to the projected week.
type Gains struct {
	// Everything staged.
	Staged float64 `json:"staged"`

	// Every day at its best, over the lineups as set.
	Best float64 `json:"best"`

	// What is previewed.
	Preview *float64 `json:"preview"`
}

// MoveTarget: One place a player can go.
type MoveTarget struct {
	Slot int `json:"slot"`

	// Who he trades places with; none into a spare spot.
	With *int `json:"with"`

	Moves [][2]int `json:"moves"`

	Gain float64 `json:"gain"`
}

// RosterMove: What can be done with a roster player as a whole.
type RosterMove struct {
	ID int `json:"id"`

	// Why he can't be dropped now; none when he can, or is staged to.
	DropRefusal *string `json:"dropRefusal"`

	// What dropping him now does.
	DropGain *float64 `json:"dropGain"`

	// Why his spot can't be streamed.
	StreamRefusal *string `json:"streamRefusal"`
}

// TrayDay: One column of the tray: what is staged for a day, sent together.
type TrayDay struct {
	// None: made now, with today not on the board.
	Day *int `json:"day"`

	Moves []TrayMove `json:"moves"`

	Drops []NamedPlayer `json:"drops"`

	Add *TrayAdd `json:"add"`

	Gain float64 `json:"gain"`

	// Why it can't be sent as it stands.
	Problems []string `json:"problems"`
}

// TrayMove: A lineup move in the tray.
type TrayMove struct {
	Player NamedPlayer `json:"player"`

	From int `json:"from"`

	To int `json:"to"`

	Role LineupMoveRole `json:"role"`
}

// TrayAdd: An add in the tray, and what it does to the week.
type TrayAdd struct {
	Player NamedPlayer `json:"player"`

	// Who leaves for him, and whether that is a staged drop he rides on.
	Drop *NamedPlayer `json:"drop"`

	Rides bool `json:"rides"`

	From *int `json:"from"`

	// The day he joins, when that isn't today, and the games of his left from then.
	Lands *int `json:"lands"`

	Games int `json:"games"`

	// How often he is expected to play from then, in a sport whose players take turns.
	Turns *FreeAgentTurns `json:"turns,omitzero"`

	// When a scheduled one is made, in words.
	Timing *string `json:"timing"`

	// The lineup is full on a scheduled one's day, and he can start all the same: `AddPick::bench` says
	// whether he does.
	Choice bool `json:"choice"`

	// The starter with no game who sits if he starts; none when others only shift to make room.
	Over *NamedPlayer `json:"over"`

	// He joins the bench on his day, and nobody sits for him.
	Benched bool `json:"benched"`

	Gain float64 `json:"gain"`

	// Made now, then on each later day he plays.
	Timings []AddTiming `json:"timings"`

	// Why it can't be made as it stands: one of its day's `problems`.
	Refusal *string `json:"refusal"`
}

// FreeAgentTurns: How often a free agent is expected to play on the days a pickup reaches, in a sport
// whose players take turns.
type FreeAgentTurns struct {
	// The games he is expected to play.
	Games float64 `json:"games"`

	// The starts he is expected to make as a pitcher: as many as his games for one who only starts.
	Starts float64 `json:"starts"`

	// The chance that he plays, day by day: 0 on a day that isn't his.
	Days []float64 `json:"days"`
}

// AddTiming: What an add gains made on one day.
type AddTiming struct {
	Day *int `json:"day"`

	Gain float64 `json:"gain"`
}

// StagedRows: Today's moves: the rows staged, and those one press would stage together.
type StagedRows struct {
	Staged []string `json:"staged"`

	Together []string `json:"together"`
}

// LaneDays: One lane's week, a cell per day.
type LaneDays struct {
	ID int `json:"id"`

	Cells []*LaneCell `json:"cells"`
}

// LaneCell: One day of a lane in the week.
type LaneCell struct {
	// Who holds the spot that day.
	Player LanePlayer `json:"player"`

	State LaneState `json:"state"`

	// A new player takes the spot this day.
	Switch bool `json:"switch"`

	// What he adds to the day's lineup, as projected.
	Value *float64 `json:"value"`

	// Who a failed switch would have brought in, and what became of it: a pickup's status or a lane's
	// reason, for the desk to put in words.
	Failed *LaneFailure `json:"failed"`

	// What the lane wrote about a day it missed.
	Detail *string `json:"detail"`
}

// LanePlayer: A player in a lane.
type LanePlayer struct {
	PlayerID int `json:"player_id"`

	Name string `json:"name"`

	Team *string `json:"team"`

	NBAPlayerID *int `json:"nba_player_id"`
}

// LaneFailure: A switch that didn't go through.
type LaneFailure struct {
	Add *string `json:"add"`

	Status *string `json:"status"`

	Reason *string `json:"reason"`
}

// MatchupAdds: The matchup's adds: what is used, waiting and staged, and what that leaves.
type MatchupAdds struct {
	// ESPN's count of the team's adds this matchup.
	Used int `json:"used"`

	Kind AddsLimitKind `json:"kind"`

	// The matchup's total, when `kind` is `total`.
	Total *int `json:"total"`

	PerGameDay *int `json:"perGameDay"`

	GameDays *int `json:"gameDays"`

	// (YYYY-MM-DD)
	Start *string `json:"start"`

	// (YYYY-MM-DD)
	End *string `json:"end"`

	// Pickups waiting on this matchup's days; none when its dates are unknown.
	Scheduled *int `json:"scheduled"`

	// Adds staged on the desk that count this matchup.
	Staged int `json:"staged"`

	// The total less what is used, scheduled and staged.
	Left *int `json:"left"`

	// What a season cap leaves after every pickup waiting and every add staged, a later matchup's too.
	SeasonLeft *int `json:"seasonLeft"`

	SeasonUsed int `json:"seasonUsed"`

	SeasonLimit *int `json:"seasonLimit"`

	// What can still be added this matchup: the tighter of the matchup's room and the season's. None when
	// neither caps it, and while the matchup's total isn't counted (the season's room alone could promise
	// more than the matchup allows).
	Room *int `json:"room"`
}

// Race: The matchup's score over the week, and where it is heading.
type Race struct {
	Points []RacePoint `json:"points"`

	Days []RaceDay `json:"days"`

	Changes []LeadChange `json:"changes"`

	Best WidestLeads `json:"best"`

	// Where the race ends: the projected finish (points), or where it stands now (categories).
	End RacePoint `json:"end"`

	// Finished days whose totals are ESPN's own snapshots.
	FromESPN int `json:"fromEspn"`

	// A category league's days: each category's standing at the end of the day.
	Columns []CategoryColumn `json:"columns"`
}

// RacePoint: The score at one point of the week.
type RacePoint struct {
	// On the week's axis: 0 before the first day, i + 1 the end of day i; now sits halfway through today.
	X float64 `json:"x"`

	You float64 `json:"you"`

	Opp float64 `json:"opp"`

	Margin float64 `json:"margin"`

	Kind RacePointKind `json:"kind"`

	From *DayTotalsFrom `json:"from"`
}

// RaceDay: One day of the race.
type RaceDay struct {
	Index int `json:"index"`

	// YYYY-MM-DD
	Date string `json:"date"`

	// "Tue"
	Dow string `json:"dow"`

	Kind DayKind `json:"kind"`

	// The day's own points: the final, or what today and the days ahead are expected to finish at.
	You float64 `json:"you"`

	Opp float64 `json:"opp"`

	// The running margin at the day's end.
	Margin float64 `json:"margin"`

	Projected bool `json:"projected"`
}

// LeadChange: A lead that changed hands.
type LeadChange struct {
	// Where on the week's axis the margin crossed zero, and the day it happened in.
	X float64 `json:"x"`

	Day int `json:"day"`

	To Leader `json:"to"`

	Projected bool `json:"projected"`
}

// WidestLeads: The widest lead each side has held; the projection doesn't count.
type WidestLeads struct {
	You *RacePoint `json:"you"`

	Opp *RacePoint `json:"opp"`
}

// CategoryColumn: Every category's standing at the end of a finished day, or today so far.
type CategoryColumn struct {
	Day int `json:"day"`

	X float64 `json:"x"`

	Kind RacePointKind `json:"kind"`

	Cells map[string]CategoryCell `json:"cells"`

	Won int `json:"won"`

	Lost int `json:"lost"`

	Tied int `json:"tied"`
}

// CategoryCell: One category's standing at the end of a day.
type CategoryCell struct {
	You *float64 `json:"you"`

	Opp *float64 `json:"opp"`

	Leader *Leader `json:"leader"`
}

// CategoryFinish: Where a category league's week is heading.
type CategoryFinish struct {
	// The categories you are projected to win, lose and tie. Fewer than the league has when one can't be
	// projected.
	Record CategoryRecord `json:"record"`

	// Both sides' projected totals. A category that can't be projected, or that one side has no total in,
	// is left out.
	Categories []WeekCategory `json:"categories"`
}

// DeskMatchup: The matchup, day by day and stat by stat.
type DeskMatchup struct {
	Days []DuelDay `json:"days"`

	// The week so far, as ESPN holds it, with the score it stands at and the one it is heading for.
	Week WeekSummary `json:"week"`

	Now PointsPerSide `json:"now"`

	Projected PointsPerSide `json:"projected"`

	// A category league: how the week as ESPN holds it is projected to end.
	Finish *CategoryFinish `json:"finish,omitzero"`

	Bars []StatBar `json:"bars"`
}

// DuelDay: One day of the matchup.
type DuelDay struct {
	Day int `json:"day"`

	Kind DayKind `json:"kind"`

	Rows []DuelRow `json:"rows"`

	You DuelSideDay `json:"you"`

	Opp DuelSideDay `json:"opp"`

	// The spots are today's, not the day's own: a finished day with no record, and the opponent's days
	// ahead.
	SpotsAsToday FlagPerSide `json:"spotsAsToday"`

	// The day, stat by stat.
	Bars []StatBar `json:"bars"`
}

// DuelRow: One spot on a day, side against side.
type DuelRow struct {
	Key string `json:"key"`

	Slot string `json:"slot"`

	Group SeatGroup `json:"group"`

	You *DuelPlayer `json:"you"`

	Opp *DuelPlayer `json:"opp"`

	// Who leads the spot, by the points that count.
	Edge *Leader `json:"edge"`
}

// DuelPlayer: One player in a day's duel.
type DuelPlayer struct {
	ID int `json:"id"`

	Name string `json:"name"`

	Team string `json:"team"`

	NBAID *int `json:"nbaId"`

	Injury *string `json:"injury"`

	// That day's game, with its box score once it has one.
	Game *DayGame `json:"game"`

	// Counts toward the team's day: an active spot, a game, not ruled out.
	Counts bool `json:"counts"`

	// Points scored (final or live), else what he is expected to score.
	Fpts *float64 `json:"fpts"`

	Projected bool `json:"projected"`

	// What he is expected to finish a game that is on with: what he has, and what the rest of it is
	// worth.
	FinishFpts *float64 `json:"finishFpts,omitzero"`

	// Your side only: put there by a staged move; the free agent a previewed add brings in; moved to
	// another spot to make room for him; the player that add drops, in a row of his own.
	Staged bool `json:"staged"`

	Incoming bool `json:"incoming"`

	Shifted bool `json:"shifted"`

	Outgoing bool `json:"outgoing"`
}

// DuelSideDay: One side's day in the matchup.
type DuelSideDay struct {
	// Points so far today, the final of a finished day, none ahead.
	Actual *float64 `json:"actual"`

	// What today and the days ahead are expected to finish at; a finished day's final.
	Projected *float64 `json:"projected"`

	// The box scores of the players who count, added up.
	Line BoxScore `json:"line"`

	HasLine bool `json:"hasLine"`

	// A category league: that with what is expected of the games still to finish (`DayTotal::line`).
	Expected *BoxScore `json:"expected,omitzero"`

	Live int `json:"live"`

	Done int `json:"done"`

	ToPlay int `json:"toPlay"`
}

// FlagPerSide: One thing for each side of the matchup: yours and your opponent's.
type FlagPerSide struct {
	You bool `json:"you"`

	Opp bool `json:"opp"`
}

// StatBar: One stat, side against side.
type StatBar struct {
	Key string `json:"key"`

	Label string `json:"label"`

	You float64 `json:"you"`

	Opp float64 `json:"opp"`

	LowerIsBetter bool `json:"lowerIsBetter"`

	IsRate bool `json:"isRate"`

	Leader *Leader `json:"leader"`

	// The headline: fantasy points.
	Headline bool `json:"headline"`

	// A projection, not a result.
	Projected bool `json:"projected"`

	// The sides with no number in it, which is sent as a 0: an ERA before the first out. Nobody leads it.
	// Left out where both have one.
	Without *FlagPerSide `json:"without,omitzero"`
}

// WeekSummary: The matchup so far, player by player.
type WeekSummary struct {
	You WeekSide `json:"you"`

	Opp WeekSide `json:"opp"`

	// Some day has been played or is under way.
	Started bool `json:"started"`

	// Finished days whose spots are today's, so who counted there is approximate.
	Approximate []int `json:"approximate"`
}

// WeekSide: One side's players over the matchup so far.
type WeekSide struct {
	// Best first: counted points, then bench points, then name.
	Players []WeekScorer `json:"players"`

	Counted float64 `json:"counted"`

	Benched float64 `json:"benched"`
}

// WeekScorer: What one player has scored for his side this week.
type WeekScorer struct {
	ID int `json:"id"`

	Name string `json:"name"`

	Team string `json:"team"`

	NBAID *int `json:"nbaId"`

	// Points scored in an active spot, a game under way included, and how many games.
	Counted float64 `json:"counted"`

	Games int `json:"games"`

	// A category league: the box scores of those games, added up.
	Line *BoxScore `json:"line,omitzero"`

	// Points scored on the bench or IR: shown, never counted.
	Benched float64 `json:"benched"`

	BenchGames int `json:"benchGames"`

	// A game that counts is under way.
	Live bool `json:"live"`

	// Off the roster since.
	Gone bool `json:"gone"`
}

// PoolRequest: Free agents to weigh against what is staged on the Week desk.
type PoolRequest struct {
	// Left out, it reads as {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null},
	// "live": null, "matchup": null, "boards": null, "today_day": null, "verdicts": []}.
	Week *WeekFacts `json:"week,omitzero"`

	Desk *DeskFacts `json:"desk,omitzero"`

	// Left out, it reads as {"staged": {}, "held": [], "drops": [], "add": null, "mode": "espn",
	// "view_day": null}.
	Choices *ChoicesIn `json:"choices,omitzero"`

	// The free agents to weigh, as the backend's search ranks them. Left out, it reads as [].
	Pool []MarketFreeAgent `json:"pool,omitzero"`

	Ask PoolAsk `json:"ask,omitzero"`
}

// PoolAskWeek: Everyone, by what he adds to the week.
type PoolAskWeek struct {
	// Always "week".
	Ask string `json:"ask"`
}

// PoolAskDay: Everyone, by what he adds on a day.
type PoolAskDay struct {
	// Always "day".
	Ask string `json:"ask"`

	Day int `json:"day"`
}

// PoolAskDrops: Everyone he could replace, from the day his add counts. `day` when the list is one
// day's.
type PoolAskDrops struct {
	// Always "drops".
	Ask string `json:"ask"`

	Player int `json:"player"`

	Day *int `json:"day,omitzero"`

	From *int `json:"from,omitzero"`
}

// PoolAskReplace: Everyone who could take a roster player's place from a day on.
type PoolAskReplace struct {
	// Always "replace".
	Ask string `json:"ask"`

	Player int `json:"player"`

	From *int `json:"from,omitzero"`
}

// PoolAnswer: The free agents weighed, and what each does to the week.
type PoolAnswer struct {
	// The day searched, when one was asked for: never one already played.
	Day *int `json:"day"`

	// Open roster spots: an add needs no drop.
	Room int `json:"room"`

	// Each day's active spots no game fills.
	Open []int `json:"open"`

	// The same by the kind of player a spot is for, in a sport with more than one: baseball's hitters,
	// then its pitchers.
	OpenByKind [][]int `json:"open_by_kind,omitzero"`

	// The roster is priced over the rest of the season, so a row assumes the cheapest player to lose.
	Priced bool `json:"priced"`

	// Best first.
	Rows []PoolRow `json:"rows"`

	// When asked for one player's `drops`: each player he could replace.
	Drops []Gain `json:"drops"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// PoolRow: One free agent weighed.
type PoolRow struct {
	Player int `json:"player"`

	Worth FreeAgentWorth `json:"worth"`

	// How often he is expected to play, in a sport whose players take turns. `worth` is then a game he
	// plays.
	Turns *FreeAgentTurns `json:"turns,omitzero"`

	Strip []FreeAgentDay `json:"strip"`

	// What he does to the week, and who leaves for him.
	Best *Gain `json:"best"`
}

// FreeAgentWorth: What a free agent is worth a game, and by whose figure.
type FreeAgentWorth struct {
	// Points a game.
	Value float64 `json:"value"`

	// From the engine's prices (expected points), not his recent average.
	Live bool `json:"live"`
}

// Gain: What a move does to your projected week: with one player given up, or none into an open spot.
type Gain struct {
	Drop *int `json:"drop"`

	Week float64 `json:"week"`

	// The same change, day by day.
	ByDay []float64 `json:"byDay"`
}

// MacroRequest: One macro asked of a team's week, with the facts the desk reads for it.
type MacroRequest struct {
	// The team's week, as `/v1/week` takes it.
	Week WeekFacts `json:"week"`

	// The stream lanes, pickups still to be made and protections a drop is checked against, and the
	// pool's teams' games.
	Desk *DeskFacts `json:"desk,omitzero"`

	// The free agents `@fa` weighs, as the backend's search ranks them for the week. Left out, it reads
	// as [].
	Pool []MarketFreeAgent `json:"pool,omitzero"`

	// The macro, and what it was asked with.
	Ask MacroAsk `json:"ask"`
}

// MacroAsk: The macro that was typed, and where.
type MacroAsk struct {
	// Which macro.
	Name MacroName `json:"name"`

	// `@fa:N`'s N; `FA_DEFAULT` when none.
	N *int `json:"n,omitzero"`

	// The day the prompt is in, by index; none: today.
	Day *int `json:"day,omitzero"`

	// The reader's IANA zone, for tip times; ET when none or unknown.
	Tz *string `json:"tz,omitzero"`
}

// MacroAnswer: Who a macro names, or why it names nobody: `picks` with `about`, or `error` alone.
type MacroAnswer struct {
	// The players it names, the best answer first. There may be none of them: nobody is out tonight.
	Picks []MacroPick `json:"picks,omitzero"`

	// What the list is ("your players ruled out for Tue 12/22").
	About *string `json:"about,omitzero"`

	// Why it can't name anyone here, for the person who typed it.
	Error *string `json:"error,omitzero"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// MacroPick: A player a macro names, with why.
type MacroPick struct {
	// The player, as the terminal names him.
	Player ShellPlayer `json:"player"`

	// Why he is named ("BE · LAL 6:30P").
	Note string `json:"note"`
}

// TerminalReadRequest: One ask, with the facts the backend read for it: only those the ask needs.
type TerminalReadRequest struct {
	// The team's week. No days for the night's games asked outside a team. Left out, it reads as
	// {"sport": "nba", "week": {"matchup_period": 0, "days": [], "final": null}, "live": null, "matchup":
	// null, "boards": null, "today_day": null, "verdicts": []}.
	Week *WeekFacts `json:"week,omitzero"`

	// The stream lanes, pickups still to be made, protections and add limits, and the pool's teams'
	// games.
	Desk *DeskFacts `json:"desk,omitzero"`

	// For `free_agents`: the week's free agents, as the backend's search ranks them. Left out, it reads
	// as [].
	Pool []MarketFreeAgent `json:"pool,omitzero"`

	// For `games`: the night's games.
	Games []NBAGame `json:"games,omitzero"`

	// For `pickups`: those still to be made, soonest first, then the last week's, newest first.
	Pickups []StoredPickup `json:"pickups,omitzero"`

	// What to read; the pickups when none is named.
	Ask ReadAsk `json:"ask,omitzero"`

	// The reader's IANA zone, for times; ET when none or unknown.
	Tz *string `json:"tz,omitzero"`
}

// NBAGame: One NBA game as the backend reads it (`GameInfo`).
type NBAGame struct {
	GameID *string `json:"game_id,omitzero"`

	HomeTeam string `json:"home_team"`

	AwayTeam string `json:"away_team"`

	HomeScore *int `json:"home_score,omitzero"`

	AwayScore *int `json:"away_score,omitzero"`

	// "scheduled", "in_progress" or "final".
	Status string `json:"status"`

	Period *int `json:"period,omitzero"`

	// "PT04M12.00S"
	GameClock *string `json:"game_clock,omitzero"`

	// "19:30"
	StartTimeEt *string `json:"start_time_et,omitzero"`

	// YYYY-MM-DD: the date it is on, where the asked one stands for a week of games.
	GameDate *string `json:"game_date,omitzero"`
}

// StoredPickup: One pickup as the backend stores it (`ScheduledPickup`).
type StoredPickup struct {
	ID int `json:"id"`

	NBADate string `json:"nba_date"`

	// "pending", "executed", "skipped", "failed", "cancelled" or "expired".
	Status string `json:"status"`

	Reason *string `json:"reason,omitzero"`

	Detail *string `json:"detail,omitzero"`

	Add PickupPlayer `json:"add"`

	Drop *PickupPlayer `json:"drop,omitzero"`

	// When it is first tried, and when a deferred one is tried again.
	NotBeforeAt time.Time `json:"not_before_at"`

	NextAttemptAt *time.Time `json:"next_attempt_at,omitzero"`

	ExecutedAt *time.Time `json:"executed_at,omitzero"`

	SeatedSlot *string `json:"seated_slot,omitzero"`

	LaneID *int `json:"lane_id,omitzero"`
}

// PickupPlayer: A player of a stored pickup.
type PickupPlayer struct {
	PlayerID int `json:"player_id"`

	Name string `json:"name"`

	Team *string `json:"team,omitzero"`

	NBAPlayerID *int `json:"nba_player_id,omitzero"`
}

// ReadAskPickups: The pickups scheduled, and what became of the last week's.
type ReadAskPickups struct {
	// Always "pickups".
	What string `json:"what"`
}

// ReadAskMatchup: The score, and one day of it spot against spot (none: today's).
type ReadAskMatchup struct {
	// Always "matchup".
	What string `json:"what"`

	Day *int `json:"day,omitzero"`
}

// ReadAskFreeAgents: The free agents, by what each adds.
type ReadAskFreeAgents struct {
	// Always "free_agents".
	What string `json:"what"`

	// The day he has to play, by index; none: anyone, by the week.
	Day *int `json:"day,omitzero"`

	// "C", "G", "PG/SF": any of the positions named.
	Pos *string `json:"pos,omitzero"`

	N *int `json:"n,omitzero"`

	Status *WaiverStatus `json:"status,omitzero"`
}

// ReadAskRoster: A roster over the week.
type ReadAskRoster struct {
	// Always "roster".
	What string `json:"what"`

	// The opponent's.
	Them bool `json:"them"`
}

// ReadAskGames: A night's games, and who of the matchup plays in each.
type ReadAskGames struct {
	// Always "games".
	What string `json:"what"`

	// YYYY-MM-DD.
	Date string `json:"date"`
}

// TerminalReadMatchup: The score, and one day of it spot against spot.
type TerminalReadMatchup struct {
	// Always "matchup".
	What string `json:"what"`

	Week WeekTag `json:"week"`

	// "points" or "categories".
	Format string `json:"format"`

	You SideScore `json:"you"`

	Opp SideScore `json:"opp"`

	// A category league: the categories each side leads now.
	Record *MatchupRecord `json:"record"`

	Categories []StatBar `json:"categories"`

	Day *MatchDay `json:"day"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// WeekTag: The week a team's answer is about.
type WeekTag struct {
	Period int `json:"period"`

	// "Dec 14 – 20"
	Range *string `json:"range"`
}

// SideScore: One side of the matchup.
type SideScore struct {
	Name string `json:"name"`

	// Points so far and the projected finish; none in a category league, which `record` scores.
	Now *float64 `json:"now"`

	Projected *float64 `json:"projected"`

	// Starts still to play this week.
	Left int `json:"left"`
}

// MatchupRecord: A category league's score.
type MatchupRecord struct {
	Won int `json:"won"`

	Lost int `json:"lost"`

	Tied int `json:"tied"`
}

// MatchDay: One day, spot against spot.
type MatchDay struct {
	Index int `json:"index"`

	// Its folder: "tue", or "tue-12-15" when a week has two Tuesdays.
	Key string `json:"key"`

	// "Tue 12/15"
	Label string `json:"label"`

	Kind DayKind `json:"kind"`

	You MatchDaySide `json:"you"`

	Opp MatchDaySide `json:"opp"`

	Rows []MatchDayRow `json:"rows"`

	// The spots are today's, not the day's own: how the opponent stands on a day ahead, and either side
	// on a finished day nobody recorded.
	AsToday FlagPerSide `json:"asToday"`
}

// MatchDaySide: One side's day: its points, and how many of its players are live, done and still to
// play.
type MatchDaySide struct {
	Actual *float64 `json:"actual"`

	Projected *float64 `json:"projected"`

	Live int `json:"live"`

	Done int `json:"done"`

	ToPlay int `json:"toPlay"`
}

// MatchDayRow: One lineup spot, and who is in it on each side.
type MatchDayRow struct {
	Slot string `json:"slot"`

	Group SeatGroup `json:"group"`

	You *MatchDayPlayer `json:"you"`

	Opp *MatchDayPlayer `json:"opp"`

	// Who leads the spot, by the points that count.
	Edge *Leader `json:"edge"`
}

// MatchDayPlayer: A player in a spot, with his night.
type MatchDayPlayer struct {
	Player TerminalPlayer `json:"player"`

	Game *TerminalGame `json:"game"`

	// Scored, or expected (`projected`).
	Points *float64 `json:"points"`

	Projected bool `json:"projected"`

	Counts bool `json:"counts"`

	Health *string `json:"health"`
}

// TerminalReadFreeAgents: The free agents, by what each adds.
type TerminalReadFreeAgents struct {
	// Always "free_agents".
	What string `json:"what"`

	Week WeekTag `json:"week"`

	// The day they play, when the ask is a day's.
	Day *DayTag `json:"day"`

	// The first day an add made now counts, once that is no longer today.
	AddsFrom *DayTag `json:"addsFrom"`

	// The gains are a pickup's made for `day`, not now.
	Scheduled bool `json:"scheduled"`

	// The active spots of `day` no game fills: a game there benches nobody.
	Open *int `json:"open"`

	// Open roster spots: an add needs no drop.
	Room int `json:"room"`

	// The player every row gives up, when they all give up the same one.
	Drop *TerminalPlayer `json:"drop"`

	Adds *MatchupAdds `json:"adds"`

	// How many fit the ask; `rows` are the best of them.
	Found int `json:"found"`

	Rows []FreeAgentRow `json:"rows"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// DayTag: A day of the week as the shell names it.
type DayTag struct {
	Index int `json:"index"`

	// Its folder: "tue", or "tue-12-15" when a week has two Tuesdays.
	Key string `json:"key"`

	// "Tue 12/15"
	Label string `json:"label"`

	Kind DayKind `json:"kind"`
}

// FreeAgentRow: A free agent, and what he adds.
type FreeAgentRow struct {
	Player ShellPlayer `json:"player"`

	// Who he plays on `day`: "@LAL".
	Opp *string `json:"opp"`

	// What he adds to `day`, and to the week.
	Day *float64 `json:"day"`

	Week float64 `json:"week"`

	// Points a game: over `day` or the games left where the engine prices him, else his recent average.
	Worth float64 `json:"worth"`

	Season float64 `json:"season"`

	// The days left he plays, by index.
	Plays []int `json:"plays"`

	Health *string `json:"health"`

	Waivers bool `json:"waivers"`

	// Who is given up for him, when the rows don't all give up the same player.
	Drop *TerminalPlayer `json:"drop"`
}

// TerminalReadRoster: A side's players, in lineup order.
type TerminalReadRoster struct {
	// Always "roster".
	What string `json:"what"`

	Week WeekTag `json:"week"`

	Team string `json:"team"`

	// The opponent's.
	Them bool `json:"them"`

	Days []DayTag `json:"days"`

	// The day the spots are from.
	Spots *DayTag `json:"spots"`

	Rows []RosterRow `json:"rows"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// RosterRow: A roster spot, and who is in it.
type RosterRow struct {
	Slot string `json:"slot"`

	Group SeatGroup `json:"group"`

	// None: an open spot.
	Player *ShellPlayer `json:"player"`

	// Each day's game, none on a day without one.
	Days []*RosterCell `json:"days"`

	// His games still to finish, those he is ruled out of left out.
	Left int `json:"left"`

	// Expected points a game this week, and over the rest of the season.
	Worth *float64 `json:"worth"`

	Season *float64 `json:"season"`

	Health *string `json:"health"`

	// Why he is out, or may be.
	Reason *string `json:"reason"`

	Notes []string `json:"notes"`
}

// RosterCell: A player's game on a day.
type RosterCell struct {
	State CellState `json:"state"`

	Opp *string `json:"opp"`

	// Scored, or expected.
	Points *float64 `json:"points"`

	Counts bool `json:"counts"`
}

// TerminalReadGames: A night's games.
type TerminalReadGames struct {
	// Always "games".
	What string `json:"what"`

	// YYYY-MM-DD, and "Tue 12/22".
	Date string `json:"date"`

	Label string `json:"label"`

	// The night's day of the team's week; none outside a team, and on a night of another week.
	Day *DayTag `json:"day"`

	Games []NightGame `json:"games"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// NightGame: One of them, and who of the matchup plays in it.
type NightGame struct {
	ID *string `json:"id"`

	Away string `json:"away"`

	Home string `json:"home"`

	AwayScore *int `json:"awayScore"`

	HomeScore *int `json:"homeScore"`

	State NightGameState `json:"state"`

	// "7:30P", "Q3 4:12", "final".
	When string `json:"when"`

	// Who of the matchup plays in it, those in the lineup first.
	You []NightGamePlayer `json:"you"`

	Opp []NightGamePlayer `json:"opp"`
}

// NightGamePlayer: A player of the matchup who plays in it.
type NightGamePlayer struct {
	Player TerminalPlayer `json:"player"`

	// Scored so far; none before the tip.
	Points *float64 `json:"points"`

	// In the lineup, so his points count.
	Counts bool `json:"counts"`

	Health *string `json:"health"`
}

// TerminalReadPickups: The pickups scheduled, what became of the last week's, and the adds left.
type TerminalReadPickups struct {
	// Always "pickups".
	What string `json:"what"`

	Week WeekTag `json:"week"`

	Adds *MatchupAdds `json:"adds"`

	// Still to be made, soonest first.
	Waiting []PickupRow `json:"waiting"`

	// The last week's, newest first.
	Done []PickupRow `json:"done"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// PickupRow: A pickup, as the shell prints it.
type PickupRow struct {
	ID int `json:"id"`

	// The day it is for: "Thu 12/24".
	Day string `json:"day"`

	Add TerminalPlayer `json:"add"`

	Team *string `json:"team"`

	Drop *TerminalPlayer `json:"drop"`

	Status string `json:"status"`

	// When it is tried, or was made, on the reader's clock: "Wed 12/23 7:05P". None once it is due.
	At *string `json:"at"`

	// Why it waits, where he went, or why it didn't go through.
	Note *string `json:"note"`

	// A stream lane's: the lane made it and cancels it.
	Lane bool `json:"lane"`
}

// WritePlanRequest: One write asked of a team's week, with the facts the desk reads for it.
type WritePlanRequest struct {
	// The team's week, as `/v1/week` takes it.
	Week WeekFacts `json:"week"`

	// The stream lanes, pickups still to be made, protections and add limits a write is checked against,
	// and the pool's teams' games.
	Desk *DeskFacts `json:"desk,omitzero"`

	// The free agents the market's search lists for the week: an `add` names one of them. Left out, it
	// reads as [].
	Pool []MarketFreeAgent `json:"pool,omitzero"`

	// The write, and where it was typed.
	Ask WriteAsk `json:"ask"`
}

// WriteAsk: The write that was typed, and where.
type WriteAsk struct {
	// The team's name, as the plan prints it.
	Team string `json:"team"`

	// The day the prompt is in, by index; none: today (a lineup write) or now (an add or a drop).
	Day *int `json:"day,omitzero"`

	Op WriteOp `json:"op"`

	// The reader's IANA zone, for tip times; ET when none or unknown.
	Tz *string `json:"tz,omitzero"`

	// `auto` on today: today's lineup as the lineup editor fills it, which knows ESPN's locks and Dime's
	// pins; the slot of each player it moves.
	Today [][2]int `json:"today,omitzero"`
}

// WriteOpSwap: Each takes the other's spot.
type WriteOpSwap struct {
	// Always "swap".
	Kind string `json:"kind"`

	A int `json:"a"`

	B int `json:"b"`
}

// WriteOpStart: Into the first open spot he can play, or in place of a starter with no game.
type WriteOpStart struct {
	// Always "start".
	Kind string `json:"kind"`

	P int `json:"p"`
}

// WriteOpBench: To the bench.
type WriteOpBench struct {
	// Always "bench".
	Kind string `json:"kind"`

	P int `json:"p"`
}

// WriteOpDrop: Off the roster, now.
type WriteOpDrop struct {
	// Always "drop".
	Kind string `json:"kind"`

	P int `json:"p"`
}

// WriteOpAdd: A free agent picked up, into an open spot (`drop` none) or in place of one of yours; on
// a later day the prompt is in, a pickup scheduled for that day.
type WriteOpAdd struct {
	// Always "add".
	Kind string `json:"kind"`

	Fa int `json:"fa"`

	Drop *int `json:"drop,omitzero"`

	// Scheduled, he stays on the bench of a full lineup, where he would start over a starter with no
	// game.
	Bench bool `json:"bench"`
}

// WriteOpIr: An injured player to an IR spot.
type WriteOpIr struct {
	// Always "ir".
	Kind string `json:"kind"`

	P int `json:"p"`
}

// WriteOpAuto: The best lineup for the day, or for every day left in the week.
type WriteOpAuto struct {
	// Always "auto".
	Kind string `json:"kind"`

	Week bool `json:"week"`
}

// WriteOpCancel: A pickup scheduled for a later day, called off.
type WriteOpCancel struct {
	// Always "cancel".
	Kind string `json:"kind"`

	Pickup int `json:"pickup"`
}

// WriteOpSet: Each `[player, slot]` into that slot on the day, as one lineup write: a lineup Dime
// proposed (a chip), checked as ESPN checks any lineup.
type WriteOpSet struct {
	// Always "set".
	Kind string `json:"kind"`

	Moves [][]int `json:"moves"`
}

// WritePlanAnswer: What a write will do and the write that makes it: `plan` with `write`, or `error`
// alone.
type WritePlanAnswer struct {
	Plan *WritePlan `json:"plan,omitzero"`

	Write PlannedWrite `json:"write,omitzero"`

	// Why it can't be made, for the person who typed it.
	Error *string `json:"error,omitzero"`

	// How long it took to work out, in milliseconds.
	Ms float64 `json:"ms"`
}

// WritePlan: What a write will do, as the shell prints it. Its `id`, which names the kept plan to its
// send, is the backend's to give.
type WritePlan struct {
	// `lineup`, `add`, `drop` or `cancel`.
	Kind string `json:"kind"`

	Team string `json:"team"`

	// "Tue 12/22": the lineup's day, or the day a pickup is scheduled for.
	Day *string `json:"day"`

	Moves []WritePlanMove `json:"moves"`

	// The lineups of a plan for several days, soonest first; `day` and `moves` are a single day's.
	Days []WritePlanDay `json:"days,omitzero"`

	// The days after it that ESPN carries the lineup into ("Wed–Sun").
	Carries *string `json:"carries"`

	Add *WritePlanPlayer `json:"add"`

	// The free agent's games from the day he counts (`lands`).
	Games *int `json:"games"`

	// The day he counts from ("Wed"); "then" for a day the week doesn't name.
	Lands *string `json:"lands"`

	Drop *WritePlanPlayer `json:"drop"`

	// "Made now, counts today".
	Timing *string `json:"timing"`

	// The day a drop made after today's first tip leaves the roster.
	Leaves *string `json:"leaves"`

	// Scheduled for a later day, not made now.
	Scheduled bool `json:"scheduled"`

	// The lineup is full on a scheduled pickup's day, and he can start all the same; `benched` says
	// whether he does.
	Choice bool `json:"choice"`

	// The starter with no game who sits if he starts; none when others only shift to make room.
	Over *WritePlanPlayer `json:"over"`

	// He joins the bench on his day, and nobody sits for him.
	Benched bool `json:"benched"`

	// What it does to the week, as projected.
	Gain *float64 `json:"gain"`

	// Adds left this matchup before this one.
	AddsLeft *int `json:"addsLeft"`
}

// WritePlanMove: One move of a lineup plan.
type WritePlanMove struct {
	Who TerminalPlayer `json:"who"`

	// "start", "bench" or "move".
	Role string `json:"role"`

	From string `json:"from"`

	To string `json:"to"`

	// "@LAL 7:30P".
	Game *string `json:"game"`

	// "out", "day to day".
	Status *string `json:"status"`

	Proj *float64 `json:"proj"`

	HasGame bool `json:"hasGame"`
}

// WritePlanDay: One day's lineup in a plan for several.
type WritePlanDay struct {
	// "Tue 12/22"
	Day string `json:"day"`

	Moves []WritePlanMove `json:"moves"`
}

// WritePlanPlayer: A player in a plan.
type WritePlanPlayer struct {
	Who TerminalPlayer `json:"who"`

	// "SAS", "PF/C · SAS".
	Team *string `json:"team"`

	// His rest-of-season value a game (none: his average stands in).
	Ros *float64 `json:"ros"`

	Avg *float64 `json:"avg"`
}

// PlannedWriteLineup: Lineup moves on one ESPN day (`LineupEditorService.apply_manual`).
type PlannedWriteLineup struct {
	// Always "lineup".
	Kind string `json:"kind"`

	Day int `json:"day"`

	ScoringPeriodID int `json:"scoring_period_id"`

	RosterVersion string `json:"roster_version"`

	Moves []LineupMove `json:"moves"`
}

// LineupMove: One slot change: from the slot ESPN's board shows to the one asked for.
type LineupMove struct {
	PlayerID int `json:"player_id"`

	FromSlotID int `json:"from_slot_id"`

	ToSlotID int `json:"to_slot_id"`
}

// PlannedWriteLineups: Several days' lineups, made in turn, soonest first: ESPN carries each into the
// days after it.
type PlannedWriteLineups struct {
	// Always "lineups".
	Kind string `json:"kind"`

	Days []PlannedDayLineup `json:"days"`
}

// PlannedDayLineup: A day's whole lineup.
type PlannedDayLineup struct {
	Day int `json:"day"`

	ScoringPeriodID int `json:"scoring_period_id"`

	// Every player's slot, so what is sent is the plan whatever an earlier day's write carried in.
	Lineup [][2]int `json:"lineup"`

	// Its moves from the lineup it will find, as the plan prints them.
	Moves []LineupMove `json:"moves"`
}

// PlannedWriteTransact: An add, a drop or both, made now on today's board
// (`RosterTransactionService.apply`).
type PlannedWriteTransact struct {
	// Always "transact".
	Kind string `json:"kind"`

	Add *int `json:"add"`

	Drop *int `json:"drop"`

	ScoringPeriodID int `json:"scoring_period_id"`

	RosterVersion string `json:"roster_version"`
}

// PlannedWriteSchedule: A pickup for a later day, made before that day's games
// (`ScheduledPickupService.schedule`). `start_over_idle`: on a full lineup he starts over a starter
// with no game, which the plan has to have said (`Plan::choice`).
type PlannedWriteSchedule struct {
	// Always "schedule".
	Kind string `json:"kind"`

	Add int `json:"add"`

	Drop *int `json:"drop"`

	Day int `json:"day"`

	ScoringPeriodID int `json:"scoring_period_id"`

	StartOverIdle bool `json:"start_over_idle"`
}

// PlannedWriteCancel: A pickup still to be made, called off (`ScheduledPickupService.cancel`).
type PlannedWriteCancel struct {
	// Always "cancel".
	Kind string `json:"kind"`

	Pickup int `json:"pickup"`
}

// StreamPlanPath is where StreamPlan is served (POST).  Takes a PlanRequest, answers a StreamPlan.
func StreamPlanPath() string {
	return "/v1/stream/plan"
}

// LeagueProjectionPath is where LeagueProjection is served (POST).  Takes a LeagueRequest, answers a
// LeagueProjection.
func LeagueProjectionPath() string {
	return "/v1/league/projection"
}

// LeagueValuesPath is where LeagueValues is served (POST).  Takes a ValuesRequest, answers a
// LeagueValues.
func LeagueValuesPath() string {
	return "/v1/league/values"
}

// LeagueMovePath is where LeagueMove is served (POST).  Takes a MoveRequest, answers a MoveTest.
func LeagueMovePath() string {
	return "/v1/league/move"
}

// LeagueLinePath is where LeagueLine is served (POST).  Takes a LineAsk, answers a LeagueLine.
func LeagueLinePath() string {
	return "/v1/league/line"
}

// LeagueTradesPath is where LeagueTrades is served (POST).  Takes a TradesRequest, answers a
// FoundTrades.
func LeagueTradesPath() string {
	return "/v1/league/trades"
}

// BoardsDailyPath is where BoardsDaily is served (POST).  Takes a DailyRequest, answers a DailyAnswer.
func BoardsDailyPath() string {
	return "/v1/boards/daily"
}

// BoardsStandardPath is where BoardsStandard is served (POST).  Takes a StandardRequest, answers a
// StandardAnswer.
func BoardsStandardPath() string {
	return "/v1/boards/standard"
}

// LedgerScorePath is where LedgerScore is served (POST).  Takes a LedgerRequest, answers a
// LedgerAnswer.
func LedgerScorePath() string {
	return "/v1/ledger/score"
}

// DayPlanPath is where DayPlan is served (POST).  Takes a DayRequest, answers a DayAnswer.
func DayPlanPath() string {
	return "/v1/day/plan"
}

// DraftBoardPath is where DraftBoard is served (POST).  Takes a DraftRequest, answers a DraftAnswer.
func DraftBoardPath() string {
	return "/v1/draft/board"
}

// DraftRecapPath is where DraftRecap is served (POST).  Takes a RecapRequest, answers a RecapAnswer.
func DraftRecapPath() string {
	return "/v1/draft/recap"
}

// DraftMockPath is where DraftMock is served (POST).  Takes a MockRequest, answers a MockAnswer.
func DraftMockPath() string {
	return "/v1/draft/mock"
}

// StatsCategoriesPath is where StatsCategories is served (POST).  Takes a StatsRequest, answers a
// StatsAnswer.
func StatsCategoriesPath() string {
	return "/v1/stats/categories"
}

// StreamersRankPath is where StreamersRank is served (POST).  Takes a StreamRequest, answers a
// StreamAnswer.
func StreamersRankPath() string {
	return "/v1/streamers/rank"
}

// PlayersSeasonPath is where PlayersSeason is served (POST).  Takes a SeasonRequest, answers a
// SeasonAnswer.
func PlayersSeasonPath() string {
	return "/v1/players/season"
}

// MatchupWhatifPath is where MatchupWhatif is served (POST).  Takes a MatchupRequest, answers a
// MatchupAnswer.
func MatchupWhatifPath() string {
	return "/v1/matchup/whatif"
}

// GamesChancePath is where GamesChance is served (POST).  Takes a ChanceRequest, answers a
// ChanceAnswer.
func GamesChancePath() string {
	return "/v1/games/chance"
}

// LinesPath is where Lines is served (POST).  Takes a LinesRequest, answers a LinesResponse.
func LinesPath() string {
	return "/v1/lines"
}

// MorningPath is where Morning is served (POST).  Takes a MorningRequest, answers a MorningAnswer.
func MorningPath() string {
	return "/v1/morning"
}

// MorningTryPath is where MorningTry is served (POST).  Takes a TryRequest, answers a TryAnswer.
func MorningTryPath() string {
	return "/v1/morning/try"
}

// MorningScorePath is where MorningScore is served (POST).  Takes a ScoreRequest, answers a
// ScoreAnswer.
func MorningScorePath() string {
	return "/v1/morning/score"
}

// NotesStandingPath is where NotesStanding is served (POST).  Takes a StandingRequest, answers a
// StandingAnswer.
func NotesStandingPath() string {
	return "/v1/notes/standing"
}

// StatusFitPath is where StatusFit is served (POST).  Takes a StatusFitRequest, answers a StatusFit.
func StatusFitPath() string {
	return "/v1/status/fit"
}

// RefitPath is where Refit is served (POST).  Takes a RefitRequest, answers a Refit.
func RefitPath() string {
	return "/v1/refit"
}

// RefitTrialPath is where RefitTrial is served (POST).  Takes a TrialRequest, answers a Trial.
func RefitTrialPath() string {
	return "/v1/refit/trial"
}

// RerunPath is where Rerun is served (POST).  Takes a RerunRequest, answers a RerunAnswer.
func RerunPath() string {
	return "/v1/rerun"
}

// ExperimentsPath is where Experiments is served (POST).  Takes an ExperimentsRequest, answers an
// ExperimentsAnswer.
func ExperimentsPath() string {
	return "/v1/experiments"
}

// PreseasonPath is where Preseason is served (POST).  Takes a PreseasonRequest, answers a
// PreseasonAnswer.
func PreseasonPath() string {
	return "/v1/preseason"
}

// TeamWeekPath is where TeamWeek is served (POST).  Takes a WeekRequest, answers a WeekAnswer.
func TeamWeekPath() string {
	return "/v1/week"
}

// WeekDeskPath is where WeekDesk is served (POST).  Takes a DeskRequest, answers a DeskView.
func WeekDeskPath() string {
	return "/v1/desk"
}

// WeekDeskMarketPath is where WeekDeskMarket is served (POST).  Takes a PoolRequest, answers a
// PoolAnswer.
func WeekDeskMarketPath() string {
	return "/v1/desk/pool"
}

// TerminalMacroPath is where TerminalMacro is served (POST).  Takes a MacroRequest, answers a
// MacroAnswer.
func TerminalMacroPath() string {
	return "/v1/terminal/macro"
}

// TerminalReadPath is where TerminalRead is served (POST).  Takes a TerminalReadRequest, answers a
// TerminalRead.
func TerminalReadPath() string {
	return "/v1/terminal/read"
}

// TerminalPlanPath is where TerminalPlan is served (POST).  Takes a WritePlanRequest, answers a
// WritePlanAnswer.
func TerminalPlanPath() string {
	return "/v1/terminal/plan"
}
