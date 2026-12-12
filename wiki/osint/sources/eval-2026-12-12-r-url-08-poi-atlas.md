---
title: "eval 2026-12-12 second batch URL 8 — Tasour/poi-atlas (MIT offline POI PWA, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-08-poi-atlas.md
  - sources/eval-2026-12-12-r-url-19-raceatlas.md
  - sources/eval-2026-12-12-r-url-09-atlas-suisse.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Tasour/poi-atlas |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved through the GitHub API on 2026-12-12 |
| URL | https://github.com/Tasour/poi-atlas |
| License | **MIT** — GitHub API, 2026-12-12 |
| Stars / commits / issues | 0 stars. Created 2026-12-10. French description: a catalogue of tourist points of interest as an offline PWA |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed (API metadata, prior page) |

## Narrative

### Verdict history

The document graded it `UNVERIFIED_RETRIEVAL`: a direct fetch failed without an explicit 404, 410 or DNS error, and an exact-slug search returned only unrelated repositories. The retry resolved it on 2026-12-12. The repository is real: MIT, 0 stars, created two days earlier, an offline tourist POI PWA.

### Rule applied

v10.16: a retrieval failure is not a finding about the repository. The first verdict describes the fetch, not the code. It is not a Dead End and it is not UNAVAILABLE.

### Verdict

**Tier: Context. Harness: NONE.** It is an atlas by name, but a travel catalogue by subject. Two ideas transfer: per-fact provenance cards, and offline tile packaging. FlavorOrigins is a terroir atlas, not a tourism index, so there is no product gap.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` POI data provenance. If any layer derives from OpenStreetMap, ODbL applies and the data cannot enter FlavorOrigins.
