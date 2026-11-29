---
title: "FanDuel blank lineup template — Sunday slate, contest 137125"
type: source
related:
  - entities/platforms/fanduel.md
  - sources/operator-dfs-salaries-2026-11-29.md
  - sources/operator-fd-lineups-2026-11-29.md
  - sources/operator-blank-template-2026-11-26.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | templatenov31.csv — FanDuel blank lineup template |
| Author | FanDuel export, operator-held file |
| Type | Operator working file, .csv |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/templatenov31.csv` |
| Retrieved | 2026-11-29 (file timestamp 2026-11-27 17:08) |
| Slate date | 2026-11-29 |
| Read status | read |

## Narrative

### What it is

A blank FanDuel lineup upload sheet for the Sunday 29 November slate, contest 137125. The nine lineup columns are empty. To the right it carries the instruction block and the 471-row player table. [Source: templatenov31.csv]

### Structure

The lineup area has nine columns: QB, RB, RB, WR, WR, WR, TE, FLEX, DEF. Then come two spacer columns and an `Instructions` column.

The instruction block is the standard FanDuel text. Build a lineup by inserting a player into the correct position. Paste `ID + Name` or just the ID. Text right of the last position column is ignored. The maximum is 250 lineups per upload.

The player table holds 471 rows for contest 137125. Its IDs are identical to the separate salary export `31nov.csv`, so the two files describe one pool.

### Compared to the Nov 26 template

The two templates are not duplicates. They share the same nine-column shell and the same instruction text, but they carry different player pools.

| File | Contest | Slate | Player rows | Size |
|---|---|---|---|---|
| templatte.csv | 137123 | 2026-11-26 Thanksgiving | 153 | 23,695 bytes |
| templatenov31.csv | 137125 | 2026-11-29 Sunday | 471 | 72,245 bytes |

The Nov 29 pool is 471 players across nine games. It is the pool behind the 150 Nov 29 lineups.

### Reuse value

Medium. Use it as the upload shell for a Sunday contest. The shell is stable; the player table is the operative part.

Routing: CeminiDFS.
