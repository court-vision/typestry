// Code generated from schemas/data-platform.json by python -m gen. DO NOT EDIT.

// Package dataplatform is the contract of the Court Vision data platform. What the data platform
// answers the services that call it, and what the live wire sends the browser.
package dataplatform

import (
	"time"
)

// LiveGameID is a game in its sport's own numbering: the NBA's for basketball (nba.games.game_id).
type LiveGameID string

// NBAGameID is a game in the NBA's numbering (nba.games.game_id).
type NBAGameID string

// NBAPlayerID is a player in the NBA's numbering (nba.players.id).
type NBAPlayerID int

// ESPNPlayerID is a player in ESPN's numbering, not the NBA's.
type ESPNPlayerID int

// GamePlayID is a play within its game: the NBA's action number.
type GamePlayID int

// TeamID is a team someone saved in Court Vision (usr.teams.team_id), not an NBA team.
type TeamID int

// NewsItemID is a stored news item (nba.news_items.id).
type NewsItemID int

// LeagueID is a fantasy league as Court Vision keeps it (usr.leagues.id), not ESPN's number for it.
type LeagueID int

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

// GameStands: How far a game is, for whoever decides when it is read.
type GameStands string

const (
	// it hasn't begun
	GameStandsAhead GameStands = "ahead"

	// it is being played
	GameStandsOn GameStands = "on"

	// it is over, and its numbers can still be corrected: it is read some minutes more
	GameStandsFinal GameStands = "final"

	// it is over and stored for good: there is nothing left to read
	GameStandsStored GameStands = "stored"
)

// TimedObject: An object of the flows service that this service gives a time.
type TimedObject string

const (
	// one game night, by its date: the post-game pipelines
	TimedObjectNight TimedObject = "Night"

	// one day's rankings, by its date: the projection, the boards, the scores and the analyst
	TimedObjectMorning TimedObject = "Morning"

	// a list of pipelines run for one date, by the list's name and the date: `night/2026-12-28`
	TimedObjectPlan TimedObject = "Plan"

	// a job of the calendar, by its name
	TimedObjectCalendar TimedObject = "Calendar"

	// an outside source, by its name: read on the clock's beat
	TimedObjectSource TimedObject = "Source"

	// what the stored news says about a player's next game, read by a model. The key is `nba`
	TimedObjectNewsReader TimedObject = "NewsReader"

	// a team somebody saved, by its id. Not given a time from here any more: the backend is told what
	// came in, and says whose times it moves
	TimedObjectTeam TimedObject = "Team"

	// a fantasy league somebody here has a team in, by its id: whether ESPN's answer about it has changed
	TimedObjectLeague TimedObject = "League"
)

// Verdict: Whether a player plays, as every source together has it.
type Verdict string

const (
	// he doesn't play
	VerdictOut Verdict = "out"

	// he most likely doesn't
	VerdictDoubtful Verdict = "doubtful"

	// it is open
	VerdictQuestionable Verdict = "questionable"

	// he is hurt, and nobody has said more about the game
	VerdictDayToDay Verdict = "day_to_day"

	// he most likely plays
	VerdictProbable Verdict = "probable"

	// he plays, or nothing says he doesn't
	VerdictAvailable Verdict = "available"

	// the sources don't settle it
	VerdictUnknown Verdict = "unknown"
)

// Outcome: How a run of a pipeline went.
type Outcome string

const (
	// it stored what it is for
	OutcomeDone Outcome = "done"

	// its source doesn't have it yet
	OutcomeNotReady Outcome = "not_ready"

	// it broke
	OutcomeFailed Outcome = "failed"

	// another run of the same pipeline is going
	OutcomeBusy Outcome = "busy"
)

// NightState: Where a game night stands, as live stats has it. It is a state and not a change: gofer's
// clock sends it on until it is taken, and again when it reads differently, and a repeat changes
// nothing.
type NightState struct {
	// which night, an Eastern date (YYYY-MM-DD)
	Night string `json:"night"`

	// every game of the night is final and its final box score is stored
	Final bool `json:"final"`

	// when a final box score's lines last went into the game log, which the pricing engine reads
	LinesAt *time.Time `json:"lines_at,omitzero"`
}

