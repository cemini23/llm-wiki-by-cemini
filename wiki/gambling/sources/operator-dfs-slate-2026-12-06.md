---
title: "FanDuel Sunday Million packet — NFL Week 13, Sunday 6 December 2026"
type: source
related:
  - concepts/nfl-weekly-slate-hub-workflow.md
  - concepts/dfs-strategy-overview.md
  - entities/tools/ceminidfs.md
  - sources/operator-dfs-salaries-2026-12-06.md
  - sources/operator-parlays-slate-2026-12-06.md
  - sources/operator-dfs-slate-2026-11-29.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | FanDuel Sunday Million packet: NFL 2026 Week 13, Sunday Dec 6, 2026 (all Sunday daytime kicks) |
| Author | Cemini23 |
| Type | Operator document, .docx, read-only slate packet |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/2026-12-06.docx` |
| Retrieved | 2026-12-06 (file timestamp 2026-12-05 17:50) |
| Slate date | 2026-12-06 |
| Read status | skimmed (slate, injury table, roster exports, weather, QB table, T-90 checklist) |

## Narrative

### What it is

A read-only injury, reserve and weather packet for the FanDuel Sunday Million slate of Sunday 6 December 2026. It carries a T-90 checklist. It holds no lineups, projections, ownership, salaries, spreads, totals or stacks. [Source: 2026-12-06.docx]

The packet was compiled Saturday 5 December 2026 at 5:29 PM ET. It is the second build of the day. The earlier 4:51 PM ET packet is preserved and the changes are listed in the file.

### Slate

Eleven Sunday daytime games: seven at 1:00 PM ET, two at 4:05 PM ET and two at 4:25 PM ET. There is no 09:30 ET international game. Sunday Night (HOU@PIT) and Monday Night (DAL@SEA) are excluded. Thursday Night (KC@LAR) was already played. Byes: BAL, IND, LV, NYJ.

The week label is Week 13. NFL.com and ESPN both place 6 December in Week 13. The packet checks the NFL.com week-13 page title, the ESPN `dates=20261206` board and the ESPN `week=13` board.

### Data coverage

- **Injury rows.** 269 joined rows from the NFL.com Week 13 hub and the 22 club pages. Hub statuses: Doubtful 3, No game status 138, Out 50, Questionable 78. Hard exclude YES: 57.
- **Hard excludes.** Out, IR, inactive, doubtful, NFI, PUP and suspended. Questionable, limited and DNP are flags, not hard excludes.
- **Roster exports.** Active whitelist of 200 players (FB 3, QB 26, RB 49, TE 44, WR 78). Excluded file of 349 players. Excluded reason buckets: no box line in the last two games 114, practice squad 113, injured reserve 64, no box line in the most recent game 33, out 25.
- **Starting QBs.** CONFIRMED 20 of 22, CONFIRMED_CLUB_NEWS 2, CLAIMED 0. The two club-news starters are Spencer Rattler (NO) and Kedon Slovis (ARI).
- **Questionable starters.** Michael Penix Jr. (ATL), Joe Burrow (CIN), Brock Purdy (SF) and Justin Herbert (LAC). They stay flagged.

### Weather at kickoff

NWS hourly reads cover the open-air sites. Four flags: JAX@CHI precip 80% [Rain], CIN@CLE precip 100% and gust 22 mph [Light Rain], WSH@TEN precip 95%, gust 28 mph, wind 15 mph [Showers And Thunderstorms], MIA@DEN precip 53% and temp 33F [Chance Light Snow]. No official roof-closed call exists at Mercedes-Benz Stadium or State Farm Stadium, so both stay exposed.

### Contradictions and gaps

- Hub versus club game-status mismatches: 9. Most are on the Washington club page, which lags the hub.
- Brock Purdy (SF): the official pages show no game status, but NFL.com news says he did not travel Friday and is questionable. ESPN says he is flying to join the team. The packet treats him as Questionable, a flag and not an exclude.
- Some Questionable or Doubtful players still show a reserve section on the club roster page. They stay hard excludes until the roster shows them Active. Recheck Sunday morning.
- ESPN game-roster elevation is 404 for all 22 clubs before game day, so practice-squad elevation is NO_EVIDENCE.

### Salary file status

The packet says the FanDuel salary CSV was NOT FOUND at compile time, so contest inclusion is UNVERIFIED. A FanDuel player list for contest 137393 sits in the same inbox. It covers the same 11 games. Its presence closes the salary gap after the packet was built. [TENTATIVE — the packet does not cite this file]

### T-90 checklist

The checklist is generic and names no player as a recommendation. It asks the operator to archive the salary CSV, run the inactives diff at 8:00 AM, 11:30 AM, 2:35 PM and 2:55 PM ET, recheck roof calls and weather, and recheck the Questionable starters. The packet is READ-ONLY and forbids Enter, Submit or late swap.

### Reuse value

High as the DFS packet template. The reusable parts are the schedule construction, the injury hierarchy, the roster whitelist and excluded exports, the weather reads, the QB confirmation tiers and the timed checklist. The injury rows expire after the slate.

Routing: CeminiDFS. This is DFS projection and lineup work. It is not parlay or SGP work.
