---
title: "eval 2026-12-10 URL 19 — TheoxProject/RaceAtlas (MIT cycling atlas, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-08-poi-atlas.md
  - sources/eval-2026-12-10-url-12-oldmapsonline.md
  - sources/eval-2026-12-12-r-url-19-raceatlas.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | TheoxProject/RaceAtlas |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved by local pre-fetch on 2026-12-10 |
| URL | https://github.com/TheoxProject/RaceAtlas |
| License | **MIT** — GitHub licence API, confirmed by the README badge |
| Stars / commits / issues | 1 star. 3.6 MB. JavaScript + Python. Pushed 2026-12-10 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed (README, API metadata) |

## Narrative

A full-screen interactive map and monthly calendar for cycling race starts across 12 French departments. React 19, MapLibre GL JS 5, Flask 3, PostgreSQL 17. It offers 2.5D altitude and 3D summit terrain, keyless basemaps (OpenFreeMap, IGN), category filters, radius search, a calendar and `.ics` export, with optional Neon Auth accounts.

### Verdict after pre-fetch

The slug guess was right about an atlas, but the domain is cycling events, not demographic or terroir GIS.

- **Track A:** no named gap in FlavorOrigins. The one transferable pattern is the filter-state continuity between map and calendar, and the `.ics` export of a filtered set.
- **Track B:** a Flask plus PostgreSQL plus React app is not a harness component.

**Tier: Context. Harness: NONE.** No brief. It is useful as a MapLibre interaction reference for Atlas101, not as a dependency.

### Open questions

- `[NEEDS VERIFICATION 2026-12-10]` Confirm the basemap and terrain tile licences before reusing any style. IGN and Mapterhorn terms differ.