// Taken: What an object answers something it is told.
type Taken struct {
	// when it acts on it; none when it had nothing to do about it
	DueAt *time.Time `json:"due_at,omitzero"`
}

// Tick: The clock's beat for a source: read it now.
type Tick struct {
	// when the beat was
	At time.Time `json:"at"`
}

// Poke: Something the pricing engine reads has changed: it prices again.
type Poke struct {
	// what changed, for the logs
	Why string `json:"why"`
}

// LiveGamesResponse: The envelope around the games.
type LiveGamesResponse struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data LiveGames `json:"data"`
}

// LiveGames: The games of tonight and of the next two days.
type LiveGames struct {
	Games []LiveGame `json:"games"`

	// Where tonight stands, once a game of it has begun: a clock that starts after the last game has
	// nothing left to read, and still tells the night's flow. Basketball only.
	Night *NightState `json:"night,omitzero"`
}

// LiveGame: One game, by when it starts and how far it is.
type LiveGame struct {
	GameID LiveGameID `json:"game_id"`

	// When it is to start. A read's answer says it again, so a game that was moved is waited for at its
	// new time; null there when nothing stored says (a preseason game), and what the list said stands. In
	// the list it is always given: noon in New York on its day while the league hasn't set a time.
	StartsAt *time.Time `json:"starts_at,omitzero"`

	Stands GameStands `json:"stands"`
}

// LiveGamesAsk: Which games to read.
type LiveGamesAsk struct {
	Games []LiveGameID `json:"games"`
}

// LiveStatsResponse: The answer of a live-stats call.
type LiveStatsResponse struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data LiveStatsData `json:"data"`
}

// LiveStatsData: What one call for the live stats did.
type LiveStatsData struct {
	PipelineName string `json:"pipeline_name"`

	// how the run went, or "skipped" when the route answered without one
	Status string `json:"status"`

	RecordsProcessed int `json:"records_processed"`

	GamesTotal int `json:"games_total"`

	// every game of the night is final
	AllGamesComplete bool `json:"all_games_complete"`

	DurationSeconds *float64 `json:"duration_seconds,omitzero"`

	// How each game of tonight stands now, and any other that was asked for. One that was asked for and
	// isn't here is no game of tonight's or of a day to come: it isn't asked for again. Null when that,
	// or the night they make up, could not be read: ask again.
	Games []LiveGame `json:"games,omitzero"`

	// Nothing was read: for a clock from before it named its games, which then asks every 15 s instead of
	// every 5. Deprecated: it is going away.
	Quiet bool `json:"quiet"`

	// the night as this run left it; null when nothing ran, or when it could not be read back
	Sheet *LiveSheet `json:"sheet,omitzero"`

	// The games whose plays are to be read now: those in play, and those just over until their plays have
	// been read to the end or the night has settled (its box scores stored for good, 15 minutes after the
	// last final; the night's own run reads what is left). Only named beside a sheet. gofer asks POST
	// /v1/internal/live-plays for them, beside this call's own beat, so a slow read of the plays holds up
	// no stat line. Null when there are none.
	PlaysDue []NBAGameID `json:"plays_due,omitzero"`

	// where the night stands, for the flow that runs it; null on a night without games in nba.games (the
	// preseason, which no flow runs), and when it could not be read
	Night *NightState `json:"night,omitzero"`
}

// LiveSheet: The night as a live run left it, or the part of it that changed.
type LiveSheet struct {
	// the night, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// the newest stamp on the sheet: UTC, written without an offset
	WrittenAt *string `json:"written_at"`

	Games []LiveSheetGame `json:"games"`

	Lines []LiveSheetLine `json:"lines"`
}

// LiveSheetGame: A game's newest score snapshot (nba.live_game_score_snapshots).
type LiveSheetGame struct {
	GameID NBAGameID `json:"game_id"`

	HomeTeam string `json:"home_team"`

	AwayTeam string `json:"away_team"`

	HomeScore int `json:"home_score"`

	AwayScore int `json:"away_score"`

	Period *int `json:"period"`

	// time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S)
	GameClock *string `json:"game_clock"`

	// 1 scheduled, 2 in play, 3 final
	GameStatus int `json:"game_status"`

	// when the snapshot was taken: UTC, written without an offset
	CapturedAt *string `json:"captured_at"`
}

