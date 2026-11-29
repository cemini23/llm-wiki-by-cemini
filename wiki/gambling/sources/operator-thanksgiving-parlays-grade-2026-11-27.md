---
title: "Hard Rock parlay recap — Thanksgiving 5 tickets, graded 27 November 2026"
type: source
related:
  - concepts/parlay-and-correlated-bets.md
  - entities/tools/ceminiparlays.md
  - concepts/bankroll-management.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Parlays Recap, Week 12 Thanksgiving 2026-11-26 (Hard Rock) |
| Author | Cemini23 |
| Type | Operator document, .docx, graded ticket recap |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/parlaysthanksgivinggrade.docx` |
| Retrieved | 2026-11-29 |
| Slate date | 2026-11-26 (graded 2026-11-27) |
| Read status | read |

## Narrative

### What it is

A graded recap of five Hard Rock parlay tickets on the Thanksgiving slate. It was graded 27 November 2026 at 8:09 AM ET against official ESPN box scores. Player yard markets use the full-game box. The KC@BUF third-quarter total uses Q3 linescores only. Nothing was settled from a screenshot, so the settle is UNCONFIRMED. [Source: parlaysthanksgivinggrade.docx]

### Result

| Measure | Value |
|---|---|
| Record | 3–2 (3 won, 2 lost) |
| Tickets | 5 |
| Legs | 16 |
| Cash staked | $20.00 |
| Paper cash PnL | +$21.94 |
| ROI | 109.7% |

Four tickets were two-leg bets at $4.00 and +250 each: E1 won, E2 lost, E3 won, E4 won. The fifth was an eight-leg same-game-parlay-max at $4.00 and +14,257. It lost. Its displayed payout was $716.86 with a 25% profit boost.

### Leg results

Winners: Amon-Ra St. Brown rec 82.5 over (146), Patrick Mahomes pass 236.5 under (174), KC@BUF total_q3 9.5 under (7), Caleb Williams pass 261.5 over (345), Javonte Williams rush 75.5 over (101), CeeDee Lamb rec 90.5 over (134) and James Cook III rush 82.5 over (117).

Losers: George Pickens rec 68.5 over (67, missed by 1.5) and, in the SGP, Pickens again. Pickens played for Dallas, so the leg is a MISS, not a VOID.

### Season paper cash

The recap carries a running season table, W1 to W12. It shows −$128.03 ledgered and −$133.03 when known excluded stakes are added. Weeks 6 and 10 are `NO_EVIDENCE` and are not counted. Week 11 stays −$18.00 and excludes the missing HR11-1 ticket.

### Tool gaps

Three gaps are logged. G1: no pre-lock Hard Rock card was saved, so `off_card` and the model Brier score are UNCONFIRMED. G2: the slip shows only group prices, not per-leg American odds, so per-leg prices are `NO_EVIDENCE`. G3: the recap checker accepts only true or false, so a valid `off_card: UNCONFIRMED` line fails; the owner approved a PASS-WITH-WARNING.

### Is it informative?

Partly. The ticket and leg grading is exact and reusable as a worked ledger example. The profit figure covers 5 tickets, so it carries no statistical weight. The single SGP was a lottery ticket that lost; it says nothing about SGP EV in general.

Routing: CeminiParlays.
