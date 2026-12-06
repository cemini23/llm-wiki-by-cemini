---
title: CeminiParlays
type: entity
related:
  - concepts/parlay-and-correlated-bets.md
  - concepts/bankroll-management.md
  - entities/tools/ceminidfs.md
  - sources/operator-parlays-slate-2026-11-29.md
  - sources/operator-parlays-slate-2026-12-06.md
  - sources/operator-paper-tickets-2026-12-06.md
  - sources/operator-thanksgiving-parlays-grade-2026-11-27.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

What prompted this page: the ingest of the Week 12 parlay slate packet and the Thanksgiving parlay recap. The gambling wiki named CeminiParlays as a routing target but had no page for it. This stub records what the two operator files show.

## Narrative

### What it is

CeminiParlays is the operator's parlay and same-game-parlay desk. It builds weekend slate packets and it grades placed tickets. The book used in the Thanksgiving recap is Hard Rock. [Sources: operator-parlays-slate-2026-11-29.md, operator-thanksgiving-parlays-grade-2026-11-27.md]

### Packet outputs

A weekend packet bundles the pre-lock research: a READ-ONLY packet, a per-game scheme card, a scratches file, environment and odds CSVs, excluded-RB lists, inactives diffs, Q4 RB checkdown tables, starting-QB files and quarter-script estimates.

The packet rules in the Week 12 file:

- Two schedule sources must agree on every kick.
- NWS is the primary weather read and Open-Meteo is the second.
- Wind at or above 10 mph adds a review note to pass and first-touchdown legs; the legs stay.
- The NFL.com injury report is primary; ESPN is a second read with a row cap.
- A starter is CONFIRMED only from two sources.
- No leg enters a slip until the hard-exclude rules pass.

### Grading outputs

A recap grades each ticket at the slip price against official ESPN boxes. It reports record, staked cash, paper PnL and ROI. It keeps a running season paper table. The CLI is `ceminiparlays grade --ledger <ledger.csv> --out runs/grade.json`, and the CLI result takes precedence over the paper PnL.

### Known gaps

- No pre-lock card is saved, so `off_card` and the Brier score stay UNCONFIRMED.
- Slips show group prices only, so per-leg American odds are `NO_EVIDENCE`.
- The recap checker rejects an `off_card: UNCONFIRMED` value; a PASS-WITH-WARNING was approved.

### Boundary with CeminiDFS

The two desks are separate. CeminiParlays owns sportsbook parlay and SGP EV work. CeminiDFS owns DFS projection and lineup work. Do not merge the stacks. They share source conventions, not a pipeline. See @entities/tools/ceminidfs.md.

### Evidence quality

The only graded sample is 5 tickets on one slate. It is a ledger example, not a performance record. [OPEN QUESTION 2026-11-29] No multi-slate SGP EV study exists yet.