// LiveSheetLine: One player's line in one game as the run left it: the fields of the backend's GET
// /v1/live/players/today (LivePlayerItem), so a screen can lay it over the answer it holds.
type LiveSheetLine struct {
	PlayerID NBAPlayerID `json:"player_id"`

	ESPNID *ESPNPlayerID `json:"espn_id"`

	PlayerName string `json:"player_name"`

	GameID NBAGameID `json:"game_id"`

	// the night, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// 1 scheduled, 2 in play, 3 final
	GameStatus int `json:"game_status"`

	Period *int `json:"period"`

	// time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S)
	GameClock *string `json:"game_clock"`

	Fpts int `json:"fpts"`

	Pts int `json:"pts"`

	Reb int `json:"reb"`

	Ast int `json:"ast"`

	Stl int `json:"stl"`

	Blk int `json:"blk"`

	Tov int `json:"tov"`

	Min int `json:"min"`

	Fgm int `json:"fgm"`

	Fga int `json:"fga"`

	Fg3M int `json:"fg3m"`

	Fg3A int `json:"fg3a"`

	Ftm int `json:"ftm"`

	Fta int `json:"fta"`

	// when the line was written, which every run does: UTC, written without an offset
	LastUpdated *string `json:"last_updated"`
}

// LivePlaysRequest: Which games to read the plays of.
type LivePlaysRequest struct {
	// the night, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	Games []NBAGameID `json:"games"`
}

// LivePlaysResponse: The answer of a live-plays call.
type LivePlaysResponse struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data LivePlaysData `json:"data"`
}

// LivePlaysData: What one call for the plays did.
type LivePlaysData struct {
	// a game whose plays did not change is not here
	Changes []PlaysChange `json:"changes"`

	// asked for, and the NBA's file could not be read, or its plays could not be stored. The next
	// live-stats answer names them again
	Unread []NBAGameID `json:"unread"`
}

// PlaysChange: What changed in one game's plays, from the revision before `rev`.
type PlaysChange struct {
	GameID NBAGameID `json:"game_id"`

	// the night, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// Each change adds one. A subscriber at `rev` - 1 lays this over what it has; one further back has
	// missed a change and reads the game again. The first is 1, on no plays.
	Rev int `json:"rev"`

	// the game is over
	Final bool `json:"final"`

	// new, or changed: each replaces the play with its `play_id`
	Plays []GamePlay `json:"plays"`

	// taken back by the NBA
	Gone []GamePlayID `json:"gone"`
}

// GamePlay: One play, in Court Vision's words: the fields of the backend's GET
// /v1/games/{date}/{game_id}/plays, so a screen can lay it over the answer it holds, and when it
// happened.
type GamePlay struct {
	PlayID GamePlayID `json:"play_id"`

	// its place in the game: plays sorted by this are in order. A late entry gets the place it belongs in
	Position int `json:"position"`

	// 1-4, then 5 and up for overtimes
	Period int `json:"period"`

	// time left in the period, an ISO 8601 duration as the NBA writes it (PT07M23.00S)
	Clock string `json:"clock"`

	// the NBA's word: 2pt, 3pt, heave, freethrow, rebound, steal, block, turnover, foul, violation,
	// substitution, timeout, jumpball, period, game; others can appear
	Kind string `json:"kind"`

	// whose play it is; null for the game's own, such as a period's end
	Team *string `json:"team"`

	// null for a team's play
	PlayerID *NBAPlayerID `json:"player_id"`

	// his name as the NBA shortens it (V. Wembanyama)
	Player *string `json:"player"`

	// what happened, without the player's name
	Words string `json:"words"`

	// what goes beside it: the assist, his points so far
	Note *string `json:"note"`

	// whether a shot or a free throw went in; null for any other play
	Made *bool `json:"made"`

	// points it scored
	Points int `json:"points"`

	// after it
	HomeScore int `json:"home_score"`

	AwayScore int `json:"away_score"`

	// everyone in it: whose play it is, the assister, the fouled
	Players []NBAPlayerID `json:"players"`

	HappenedAt *time.Time `json:"happened_at"`
}

