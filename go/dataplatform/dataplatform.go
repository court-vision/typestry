// Code generated from schemas/data-platform.json by python -m gen. DO NOT EDIT.

// Package dataplatform is the contract of the Court Vision data platform. What the data platform
// answers the services that call it, and the live sheet the browser gets.
package dataplatform

// NBAGameID is a game in the NBA's numbering (nba.games.game_id).
type NBAGameID string

// NBAPlayerID is a player in the NBA's numbering (nba.players.id).
type NBAPlayerID int

// ESPNPlayerID is a player in ESPN's numbering, not the NBA's.
type ESPNPlayerID int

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

	// No game is on: no games today, more than 15 minutes before the first tip, or every game final and
	// stored. Nothing was read, and gofer asks every 15 s instead of every 5 until an answer isn't quiet.
	// A run that read box scores, or lost the run lock to one that is reading them, is not quiet.
	Quiet bool `json:"quiet"`

	// the night as this run left it; null when nothing ran, or when it could not be read back
	Sheet *LiveSheet `json:"sheet,omitzero"`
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

// TriggerLiveStatsPath is where TriggerLiveStats is served (POST). Read the live box scores into
// nba.live_player_stats, and answer with the night as the run left it. Called every 5 seconds by
// gofer's live-stats job while a game is on. Self-gates against the game schedule: returns at once,
// without a run, if no games are scheduled today, if it is more than 15 minutes before tip-off, or
// once every game is final and stored. Those answers say `quiet`, and gofer then asks every 15 seconds
// until one isn't. After a run the answer carries the night's `sheet` (services/live_sheet.py), which
// gofer hands to the live wire for the open screens. The answer is part of this service's contract
// (schemas/live_stats.py). Answers a LiveStatsResponse.
func TriggerLiveStatsPath() string {
	return "/v1/internal/pipelines/live-stats"
}
