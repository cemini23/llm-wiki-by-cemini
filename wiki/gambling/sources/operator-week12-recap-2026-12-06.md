---
title: "FanDuel Week 12 recap — Sunday 29 November 2026 main slate (contest 137125), 150 lineups"
type: source
related:
  - concepts/dfs-lineup-portfolio-recap.md
  - entities/tools/ceminidfs.md
  - entities/platforms/fanduel.md
  - sources/operator-dfs-slate-2026-11-29.md
  - sources/operator-dfs-salaries-2026-11-29.md
  - sources/operator-fd-lineups-2026-11-29.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | FanDuel NFL Week 12 recap: Sunday 2026-11-29 main slate (contest 137125), 150 lineups |
| Author | Cemini23 |
| Type | Operator document, .docx, graded portfolio recap |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/week12recap.docx` |
| Retrieved | 2026-12-06 (file timestamp 2026-12-03 20:45) |
| Slate date | 2026-11-29 (built 2026-12-03 05:59 PM ET) |
| Read status | read (slate, scores, exposure, QB check, tool gaps) |

## Narrative

### What it is

A headless grade of the 150-lineup FanDuel portfolio on the Week 12 Sunday main slate, contest 137125. The build used `_src_lineups.csv` (150 rows by 9 slots, IDs only) and `_src_fd_sun.csv` (471 player rows). Nothing was entered, submitted, swapped or signed in. [Source: week12recap.docx]

### Slate and inputs

Nine games, all final: ATL@MIN, BAL@HOU, NO@CIN, NYG@IND, NYJ@MIA, TEN@JAX, NE@LAC, SEA@SF and WSH@ARI. Sunday Night (LV@CLE) is off the slate. The other Week 12 games were on separate contests or not on contest 137125.

All 150 lineups scored. Zero unresolved IDs and zero pending lineups. Every one of the 107 unique player IDs resolved in the 471-row salary pool.

### Scores

| Measure | Value |
|---|---|
| Scored lineups | 150 of 150 |
| Minimum | 61.44 |
| Median | 108.83 |
| Maximum | 163.54 |
| Mean | 111.46 |
| Total | 16,719.16 |

Rank buckets: 1-10 from 146.04 to 163.54 (median 147.99); 11-20 from 138.32 to 145.94; 21-30 from 130.50 to 137.82; 31-150 from 61.44 to 126.84.

### What got graded

- **Top line.** L046, 163.54 points: C.J. Stroud, Aaron Jones Sr., Bijan Robinson, Carnell Tate, Nico Collins, Zay Flowers, T.J. Hockenson, Christian McCaffrey and New Orleans D/ST.
- **Best players.** Jonathan Taylor (IND) 34.40 in 33 lineups, Bijan Robinson (ATL) 28.30 in 52, C.J. Stroud (HOU) 27.54 in 24, Jaxon Smith-Njigba (SEA) 26.30 in 22, Zay Flowers (BAL) 22.50 in 49.
- **Worst players.** Teagan Quitoriano (ARI) 0.00 in 17 lineups, Phil Mafah (NYG) 0.00 in 16, Ja'Marr Chase (CIN) 2.00 in 52, Breece Hall (NYJ) 2.30 in 45.
- **Exposure.** Bijan Robinson, Christian McCaffrey, Derrick Henry and Drake London each sat in 52 of 150 lineups. Ja'Marr Chase was also in 52. The lowest team books were LAC 4 of 150 and NE 10 of 150.
- **Omitted top scorer.** Rhamondre Stevenson (NE) scored 43.00, the top line on the slate, and was in 0 lineups. Malachi Fields (NYG) scored 25.00 in 0 lineups.
- **QB gate (C2).** All nine rostered quarterbacks started. C.J. Stroud was CLAIMED pre-lock from one source; the box confirms he started and scored 27.54.

### Tool gaps measured

Nine gaps are recorded, each `do_not_auto_apply: true`. The main ones:

- **G1, D/ST type filter.** A `Fumble Recovery (Own)` play was mis-credited as an ARI D/ST touchdown, and a WSH kickoff fumble return was not credited. The packet keeps the live scores and does not silently correct them.
- **G2, ownership concentration.** 76 of 150 lineups held Ja'Marr Chase or Breece Hall. Both scored under 2.5 points.
- **G3, projection.** No projection bundle and no projections file exist, so MAE was not computed.
- **G4, fade coverage.** The fade report path was missing. The tool's actuals join still has no JAC/JAX, WAS/WSH or LA/LAR alias.
- **G9, omitted top scorer.** No automatic add. Review whether a near-fade club should trigger a "top-of-club not in the book" warning.

### Statistical weight

The recap scores 150 lineups on one slate. It proves the exact points per lineup and the exposure and fade counts. It cannot prove three things:

- **Cash count.** `CASH_SET=UNKNOWN`. No standings screenshot or results CSV exists, so no cash line, rank, payout or winnings are stated.
- **ROI or paper PnL.** No entry fee and no cash line, so paper PnL is NO_EVIDENCE.
- **Projection accuracy.** No projection bundle, so MAE is not computed.

Treat this as a method check and a tool-gap test, not a performance record. One slate and one portfolio carry no statistical weight for strategy. [OPEN QUESTION 2026-12-06] No recap has yet run against a saved projection bundle.

Routing: CeminiDFS. This is DFS portfolio grading. It is not parlay or SGP work.
