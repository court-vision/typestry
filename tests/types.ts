// What TypeScript makes of the generated types: tsc -p tests, which fails on a mistake here, and on a line
// marked as one that isn't. The modules are imported as a reader does, through package.json.
import type { EspnPlayerId, PickupOutcome, SchedulePickup, TeamId } from "typestry/backend";
import type { EspnPlayerId as LiveEspnPlayerId, LiveSheet, LiveSheetLine, NbaPlayerId } from "typestry/data-platform";

declare const line: LiveSheetLine;
declare const wemby: NbaPlayerId;

// A plain number may be an id, and an id is a number.
const plain: number = 5104157;
const espn: EspnPlayerId = plain;
const sum: number = wemby + 1;

// The same kind of id is the same type in every service's module; another kind isn't.
const same: EspnPlayerId = null as unknown as LiveEspnPlayerId;
// @ts-expect-error a player's NBA id where ESPN's goes
const other: EspnPlayerId = line.player_id;
// @ts-expect-error a player's id where a team's goes
const team: TeamId = espn;

// A set of words, and nothing else.
const stored: PickupOutcome = "stored";
// @ts-expect-error not one of the words
const lost: PickupOutcome = "lost";

// What may be null has to be looked at first, and what is always there has to be given.
const sheet: LiveSheet = { game_date: "2026-12-22", written_at: null, games: [], lines: [line] };
// @ts-expect-error may be null
const length: number = sheet.written_at.length;
// @ts-expect-error no lines
const short: LiveSheet = { game_date: "2026-12-22", written_at: null, games: [] };

export type Read = [typeof plain, typeof sum, typeof same, typeof other, typeof team, typeof stored, typeof lost,
  typeof length, typeof short, SchedulePickup];
