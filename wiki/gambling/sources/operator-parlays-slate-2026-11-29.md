---
title: "CeminiParlays weekend slate packet — NFL Week 12, 27 and 29 November 2026"
type: source
related:
  - concepts/parlay-and-correlated-bets.md
  - entities/tools/ceminiparlays.md
  - sources/operator-dfs-slate-2026-11-29.md
  - sources/operator-parlays-slate-2026-12-06.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | CeminiParlays Week 12 weekend slate packet 2026-11-29 (includes Friday DEN at PIT) |
| Author | Operator working file (CeminiParlays desk) |
| Type | Operator document, .docx, read-only packet bundle |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/1131parlaysslate.docx` |
| Retrieved | 2026-11-29 |
| Slate date | 2026-11-27 (Friday) and 2026-11-29 (Sunday daytime) |
| Read status | skimmed (packet, weather, injury, QB tiers, scheme card, gaps) |

## Narrative

### What it is

The CeminiParlays packet for NFL Week 12. It covers the Friday game (DEN at PIT) and the nine Sunday daytime games. It bundles 21 files: `packet.md`, `scheme.md`, `scratches.md`, environment and odds CSVs, excluded-RB files, inactives diffs, Q4 RB checkdown tables, QB starter files and quarter-script files. [Source: 1131parlaysslate.docx]

The packet is read-only. No book was opened and no slip was placed. Every hard-exclude rule fires before a leg can enter a slip.

### Slate

Ten in-scope games: one Friday at 3:00 PM ET, then six at 1:00 PM ET, one at 4:05 PM ET and two at 4:25 PM ET on Sunday. Six games are out of scope and listed only: four already final on Wednesday and Thursday, Sunday Night (LV@CLE) and Monday Night (CAR@TB). There was no Saturday game.

Schedule sources are the ESPN scoreboard API as primary and NFL.com Week 12 as second source. Both agree on every kick. The 4:05 and 4:25 kicks stay distinct.

### Weather rule

NWS `api.weather.gov` is primary for the kickoff hour. Open-Meteo is the second read. A wind speed at or above 10 mph adds a review note to `pass_yds` and `first_td` legs. The legs stay in place.

- DEN@PIT: NWS wind 17 mph, gust 30, POP 93. Open-Meteo says 12 mph and POP 54. The two sources disagree on strength.
- NO@CIN: NWS wind 13 mph, POP 100.
- SEA@SF: NWS wind 15 mph and POP 83, against Open-Meteo 9.5 mph and POP 69. The two sources disagree on whether wind clears 10.
- BAL@HOU: wind 15 mph at a retractable roof. No official roof-closed call exists, so the site stays exposed.
- NYG@IND: wind 9 mph, so no automatic wind note. Rain note only.
- Domed sites are skipped.

### Roster and injury rules

The NFL.com Week 12 report is primary. The ESPN injuries feed is second, but it sits at a 25-row cap for every club. ESPN club rosters are the third source, for IR, practice squad and suspensions.

Six status conflicts keep the NFL.com token and show both readings: J.K. Dobbins, Seth McGowan, Jordan Addison, Romeo Doubs, A.J. Brown and Drake Maye. J.K. Dobbins is suspended per ESPN and club news, and the table lags. The Steelers released Aaron Rodgers; Mason Rudolph is CONFIRMED as starter.

### Starting QBs

Friday: 2 of 2 CONFIRMED. Sunday: 17 of 18 CONFIRMED and 1 CLAIMED. The only CLAIMED starter is C.J. Stroud (HOU), with one source. Justin Herbert, Carson Beck and Brock Purdy are CONFIRMED starters with a Questionable tag. Every listed backup is a hard exclude on QB-linked legs.

### Scheme card and leans

Per-game coverage and personnel identities are not researched (`NO_EVIDENCE`). Every edge is `[TENTATIVE]`. The markets menu is pass_yds, rush_yds, rec_yds, anytime_td, first_td, rec_yds_q3, rec_yds_q4, receptions_q4, rush_yds_q4, pass_yds_q4, interceptions and total_q3.

The Q4 RB checkdown file has 6 Friday rows (2 excluded before ranking) and 52 Sunday rows (11 excluded). Highlighted rows are not picks. They include Jaylen Warren, Jonah Coleman, Alvin Kamara, Travis Etienne Jr., Christian McCaffrey, Tony Pollard, Bijan Robinson, Aaron Jones Sr., Chase Brown and Bhayshul Tuten. [Source: 1131parlaysslate.docx]

### Gaps the packet records

- The NFL.com REG12 page prints no report day. The Friday final for DEN and PIT is inferred.
- The club-site IR pages were not read; ESPN rosters fill that role.
- ESPN game rosters returned 404, so practice-squad elevation is `NO_EVIDENCE`.
- No official roof-closed call exists for Lucas Oil, NRG or State Farm.
- C.J. Stroud stays CLAIMED; the Texans depth-chart page rendered no QB names.
- No generated CeminiParlays `environment.csv` exists for 2026-11-29. Only a desk reference copy was written. No repo was written.

### Reuse value

High as a packet template. The reusable parts are the two-source kick check, the weather rule with its second read, the three-tier injury hierarchy, the QB confirmation tiers, the Q4 RB checkdown tables and the quarter-script estimates. The individual leans expire after the slate.

Routing: CeminiParlays. This is same-game-parlay and parlay EV work. It is not DFS lineup work.
