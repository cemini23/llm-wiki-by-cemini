---
title: "FanDuel Week 12 recap — Thanksgiving 150 lineups (contest 137123), graded 27 November 2026"
type: source
related:
  - concepts/dfs-lineup-portfolio-recap.md
  - entities/tools/ceminidfs.md
  - sources/operator-fd-lineups-2026-11-26.md
  - sources/operator-blank-template-2026-11-26.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | FanDuel NFL Week 12 recap: Thursday 2026-11-26 Thanksgiving (contest 137123), 150 lineups |
| Author | Cemini23 |
| Type | Operator document, .docx, portfolio recap |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/dfsthanksgivinggrade.docx` |
| Retrieved | 2026-11-29 |
| Slate date | 2026-11-26 (graded 2026-11-27) |
| Read status | read |

## Narrative

### What it is

A headless recap of 150 FanDuel lineups on contest 137123, the Thanksgiving slate. It was built 27 November 2026 at 8:08 AM ET from a 150-row lineup file and a 153-row players list. Nothing was entered, submitted or signed in. [Source: dfsthanksgivinggrade.docx]

### Slate and scoring

All three games were final: CHI@DET 39–35, PHI@DAL 39–38, KC@BUF 10–13. All 150 lineups scored, with 0 unresolved and 0 pending.

The scorer is the Week 11 `fd_table_v1` table plus the repo scoring module. Its hash is recorded, so the weights and two-point logic are fixed. Three rostered players had no box line and scored 0 under the label `NO_BOX_LINE`: Ryan Flournoy, Keleki Latu and James Mitchell. One two-point conversion (Caleb Williams) was auto-parsed. A blocked-punt touchdown was counted as a D/ST touchdown.

Projections were `NO_EVIDENCE`. No recap bundle existed, so the projected and delta columns are empty and MAE was not computed.

### Result

| Measure | Value |
|---|---|
| Scored | 150 of 150 |
| Minimum | 62.54 |
| Median | 139.85 |
| Maximum | 192.64 |
| Mean | 139.68 |
| Total | 20,952.60 |

The top lineup was L144 at 192.64. It started Joe Milton III, Emmett Johnson, James Cook III, Darius Cooper, DeVonta Smith, Rome Odunze, Sam LaPorta, Javonte Williams and Buffalo.

### Cash result is inferred, not observed

The cash set is `INFERRED` from one operator statement: total won $16.63. The cash line therefore sits above 127.32 and at or below 127.94. On that rule, 96 lineups cashed, 52 did not, and 2 are `UNKNOWN`: L096 at 127.54 and L122 at 127.46. There are no per-lineup winnings, contest ranks or ROI, because the entry fee is not in the files. The ranks shown are portfolio ranks only.

### Exposure

Heaviest exposures were Javonte Williams (93 lineups), Emmett Johnson (91), James Cook III (91), DeVonta Smith (87) and D'Andre Swift (77).

Best player lines were DeVonta Smith 40.50 in 87 lineups, Javonte Williams 34.80 in 93 and Joe Milton III 34.74 in 15. Worst were Colston Loveland −1.00 in 38, Isaac TeSlaa 0.00 in 28, Saquon Barkley 0.70 in 39 and Darius Cooper 1.90 in 51.

Jahmyr Gibbs scored 48.70, the top line on the slate, and was in 0 of 150 lineups. Team-level fade coverage was fine: no slate team had zero exposure.

### Tool gaps found

The recap logs seven gaps. The material one is G1: the blocked-kick scoring rule is missing, which moves L112 from 125.94 to 127.94 and changes the inferred cash count from 96 to 102. G2 flags concentration in four low-ceiling players in 119 of 150 lineups. G3 flags the missing recap bundle. G4 flags the player-level fade miss on Gibbs. G5–G7 cover fade-tool aliases, the backup-QB gate and the no-box-line rows.

### Is it informative?

Yes. It is a complete scored portfolio with exposure and a stated cash inference. Use it for method and for exposure lessons. Do not use the cash counts as exact results: the cash set is inferred, the entry fee is missing, and G1 changes the count. Sample size is one slate.

Routing: CeminiDFS.
