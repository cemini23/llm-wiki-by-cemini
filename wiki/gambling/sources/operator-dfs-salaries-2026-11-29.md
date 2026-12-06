---
title: "FanDuel player list — NFL Week 12, 29 November 2026 (contest 137125)"
type: source
related:
  - entities/platforms/fanduel.md
  - concepts/dfs-strategy-overview.md
  - sources/operator-dfs-slate-2026-11-29.md
  - sources/operator-fd-lineups-2026-11-29.md
  - sources/operator-blank-template-2026-11-29.md
  - sources/operator-week12-recap-2026-12-06.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | 31nov.csv — FanDuel player list and salaries, Sunday 29 November 2026 |
| Author | FanDuel contest export, no named author |
| Type | Operator working file, .csv |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/31nov.csv` |
| Retrieved | 2026-11-29 (file timestamp 2026-11-27 08:09) |
| Slate date | 2026-11-29 |
| Read status | read (schema, counts, salaries, injury column) |

## Narrative

### What it is

The FanDuel player pool for the Sunday 29 November slate, contest 137125. One row per player, with salary, season FPPG, games played, team, opponent and an injury indicator. [Source: 31nov.csv]

### Structure

Columns: `Id`, `Position`, `First Name`, `Nickname`, `Last Name`, `FPPG`, `Played`, `Salary`, `Game`, `Team`, `Opponent`, `Injury Indicator`, `Injury Details`, `Tier`, two empty columns, `Roster Position`.

The empty columns are an export artefact. Drop them on ingest; do not rename them. The player ID is a stable `contest-player` key.

### Contents

| Measure | Value |
|---|---|
| Data rows | 471 |
| Games | 9 (ATL@MIN, BAL@HOU, NE@LAC, NO@CIN, NYG@IND, NYJ@MIA, SEA@SF, TEN@JAC, WAS@ARI) |
| Teams | 18 |
| Positions | WR 179, TE 110, RB 102, QB 62, D 18 |
| Salary range | 3,000 to 9,300 |

Top salaries are Jaxon Smith-Njigba (9,300, Questionable, ankle), Ja'Marr Chase (9,000) and Christian McCaffrey (9,000). Bijan Robinson is 8,700.

### Reuse value

High. This is a direct optimizer input and it matches the nine-game slate in the Week 12 DFS packet. `FPPG` is a season average, not a projection, so treat it as a baseline only.

The player IDs are the same pool as the Nov 29 blank template (471 IDs, zero differences). The 150 Nov 29 lineups draw only from these IDs.

Routing: CeminiDFS.
