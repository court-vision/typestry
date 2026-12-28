// Code generated from schemas/notifier.json by python -m gen. DO NOT EDIT.

// Package notifier is the contract of the notifier. Sends a push or an email to a user, for any
// service that asks.
package notifier

// DeviceID is a browser that turned push on (usr.push_subscriptions.id).
type DeviceID int

// TeamID is a team someone saved in Court Vision (usr.teams.team_id), not an NBA team.
type TeamID int

// UserID is a Court Vision user (usr.users.user_id).
type UserID int

// Way: How a notification goes out.
type Way string

const (
	// a push to each of the user's devices, or an email when none takes it
	WayPush Way = "push"

	// an email
	WayEmail Way = "email"

	// a push and an email. It counts as sent only when the email went
	WayBoth Way = "both"

	// the way the user picked for this kind of alert, which may be not at all
	WayPick Way = "pick"
)

// Kind: A kind of alert that users pick a way for.
type Kind string

const (
	// the lineup moves to make before the first tip
	KindLineupAlert Kind = "lineup_alert"

	// auto-lineup set the lineup, or couldn't
	KindAutoLineup Kind = "auto_lineup"

	// the IR moves and pickups that Daily actions made, or that ESPN refused
	KindDailyActions Kind = "daily_actions"

	// what became of a scheduled pickup
	KindScheduledPickup Kind = "scheduled_pickup"

	// a stream lane's pickup, or that the lane paused or missed a day
	KindStreamLane Kind = "stream_lane"

	// the swap that a late scratch calls for, or made
	KindLateScratch Kind = "late_scratch"

	// Dime stopped itself on a team
	KindDimePaused Kind = "dime_paused"
)

// PushKey: What a browser needs before it can turn push on.
type PushKey struct {
	// The key a browser subscribes with (its applicationServerKey), in base64url
	PublicKey string `json:"public_key"`
}

// Notification: One notification for one user, with all its texts.
type Notification struct {
	// The email's text. A push needs it too, since one that no device takes goes by email
	Body string `json:"body"`

	By Way `json:"by"`

	// One of the user's devices, to see whether a push reaches it. It goes to that one alone, by push:
	// when it isn't taken, the answer has no devices, and no email goes instead
	DeviceID *DeviceID `json:"device_id,omitzero"`

	// Names this one notification. The same key sent to the same user again within a day arrives once,
	// whatever else it says by then (only a restart of the service in between can repeat a push, which
	// replaces the first on the phone). All callers share these names, so start yours with your service's
	// name, such as 'moxie/'
	Key string `json:"key"`

	// Which kind of alert it is. Needed when it goes by the user's own pick
	Kind *Kind `json:"kind,omitzero"`

	// What a push shows under the title, its first 240 characters. Left out, that is the first line of
	// body
	Line string `json:"line"`

	// A newer push with the same tag replaces the older one on the phone. Left out, it is the key
	Tag string `json:"tag"`

	// The team it is about, whose own pick and address go before the account's
	TeamID *TeamID `json:"team_id,omitzero"`

	// The push's title and the email's subject. A push shows its first 120 characters, without a leading
	// 'Court Vision: '
	Title string `json:"title"`

	// The page a tap on the push opens: a path on the app, or an https address on courtvision.dev, of at
	// most 1000 characters. Anything else opens the app's start
	URL string `json:"url"`

	// Who it is for. The service finds the address and the devices
	UserID UserID `json:"user_id"`
}

// Sent: What went out.
type Sent struct {
	// How many devices a push service took it for. That is no proof that a phone showed it
	Devices int `json:"devices"`

	// Whether an email went
	Email bool `json:"email"`

	// The user has this kind of alert switched off, so nothing went out and nothing failed
	Off bool `json:"off"`
}

// PushKeyPath is where PushKey is served (GET). The key a browser subscribes to pushes with. Every
// device's subscription is tied to it, so it stays the same for as long as the service has the same
// private key. Answers a PushKey.
func PushKeyPath() string {
	return "/v1/push-key"
}

// SendPath is where Send is served (POST). Send one notification to one user. A 2xx says what went
// out. A 5xx is worth asking again, with the same key, and then only what is still missing goes out:
// 502 when nothing could go out (or, by both, the email couldn't), 503 when the user can't be looked
// up. A 4xx is not: 401 is the wrong token, 404 a user that doesn't exist, 422 a message this doesn't
// take. Takes a Notification, answers a Sent.
func SendPath() string {
	return "/v1/send"
}
