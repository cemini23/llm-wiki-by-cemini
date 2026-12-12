---
title: "eval 2026-12-12 second batch URL 19 — TheoxProject/RaceAtlas (MIT cycling atlas, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-19-raceatlas.md
  - sources/eval-2026-12-12-r-url-08-poi-atlas.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | TheoxProject/RaceAtlas |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved through the GitHub API on 2026-12-12 |
| URL | https://github.com/TheoxProject/RaceAtlas |
| License | **MIT** — GitHub API, 2026-12-12 |
| Stars / commits / issues | 1 star. Created 2026-11-10. Description: "Discover, explore and plan cycling races w…" |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed (API metadata, prior page) |

## Narrative

### Verdict history

The document graded it `UNVERIFIED_RETRIEVAL`: the direct fetch failed without an explicit 404, 410 or DNS error, and the exact-slug search returned no primary metadata. The trailing period in the pasted input was already stripped before the fetch. The retry resolved it on 2026-12-12. The repository is real: MIT, 1 star, created 2026-11-10, a cycling race atlas.

### Rule applied

v10.16: a retrieval failure is not a finding about the repository. The first verdict describes a fetch path, not the code. It is neither a Dead End nor UNAVAILABLE.

### Verdict

**Tier: Context. Harness: NONE.** The slug guess held on the atlas part and missed on the domain: cycling events, not terroir or demographic GIS. One pattern transfers to FlavorOrigins work: filter state shared between a map and a calendar, with `.ics` export of the filtered set.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Basemap and terrain tile licences before any style reuse. IGN and Mapterhorn terms differ.
