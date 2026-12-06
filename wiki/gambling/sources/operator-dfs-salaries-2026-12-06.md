---
title: "FanDuel player list — NFL Week 13, 6 December 2026 (contest 137393)"
type: source
related:
  - entities/platforms/fanduel.md
  - concepts/dfs-strategy-overview.md
  - entities/tools/ceminidfs.md
  - sources/operator-dfs-slate-2026-12-06.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | FanDuel-NFL-2026 EST-12 EST-06 EST-137393-players-list.csv — FanDuel player list and salaries, Sunday 6 December 2026 |
| Author | FanDuel contest export, no named author |
| Type | Operator working file, .csv |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/FanDuel-NFL-2026 EST-12 EST-06 EST-137393-players-list.csv` |
| Retrieved | 2026-12-06 (file timestamp 2026-12-05 17:53) |
| Slate date | 2026-12-06 |
| Read status | read (schema, counts, salaries, injury column) |

## Narrative

### What it is

The FanDuel player pool for the Sunday 6 December slate, contest 137393. One row per player, with salary, season FPPG, games played, team, opponent and an injury indicator. [Source: FanDuel-NFL-2026 EST-12 EST-06 EST-137393-players-list.csv]

### Structure

Columns: `Id`, `Position`, `First Name`, `Nickname`, `Last Name`, `FPPG`, `Played`, `Salary`, `Game`, `Team`, `Opponent`, `Injury Indicator`, `Injury Details`, `Tier`, two empty columns, `Roster Position`.

The empty columns are an export artefact. Drop them on ingest; do not rename them. The player ID is a stable `contest-player` key. Every ID in this file starts with `137393-`.

### Contents

| Measure | Value |
|---|---|
| Data rows | 561 |
| Games | 11 (BUF@NE, CAR@MIN, CIN@CLE, DET@ATL, GB@NO, JAC@CHI, LAC@TB, MIA@DEN, PHI@ARI, SF@NYG, WAS@TEN) |
| Teams | 22 |
| Positions | WR 214, TE 129, RB 124, QB 72, D 22 |
| Salary range | 3,000 to 11,700 |
| Injury indicators | 106 |

Top salaries include Jahmyr Gibbs (RB, 11,700), Christian McCaffrey (RB, 9,200) and Josh Allen (QB, 9,100). Bijan Robinson is 9,000.

The game labels use the FanDuel aliases `JAC` and `WAS`. ESPN uses `JAX` and `WSH`. Normalize both on joins.

### Reuse value

High. This is a direct optimizer input and it matches the 11-game slate in the Week 13 DFS packet. `FPPG` is a season average, not a projection, so treat it as a baseline only.

This file fills the salary gap that the DFS packet recorded as NOT FOUND. The packet was compiled before this export landed. [Source: operator-dfs-slate-2026-12-06.md]

Routing: CeminiDFS.
