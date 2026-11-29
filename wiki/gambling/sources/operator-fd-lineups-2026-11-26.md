---
title: "FanDuel lineup upload — Thanksgiving 150 lineups (contest 137123), 26 November 2026"
type: source
related:
  - entities/platforms/fanduel.md
  - entities/tools/ceminidfs.md
  - concepts/dfs-lineup-portfolio-recap.md
  - sources/operator-thanksgiving-dfs-grade-2026-11-27.md
  - sources/operator-blank-template-2026-11-26.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | fd_lineups_2026-11-26_150.csv — 150 FanDuel lineups |
| Author | CeminiDFS generator, operator-held file |
| Type | Operator working file, .csv |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/fd_lineups_2026-11-26_150.csv` |
| Retrieved | 2026-11-29 (file timestamp 2026-11-25 20:28) |
| Slate date | 2026-11-26 |
| Read status | read (schema, counts) |

## Narrative

### What it is

The FanDuel upload file for 150 generated lineups on the Thanksgiving contest 137123. Each cell holds `id:player name`. [Source: fd_lineups_2026-11-26_150.csv]

### Structure

| Measure | Value |
|---|---|
| Lineups | 150 |
| Slots per lineup | 9: QB, RB, RB, WR, WR, WR, TE, FLEX, DEF |
| Unique players | 44 |
| Teams | 6 (CHI, DET, PHI, DAL, KC, BUF) |
| Contest | 137123 |

### Reuse value

Medium to high. It is the exact portfolio that the Thanksgiving DFS grade covers, so the two files pair one-to-one. Use it to reproduce the recap or to test a scorer. It is one portfolio on one three-game slate, so it is not a sample of lineup strategy.

This file does not carry salary. Salary and FPPG come from the matching player list.

Routing: CeminiDFS.
