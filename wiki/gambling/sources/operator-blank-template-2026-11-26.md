---
title: "FanDuel blank lineup template — Thanksgiving slate, contest 137123"
type: source
related:
  - entities/platforms/fanduel.md
  - sources/operator-fd-lineups-2026-11-26.md
  - sources/operator-thanksgiving-dfs-grade-2026-11-27.md
  - sources/operator-blank-template-2026-11-29.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | templatte.csv — FanDuel blank lineup template |
| Author | FanDuel export, operator-held file |
| Type | Operator working file, .csv |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/templatte.csv` |
| Retrieved | 2026-11-29 (file timestamp 2026-11-25 20:28) |
| Slate date | 2026-11-26 |
| Read status | read |

## Narrative

### What it is

A blank FanDuel lineup upload sheet. The nine lineup columns are empty. To the right it carries the instruction block and the player table for the Thanksgiving slate, contest 137123. [Source: templatte.csv]

### Structure

The lineup area has nine columns: QB, RB, RB, WR, WR, WR, TE, FLEX, DEF. Then come two spacer columns and an `Instructions` column.

The instruction block has four rules:

1. Build a lineup by inserting a player into the correct position column.
2. Paste either `ID + Name` or just the ID.
3. Any text to the right of the last position column is ignored on upload.
4. The maximum is 250 lineups per upload.

The player table holds 153 rows, one per player in contest 137123, with ID, position, name, FPPG, games played, salary, game, team, opponent, injury indicator, injury details and roster position.

### Compared to the Nov 29 template

The two templates are not duplicates. They share the same nine-column shell and the same instruction text, but they carry different player pools.

| File | Contest | Slate | Player rows | Size |
|---|---|---|---|---|
| templatte.csv | 137123 | 2026-11-26 Thanksgiving | 153 | 23,695 bytes |
| templatenov31.csv | 137125 | 2026-11-29 Sunday | 471 | 72,245 bytes |

The Nov 26 pool is 153 players across three games. Its 153 rows match the Thanksgiving player list.

### Reuse value

Medium. Use it as the upload shell for a Thanksgiving contest. The shell and instruction block are stable; the player table changes per contest.

Routing: CeminiDFS.