// Look: An object asks what there is to do now.
type Look struct {
	// when it was due: a look that comes late is for the moment it was set for
	DueAt *time.Time `json:"due_at,omitzero"`

	// a Night's memory
	Night *NightMemory `json:"night,omitzero"`

	// the object's mark, as its last answer gave it; none: it has none yet
	Mark *string `json:"mark,omitzero"`

	// a League's: somebody has it open until then; none: nobody has
	OpenUntil *time.Time `json:"open_until,omitzero"`

	// a League's: somebody has been waiting since then to draw it, so only what they need is asked for,
	// and nothing is if it has been since; none: the look is the beat's own
	AskedAt *time.Time `json:"asked_at,omitzero"`
}

// NightMemory: What a Night object keeps of its night between looks: each answer carries the whole of
// it, and the next look sends it back.
type NightMemory struct {
	// live stats has every game final and stored
	Final bool `json:"final"`

	// the night's game log and season lines are stored, and what reads them has been told
	GameLogs bool `json:"game_logs"`

	// the record (nba.pipeline_batches) of the stretch of pipelines now running, while one is
	Batch *string `json:"batch,omitzero"`

	// what the games ahead read as when the last look answered (a fingerprint), so that a change is
	// passed on
	Schedule *string `json:"schedule,omitzero"`
}

// LookStepResp: The envelope around a look's answer.
type LookStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *LookAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// LookAnswer: What one look did, and what follows from it. A look does one thing (runs one pipeline,
// say) and answers now as its next time while there is more, so each thing is a step of its own in the
// flow. A pipeline that failed is an answer like any other, with the time it is tried again.
type LookAnswer struct {
	// what it did or found, in words, for the logs
	Did string `json:"did"`

	// when the object looks next; none when there is nothing left to come back for
	DueAt *time.Time `json:"due_at,omitzero"`

	// what the pricing engine reads has moved: it is poked
	Reprice bool `json:"reprice"`

	// the times this sets for other objects
	Timed []Timer `json:"timed"`

	// a Night's memory from here on
	Night *NightMemory `json:"night,omitzero"`

	// what the next look has to know of this one, for the object to keep and send back, unread; none:
	// what it keeps stands. A Source's says how far it has passed on what it stored: an answer carries
	// everything since the mark it was sent, so one that is lost loses nothing
	Mark *string `json:"mark,omitzero"`

	// the verdict changes teams may want a swap for, oldest first: each goes to its LateScratch object.
	// Left out, it reads as [].
	LateScratches []LateScratch `json:"late_scratches,omitzero"`

	// what Dime hears, by team. The backend works that out now, from what came in. Left out, it reads as
	// []. Deprecated: it is going away.
	Heard []Heard `json:"heard,omitzero"`

	// what the backend is told, for the teams it is about; none: nothing of that kind
	CameIn *CameIn `json:"came_in,omitzero"`

	// a League's: where our copy of it stands now, whether or not this look changed it, so that a version
	// that didn't get through to the open pages goes with the next look; none: there is no copy, or ESPN
	// didn't answer
	League *LeagueAt `json:"league,omitzero"`
}

// Timer: When an object has to look next.
type Timer struct {
	// which kind of object
	Object TimedObject `json:"object"`

	// which one
	Key string `json:"key"`

	// when it is due
	DueAt time.Time `json:"due_at"`
}

// LateScratch: A player's verdict for a game not yet tipped has changed, and teams that have him may
// want a swap.
type LateScratch struct {
	// who
	PlayerID NBAPlayerID `json:"player_id"`

	// the night of his game, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// what it is now: out, doubtful or available
	Verdict Verdict `json:"verdict"`

	// what it was; none: he had no verdict before
	PreviousVerdict *Verdict `json:"previous_verdict,omitzero"`

	// the injury, as the source words it
	Reason *string `json:"reason,omitzero"`

	// which source decided it (nba.player_availability.decided_by)
	Source *string `json:"source,omitzero"`

	// when it changed: with the player and the night, which change this is
	ChangedAt time.Time `json:"changed_at"`
}

