---
title: "FanDuel lineup upload — Sunday 150 lineups (contest 137125), 29 November 2026"
type: source
related:
  - entities/platforms/fanduel.md
  - entities/tools/ceminidfs.md
  - concepts/dfs-lineup-portfolio-recap.md
  - sources/operator-dfs-salaries-2026-11-29.md
  - sources/operator-blank-template-2026-11-29.md
  - sources/operator-week12-recap-2026-12-06.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | fd_lineups_2026-11-29_150.csv — 150 FanDuel lineups |
| Author | CeminiDFS generator, operator-held file |
| Type | Operator working file, .csv |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/fd_lineups_2026-11-29_150.csv` |
| Retrieved | 2026-11-29 (file timestamp 2026-11-27 17:36) |
| Slate date | 2026-11-29 |
| Read status | read (schema, counts) |

## Narrative

### What it is

The FanDuel upload file for 150 generated lineups on the Sunday 29 November contest 137125. Each cell holds `id:player name`. [Source: fd_lineups_2026-11-29_150.csv]

### Structure

| Measure | Value |
|---|---|
| Lineups | 150 |
| Slots per lineup | 9: QB, RB, RB, WR, WR, WR, TE, FLEX, DEF |
| Unique players | 107 |
| Teams | 18 |
| Contest | 137125 |

Every player ID resolves inside the Nov 29 salary pool, so the file and the salary export agree.

### Reuse value

Medium to high. It is a full 150-entry portfolio across the nine-game slate, ready to grade once the games are final. No recap exists yet in this inbox. Salary and FPPG come from the matching player list.

Routing: CeminiDFS.
