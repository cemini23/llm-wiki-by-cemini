---
title: DFS lineup portfolio recap
type: concept
related:
  - entities/tools/ceminidfs.md
  - entities/platforms/fanduel.md
  - concepts/dfs-strategy-overview.md
  - sources/operator-thanksgiving-dfs-grade-2026-11-27.md
  - sources/operator-fd-lineups-2026-11-26.md
  - sources/operator-fd-lineups-2026-11-29.md
  - sources/operator-week12-recap-2026-12-06.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

The topic is how to grade a large FanDuel lineup portfolio after the games go final. The method comes from the Thanksgiving 150-lineup recap and the two lineup upload files. It answers one question: what can a post-slate recap prove, and what can it not prove?

## Narrative

### Inputs

A recap needs three files before lock: the lineup file, the players list and the scoring rules. The Thanksgiving run had the first two. It did not have a saved projection bundle, so it could not measure projection error.

The lineup file holds one row per lineup and nine slots: QB, RB, RB, WR, WR, WR, TE, FLEX, DEF. Each cell is `id:name`. The players list holds salary, season FPPG, team and injury indicator per player ID.

### Scoring steps

1. Resolve every player ID against the players list. Record any unresolved ID.
2. Pull the official box score per game. Abort on a non-final box or a duplicate event.
3. Score each slot with a fixed scoring table. Record the table hash so later runs are comparable.
4. Parse two-point plays from the scoring-play text.
5. Label rostered players with no box line `NO_BOX_LINE` and score them zero.
6. Sum each lineup and round once.

### Cash line and exposure

The cash line is often not in the files. The Thanksgiving run inferred it from one operator statement: total won $16.63. That put the line between 127.32 and 127.94. Any lineup in the open band stays `UNKNOWN`. Do not report a cash count as exact when the line is inferred, and do not report ROI when the entry fee is missing.

Exposure is per player and per team. It shows which players carried the book and which produced nothing. Team-level fade coverage checks whether any slate team had zero exposure.

### What a recap can prove

- The exact points for each lineup.
- Which players were over-exposed and which were missed.
- Whether a scoring rule is wrong, when two scores do not reconcile.
- Whether a top scorer was rostered at all.

### What a recap cannot prove

- Projection accuracy, without a saved projection file.
- Exact cash counts, when the cash line is inferred.
- ROI, without the entry fee.
- Anything about strategy from one slate and one portfolio.

### Rules that survived the Thanksgiving run

- Save the recap bundle before lock: projections, exposure report, salary CSV and lineups.
- Reconcile two known scores before trusting the cash count. A missing blocked-kick rule moved one lineup by 2 points and changed the inferred cash count by 6.
- Cap per-player exposure. Four low-ceiling players sat in 119 of 150 lineups.
- Add a player-level fade alert. The slate top scorer was in zero lineups.

### Limits

The evidence base is one slate. Treat the method as a checklist, not a validated model. [OPEN QUESTION 2026-11-29] No recap has yet been run against a saved projection bundle, so the MAE path is untested.