// Heard: What has come in about the players on a team Dime listens for. No answer has one any more
// (CameIn).
type Heard struct {
	// which team
	TeamID TeamID `json:"team_id"`

	// the players whose verdict changed
	Verdicts []VerdictKey `json:"verdicts"`

	// the news items about its players
	News []NewsItemID `json:"news"`
}

// VerdictKey: A player's verdict for one night, by its key: the reader reads the rest from the
// database.
type VerdictKey struct {
	// who
	PlayerID NBAPlayerID `json:"player_id"`

	// the night, an Eastern date (YYYY-MM-DD)
	GameDate string `json:"game_date"`
}

// CameIn: What a look found that somebody's team may be about. Whose it is, is the backend's to say.
type CameIn struct {
	// the players whose verdict became news before their game's tip
	Verdicts []VerdictKey `json:"verdicts"`

	// the news items stored that are about a player
	News []NewsItemID `json:"news"`

	// a game was added, dropped or moved to another day or time
	ScheduleMoved bool `json:"schedule_moved"`
}

// LeagueAt: Where our copy of a league stands: its version goes up with every change to what we keep
// of the league. The live wire passes it on to the open pages, which read the league again. Anybody
// can listen to the wire, so it never says more about a league than this.
type LeagueAt struct {
	LeagueID LeagueID `json:"league_id"`

	Version int `json:"version"`
}

// PlanStepResp: The envelope around a plan.
type PlanStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *PlanAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// PlanAnswer: A plan, or when it can be read: a night has none while its games are on.
type PlanAnswer struct {
	// what was found, in words, for the logs
	Said string `json:"said"`

	// none: not yet
	Plan *Plan `json:"plan,omitzero"`

	// when it can be read, if that is known
	Until *time.Time `json:"until,omitzero"`
}

// Plan: The pipelines to run for a date. The flow runs them one at a time, each once those before it
// are done, and tries again what failed or wasn't ready, until the plan closes.
type Plan struct {
	// the pipelines, each after those it follows
	Steps []PlanStep `json:"steps"`

	// when nothing is tried again any more
	ClosesAt time.Time `json:"closes_at"`
}

// PlanStep: One pipeline of a plan, and what the flow has to know to run it at the right time.
type PlanStep struct {
	// which one
	Pipeline string `json:"pipeline"`

	// the pipelines of the plan that have to be done first. Left out, it reads as [].
	After []string `json:"after,omitzero"`

	// when it goes ahead without those; none: it never does
	WithoutThemAt *time.Time `json:"without_them_at,omitzero"`

	// when its source has it at the earliest; none: at any time
	NotBefore *time.Time `json:"not_before,omitzero"`

	// how often it may fail; none: as often as there is time for
	Tries *int `json:"tries,omitzero"`

	// how long after a failure it is run again; none: as long as the flow waits for any
	RetryMinutes *int `json:"retry_minutes,omitzero"`

	// what each run of it is sent, unread
	Mark *string `json:"mark,omitzero"`
}

// RunPipeline: Run one pipeline of a plan now.
type RunPipeline struct {
	// which one
	Pipeline string `json:"pipeline"`

	// its step's mark
	Mark *string `json:"mark,omitzero"`
}

