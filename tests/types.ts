// What TypeScript makes of the generated types, written as a reader would. test_generate.py installs the registry beside it
// and runs `tsc`, which fails on a mistake here, and on a line marked as one that isn't.
import type { Answer, CancelPickup, EspnPlayerId, Outcome } from "contracts/desk";

declare const ask: CancelPickup;
// As another service's module would have it.
declare const another: number & { readonly __is?: "EspnPlayerId" };

// A plain number may be an id, and an id is a number.
const plain: number = 5104157;
const espn: EspnPlayerId = plain;
const sum: number = ask.team_id + 1;

// The same kind of id is the same type in every service's module; another kind isn't.
const same: EspnPlayerId = another;
// @ts-expect-error a team's id where a player's goes
const other: EspnPlayerId = ask.team_id;

// A set of words, and nothing else.
const good: Outcome = "cancelled";
// @ts-expect-error not one of the words
const lost: Outcome = "lost";

// What may be null has to be looked at first, and what is always there has to be given.
const answer: Answer = { outcome: good, days: ["2026-12-23"], due_at: null };
// @ts-expect-error may be null
const length: number = ({ ...answer } as Answer).due_at.length;
// @ts-expect-error no days
const short: Answer = { outcome: good };

export type Read = [typeof espn, typeof sum, typeof same, typeof other, typeof lost, typeof length, typeof short];
