package dataplatform

import (
	"encoding/json"
	"testing"
)

// The clock and the live wire pass the sheet on through its struct: every field has a place, with the
// name and form it has on the wire, and what is null stays there as null.
func TestASheetComesThroughUnchanged(t *testing.T) {
	const sent = `{"game_date":"2026-12-22","written_at":"2026-12-23T01:30:00.250000","games":[` +
		`{"game_id":"0022600400","home_team":"SAS","away_team":"DAL","home_score":61,"away_score":58,"period":3,` +
		`"game_clock":"PT08M12.00S","game_status":2,"captured_at":"2026-12-23T01:30:00.100000"},` +
		`{"game_id":"0022600401","home_team":"LAL","away_team":"GSW","home_score":0,"away_score":0,"period":null,` +
		`"game_clock":null,"game_status":1,"captured_at":null}],"lines":[` +
		`{"player_id":1641705,"espn_id":5104157,"player_name":"Victor Wembanyama","game_id":"0022600400",` +
		`"game_date":"2026-12-22","game_status":2,"period":3,"game_clock":"PT08M12.00S","fpts":41,"pts":22,"reb":9,` +
		`"ast":3,"stl":1,"blk":4,"tov":2,"min":27,"fgm":8,"fga":15,"fg3m":2,"fg3a":5,"ftm":4,"fta":5,` +
		`"last_updated":"2026-12-23T01:30:00.250000"},` +
		`{"player_id":1642000,"espn_id":null,"player_name":"Nikola Đurišić","game_id":"0022600400",` +
		`"game_date":"2026-12-22","game_status":2,"period":null,"game_clock":null,"fpts":0,"pts":0,"reb":0,` +
		`"ast":0,"stl":0,"blk":0,"tov":0,"min":0,"fgm":0,"fga":0,"fg3m":0,"fg3a":0,"ftm":0,"fta":0,` +
		`"last_updated":null}]}`
	var sheet LiveSheet
	if err := json.Unmarshal([]byte(sent), &sheet); err != nil {
		t.Fatal(err)
	}
	if back, err := json.Marshal(sheet); err != nil || string(back) != sent {
		t.Fatalf("sent %s\npassed on %s (%v)", sent, back, err)
	}
}