// RunStepResp: The envelope around a run's answer.
type RunStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *RunAnswer `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// RunAnswer: How one run went, and what follows from it. When to try again is the flow's to say. A
// time stands here only where the source has one.
type RunAnswer struct {
	// how it went
	Outcome Outcome `json:"outcome"`

	// what it did or found, in words, for the logs
	Said string `json:"said"`

	// beside `not_ready`: when the source has it. Beside `done`: it stored what there was, and more is
	// expected then. Never beside the others: a failure has no time of its own
	Until *time.Time `json:"until,omitzero"`

	// what the pricing engine reads has moved: it is poked
	Reprice bool `json:"reprice"`

	// the times this sets for other objects. Left out, it reads as [].
	Timed []Timer `json:"timed,omitzero"`

	// what the backend is told: that the schedule moved; none: nothing of that kind
	CameIn *CameIn `json:"came_in,omitzero"`

	// pipelines that what it stored calls for: they join the plan. Left out, it reads as [].
	Then []PlanStep `json:"then,omitzero"`
}

// TimersStepResp: The envelope around the timers.
type TimersStepResp struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data *Timers `json:"data,omitzero"`

	ErrorCode *string `json:"error_code,omitzero"`

	Timestamp *string `json:"timestamp,omitzero"`
}

// Timers: Every time that is set as the database has it now: what the flows service restores its own
// from.
type Timers struct {
	// one per object that has something to come back for
	Timers []Timer `json:"timers"`
}

// NightPricesResponse: Response for POST /v1/internal/night-prices.
type NightPricesResponse struct {
	Status APIStatus `json:"status"`

	Message string `json:"message"`

	Data NightPricesKept `json:"data"`
}

// NightPricesKept is a message.
type NightPricesKept struct {
	// (YYYY-MM-DD)
	GameDate string `json:"game_date"`

	// Players whose game that night is still to come
	Players int `json:"players"`

	// Prices stored: first ones of the day, and those that moved
	Kept int `json:"kept"`

	// Set once every game of the day has begun: gofer does not call again before then
	RestUntil *time.Time `json:"rest_until"`
}

// NightObject is the Restate object that these commands go to.
const NightObject = "Night"

// The commands the Court Vision data platform sends to Night, by the handler that takes each.
const (
	// Where the night stands: once it is final its post-game pipelines start, and each new final box
	// score has the engine price again. Sent by gofer's clock from each live-stats answer. Takes a
	// NightState, answers a Taken.
	NightStateCommand = "state"
)

// NightCommands is every one of them, for the service that serves Night to check itself against.
var NightCommands = []string{NightStateCommand}

// SourceObject is the Restate object that these commands go to.
const SourceObject = "Source"

// The commands the Court Vision data platform sends to Source, by the handler that takes each.
const (
	// Read the source now, and pass on what has changed since it was last passed on. The key is the
	// source's name. Sent by gofer's clock. Takes a Tick, answers a Taken.
	SourceTickCommand = "tick"
)

// SourceCommands is every one of them, for the service that serves Source to check itself against.
var SourceCommands = []string{SourceTickCommand}

// EngineObject is the Restate object that these commands go to.
const EngineObject = "Engine"

// The commands the Court Vision data platform sends to Engine, by the handler that takes each.
const (
	// Have the pricing engine read its tables again, two seconds from now: pokes that close together are
	// one run. The key is `nba`. Takes a Poke, answers a Taken.
	EnginePokeCommand = "poke"
)

// EngineCommands is every one of them, for the service that serves Engine to check itself against.
var EngineCommands = []string{EnginePokeCommand}

// ListLiveGamesPath is where ListLiveGames is served (GET). The games of a sport to read live, tonight
// and in the next two days: when each starts and how it stands. gofer's clock asks when it starts and
// once a day, and times its reads by the answer. A day without games in nba.games is looked up in the
// NBA's schedule file, which has the preseason. Answers a LiveGamesResponse.
func ListLiveGamesPath(sport string) string {
	return "/v1/internal/live-games/" + sport
}

// ReadNBAGamesPath is where ReadNBAGames is served (POST). Read the box scores of these NBA games into
// nba.live_player_stats, and answer with the night as the read left it. Called every 5 seconds by
// gofer's clock with the games that are on or about to be. A game that is stored for good isn't read
// again, and one that was moved to another day isn't read today; the answer's `games` says so. After a
// read the answer carries the night's `sheet` (services/live_sheet.py), which gofer hands to the live
// wire for the open screens, and names the games whose plays are due (`plays_due`), which gofer then
// asks for on their own. It also says where the night stands (`night`): gofer hands that to the
// night's durable flow, whose post-game work starts when every game is final and stored. The answer is
// part of this service's contract (schemas/live_stats.py). Takes a LiveGamesAsk, answers a
// LiveStatsResponse.
func ReadNBAGamesPath() string {
	return "/v1/internal/live-games/nba"
}

// TriggerLiveStatsPath is where TriggerLiveStats is served (POST). Read tonight's NBA games that have
// begun or are about to: a read by hand. The live loop is gofer's clock, which names its games
// (api/v1/live_games.py). A clock from before it did calls this one, every 5 seconds and every 15
// after an answer that says `quiet`. Answers a LiveStatsResponse.
//
// Deprecated: it is going away.
func TriggerLiveStatsPath() string {
	return "/v1/internal/pipelines/live-stats"
}

// ReadLivePlaysPath is where ReadLivePlays is served (POST). Read the plays of these games and answer
// with what changed since the last read: new plays, corrected ones, and the ones the NBA took back,
// each game under the revision it leads to. A game whose file could not be read, or whose plays could
// not be stored, is named in `unread` and costs the others nothing. Safe to call again: a play already
// kept changes nothing. Takes a LivePlaysRequest, answers a LivePlaysResponse.
func ReadLivePlaysPath() string {
	return "/v1/internal/live-plays"
}

// LookAtNightPath is where LookAtNight is served (POST). One look at a game night: run the next
// post-game pipeline that is due, or say when one is, or close the night. Takes a Look, answers a
// LookStepResp.
func LookAtNightPath(night string) string {
	return "/v1/internal/flows/nights/" + night + "/look"
}

// LookAtMorningPath is where LookAtMorning is served (POST). One look at a day's rankings: build the
// projection and the boards, then score the nights since, then run the analyst, one of them a look.
// Takes a Look, answers a LookStepResp.
func LookAtMorningPath(day string) string {
	return "/v1/internal/flows/mornings/" + day + "/look"
}

// ReadPlanPath is where ReadPlan is served (POST). The pipelines that a night or a morning has to run
// and what each needs, or when they can be read. Answers a PlanStepResp.
func ReadPlanPath(plan, day string) string {
	return "/v1/internal/flows/plans/" + plan + "/" + day + "/read"
}

// RunPlannedPath is where RunPlanned is served (POST). Run one pipeline of a plan now, and say how it
// went. Takes a RunPipeline, answers a RunStepResp.
func RunPlannedPath(plan, day string) string {
	return "/v1/internal/flows/plans/" + plan + "/" + day + "/run"
}

// LookAtCalendarPath is where LookAtCalendar is served (POST). Run a job of the calendar whose time
// has come, and say when it comes round next. Takes a Look, answers a LookStepResp.
func LookAtCalendarPath(job string) string {
	return "/v1/internal/flows/calendar/" + job + "/look"
}

// LookAtSourcePath is where LookAtSource is served (POST). Read an outside source if one of its feeds
// is due, store it, and pass on everything stored since the mark: what the engine reads, the late
// scratches, and what Dime hears. Takes a Look, answers a LookStepResp.
func LookAtSourcePath(source string) string {
	return "/v1/internal/flows/sources/" + source + "/look"
}

// LookAtLeaguePath is where LookAtLeague is served (POST). Ask ESPN whether a fantasy league has
// changed, and store what has in our copy of it. Takes a Look, answers a LookStepResp.
func LookAtLeaguePath(league string) string {
	return "/v1/internal/flows/leagues/" + league + "/look"
}

// LookAtUnreadNewsPath is where LookAtUnreadNews is served (POST). Ask the model what the unread news
// says about each player's next game, and store what it is sure of. Takes a Look, answers a
// LookStepResp.
func LookAtUnreadNewsPath() string {
	return "/v1/internal/flows/news-reader/look"
}

// ReadTimersPath is where ReadTimers is served (POST). Every time that is set, for the flows service
// to set the ones it doesn't hold. Answers a TimersStepResp.
func ReadTimersPath() string {
	return "/v1/internal/flows/timers"
}

// KeepNightPricesPath is where KeepNightPrices is served (POST). Keep what the engine says now of
// tonight's games: each player's first price of the day, and then every one a point or five points of
// chance away from the last one kept, until his game tips off. Nothing is asked of the engine before
// the morning's projection is stored. Once every game of the day has begun the answer carries
// `rest_until`, when the next day begins: gofer leaves the route alone until then. Safe to call again:
// a price already kept is not kept twice. Answers a NightPricesResponse.
func KeepNightPricesPath() string {
	return "/v1/internal/night-prices"
}
