---
title: "FanDuel Sunday Million packet — NFL Week 12, Sunday 29 November 2026"
type: source
related:
  - concepts/nfl-weekly-slate-hub-workflow.md
  - concepts/dfs-strategy-overview.md
  - entities/tools/ceminidfs.md
  - sources/operator-dfs-salaries-2026-11-29.md
  - sources/operator-parlays-slate-2026-11-29.md
  - sources/operator-dfs-slate-2026-12-06.md
  - sources/operator-week12-recap-2026-12-06.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | FanDuel Sunday Million packet: NFL 2026 Week 12, Sunday Nov 29, 2026 (all Sunday daytime kicks) |
| Author | Cemini23 |
| Type | Operator document, .docx, read-only slate packet |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/2026-11-29.docx` |
| Retrieved | 2026-11-29 |
| Slate date | 2026-11-29 |
| Read status | skimmed (slate, injury table, roster exports, weather, T-90 checklist) |

## Narrative

### What it is

A read-only injury, reserve and weather packet for the FanDuel Sunday Million slate of Sunday 29 November 2026. It carries a T-90 checklist. It holds no lineups, projections, ownership, salaries, spreads, totals or stacks. [Source: 2026-11-29.docx]

The packet was compiled Friday 27 November 2026 at 8:24 AM ET.

### Slate

Nine Sunday daytime games: six at 1:00 PM ET, one at 4:05 PM ET and two at 4:25 PM ET. There is no international game and no bye. Sunday Night (LV@CLE) and Monday Night (CAR@TB) are excluded. The four holiday games were already final.

The packet flags a week-label conflict. The task text said Week 13. NFL.com and ESPN both place 29 November in Week 12, which runs 25 November to 1 December. The Week 13 page is a different week.

### Data coverage

- **Injury rows.** 192 rows from the NFL.com Week 12 hub. Official game status was blank or UNSPECIFIED on every row at compile time. Practice totals: Full 71, Limited 61, Did Not Participate 60.
- **Hard excludes.** Out, IR, inactive, doubtful, NFI, PUP and suspended. Because official status was not posted, 12 of 192 rows were hard-excluded from reserve lists. 185 unique players were hard-excluded across the hub and club reserve lists.
- **DFS-relevant flags.** 23 QB/RB/WR/TE/FB/HB rows were DNP and 14 were Limited. These are flags, not hard excludes.
- **ESPN cross-check.** 450 rows: Out 4, Doubtful 2, Questionable 105, Injured Reserve 22, Active 317. The skill-position subset is Out 2, Doubtful 2, Questionable 31, IR 7.
- **Roster exports.** Active whitelist of 179 players (FB 3, QB 21, RB 42, TE 37, WR 76). Excluded file of 282 players.
- **Starting QBs.** 17 of 18 CONFIRMED, 1 CLAIMED. The only CLAIMED starter is C.J. Stroud (HOU). New England starts Tommy DeVito, and Drake Maye is ESPN Out. Minnesota starts Kirk Cousins. Herbert, Beck and Purdy are CONFIRMED but Questionable.

### Weather at kickoff

Five outdoor sites get an NWS hourly read. Two are rain watches: NO@CIN (13 mph, POP 100) and SEA@SF (13 mph, POP 84). Gusts are not in the NWS hourly feed. No roof-closed call was found at any retractable site.

### Against the prior packet

The Week 11 packet is the same template. 54 players appear in both tables and 41 rows changed status text. The packet states that a blank Week 12 cell is not a clearance; official designations had not posted.

### Flags, not fixed

`NOT_ON_CLUB_PAGE` 5, `RESERVE_VS_HUB` 12, `GAME_STATUS_MISMATCH` 0. The G1–G3 export tool already hard-excluded ESPN Out, Doubtful and IR from the whitelist. Un-elevated practice-squad players stay excluded because the ESPN game rosters returned 404.

### Salary file status

The packet says the FanDuel salary CSV was NOT RECEIVED at compile time, so contest inclusion was UNVERIFIED. A FanDuel Sunday salary export for contest 137125 sits in the same inbox (`31nov.csv`). It covers the same nine games. Its presence closes the salary gap after the packet was built. [TENTATIVE — the packet does not cite this file]

### T-90 checklist

The checklist is generic and names no player as a recommendation. It asks the operator to archive the salary CSV, run a Saturday refresh after Friday finals post, recheck the named designations, recheck roof calls and weather, then run the inactives diff at 8:00 AM, 11:30 AM, 2:35 PM and 2:55 PM ET. It ends with the operator-only FanDuel salary export steps. The packet is READ-ONLY and forbids Enter, Submit or late swap.

### Reuse value

High as the DFS packet template. The reusable parts are the schedule construction, the injury hierarchy, the roster whitelist and excluded exports, the weather reads and the timed checklist. The injury rows expire after the slate.

Routing: CeminiDFS. This is DFS projection and lineup work. It is not parlay or SGP work.
