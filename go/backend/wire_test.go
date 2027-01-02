package backend

import (
	"encoding/json"
	"testing"
)

// What the backend sends comes through its struct unchanged: every field has a
// place, with the name and form it has on the wire.
func TestACommandComesThroughUnchanged(t *testing.T) {
	const sent = `{"user_id":11,"team_id":24,"add_player_id":5104157,"drop_player_id":3078576,` +
		`"add_name":"Victor Wembanyama","add_team":"SAS","drop_name":"Derrick White","drop_team":"BOS",` +
		`"scoring_period_id":64,"nba_date":"2026-12-22","not_before_at":"2026-12-22T00:02:00Z",` +
		`"deadline_at":"2026-12-23T00:00:00Z","made_by_autopilot":true,"start_over_idle":true,"claim_on_waivers":true}`
	var cmd SchedulePickup
	if err := json.Unmarshal([]byte(sent), &cmd); err != nil {
		t.Fatal(err)
	}
	if back, err := json.Marshal(cmd); err != nil || string(back) != sent {
		t.Fatalf("sent %s\npassed on %s (%v)", sent, back, err)
	}
}

// A row belongs to the service that wrote it: an id past a float's precision,
// the order of its keys and its nulls reach the reader as they were written.
func TestARowIsPassedOnUnread(t *testing.T) {
	const sent = `{"outcome":"stored","pickup":{"id":9007199254740993,"fpts":22.0,"add":{"name":"Victor Wembanyama"},"drop":null}}`
	var answer PickupAnswer
	if err := json.Unmarshal([]byte(sent), &answer); err != nil {
		t.Fatal(err)
	}
	if back, err := json.Marshal(answer); err != nil || string(back) != sent {
		t.Fatalf("sent %s\npassed on %s (%v)", sent, back, err)
	}
}

// Nothing is null that the backend's model wouldn't take, and what may be left out is.
func TestWhatIsNotSetIsLeftOut(t *testing.T) {
	back, err := json.Marshal(PickupAnswer{Outcome: PickupOutcomeNotFound})
	if err != nil || string(back) != `{"outcome":"not_found"}` {
		t.Fatalf("got %s (%v)", back, err)
	}
}
