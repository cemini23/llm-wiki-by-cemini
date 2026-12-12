---
title: "eval 2026-12-12 URL 6 — konfuzed12/batangas-strava-explorer (resolved, Pass)"
type: source
related:
  - sources/eval-2026-12-12-url-08-fhy-wra-gov-tw.md
  - sources/eval-2026-12-12-url-09-az-power-outage-archive.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | konfuzed12/batangas-strava-explorer |
| Source type | URL — GitHub repository. URL 6 is one section inside the Multi-Wiki Batch Evaluation (batch 2026-12-12). Graded `UNVERIFIED_RETRIEVAL` in the document; resolved by GitHub API on 2026-12-12 |
| URL | https://github.com/konfuzed12/batangas-strava-explorer |
| Licence | **None.** No licence file. Default copyright applies |
| Stars / created | 0 stars. Created 2026-12-04 |
| Tier | **Pass** — assigned after resolution |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — URL 6 is one section inside it |
| Retrieved | 2026-12-12 |
| Read status | skimmed (metadata only; source tree not read) |

## Narrative

### Original verdict and resolution

The document graded this item `UNVERIFIED_RETRIEVAL`, because retrieval failed without an explicit 404, 410 or DNS error. It routed the item to a retry queue for local pre-fetch.

The repository resolves. GitHub API facts on 2026-12-12: it exists, it is public, it has no licence file, 0 stars, and it was created 2026-12-04.

The document was correct to withhold a grade. A retrieval failure is not a finding about the repository. The v10.16 rule applies: isolate the retrieval fault from the grading, then retry. [CONFIRMED — GitHub API 2026-12-12]

### Judgement

The slug reads as a personal Strava route explorer for Batangas, Philippines. The source tree was not read, so no UI or data claim is made.

- **Track A:** no fit. A personal GPS route viewer does not beat the Atlas101 MapLibre and PMTiles stack.
- **Track B:** no harness value.
- **Licence:** no licence file grants no reuse rights.

**Final tier: Pass. Harness: NONE.** No brief. No code reuse.
