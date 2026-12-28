# Generated from schemas/notifier.json by python -m gen. Do not edit.
"""The contract of the notifier. Sends a push or an email to a user, for any service that asks."""

from __future__ import annotations

from typing import Literal, NotRequired, TypedDict

from typestry import Route

# a browser that turned push on (usr.push_subscriptions.id)
type DeviceId = int

# a team someone saved in Court Vision (usr.teams.team_id), not an NBA team
type TeamId = int

# a Court Vision user (usr.users.user_id)
type UserId = int

# How a notification goes out.
type Way = Literal[
    # a push to each of the user's devices, or an email when none takes it
    "push",
    # an email
    "email",
    # a push and an email. It counts as sent only when the email went
    "both",
    # the way the user picked for this kind of alert, which may be not at all
    "pick",
]

# A kind of alert that users pick a way for.
type Kind = Literal[
    # the lineup moves to make before the first tip
    "lineup_alert",
    # auto-lineup set the lineup, or couldn't
    "auto_lineup",
    # the IR moves and pickups that Daily actions made, or that ESPN refused
    "daily_actions",
    # what became of a scheduled pickup
    "scheduled_pickup",
    # a stream lane's pickup, or that the lane paused or missed a day
    "stream_lane",
    # the swap that a late scratch calls for, or made
    "late_scratch",
    # Dime stopped itself on a team
    "dime_paused",
]


class PushKey(TypedDict):
    """What a browser needs before it can turn push on."""

    # The key a browser subscribes with (its applicationServerKey), in base64url
    public_key: str


class Notification(TypedDict):
    """One notification for one user, with all its texts."""

    # The email's text. A push needs it too, since one that no device takes goes by email
    body: str
    by: Way
    # One of the user's devices, to see whether a push reaches it. It goes to that one alone, by push: when it
    # isn't taken, the answer has no devices, and no email goes instead
    device_id: NotRequired[DeviceId]
    # Names this one notification. The same key sent to the same user again within a day arrives once,
    # whatever else it says by then (only a restart of the service in between can repeat a push, which
    # replaces the first on the phone). All callers share these names, so start yours with your service's
    # name, such as 'moxie/'
    key: str
    # Which kind of alert it is. Needed when it goes by the user's own pick
    kind: NotRequired[Kind]
    # What a push shows under the title, its first 240 characters. Left out, that is the first line of body
    line: NotRequired[str]
    # A newer push with the same tag replaces the older one on the phone. Left out, it is the key
    tag: NotRequired[str]
    # The team it is about, whose own pick and address go before the account's
    team_id: NotRequired[TeamId]
    # The push's title and the email's subject. A push shows its first 120 characters, without a leading
    # 'Court Vision: '
    title: str
    # The page a tap on the push opens: a path on the app, or an https address on courtvision.dev, of at most
    # 1000 characters. Anything else opens the app's start
    url: NotRequired[str]
    # Who it is for. The service finds the address and the devices
    user_id: UserId


class Sent(TypedDict):
    """What went out."""

    # How many devices a push service took it for. That is no proof that a phone showed it
    devices: int
    # Whether an email went
    email: bool
    # The user has this kind of alert switched off, so nothing went out and nothing failed
    off: bool


# The key a browser subscribes to pushes with. Every device's subscription is tied to it, so it stays the same
# for as long as the service has the same private key.
PUSH_KEY: Route[None, PushKey] = Route(
    "push_key", "GET", "/v1/push-key", None, PushKey)

# Send one notification to one user. A 2xx says what went out. A 5xx is worth asking again, with the same key,
# and then only what is still missing goes out: 502 when nothing could go out (or, by both, the email
# couldn't), 503 when the user can't be looked up. A 4xx is not: 401 is the wrong token, 404 a user that
# doesn't exist, 422 a message this doesn't take.
SEND: Route[Notification, Sent] = Route(
    "send", "POST", "/v1/send", Notification, Sent)
