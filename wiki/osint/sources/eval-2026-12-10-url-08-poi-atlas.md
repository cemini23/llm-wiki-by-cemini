---
title: "eval 2026-12-10 URL 8 — Tasour/poi-atlas (MIT offline POI PWA, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-09-atlas-suisse.md
  - sources/eval-2026-12-10-url-19-raceatlas.md
  - sources/eval-2026-12-12-r-url-08-poi-atlas.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Tasour/poi-atlas |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved by local pre-fetch on 2026-12-10 |
| URL | https://github.com/Tasour/poi-atlas |
| License | **MIT** — GitHub licence API |
| Stars / commits / issues | 0 stars. 3.9 MB. JavaScript. Pushed 2026-12-10 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed (README, API metadata) |

## Narrative

An offline-first PWA catalogue of tourist points of interest. Each search area becomes a tile with a full-screen map and a decision card per place: the first Wikipedia paragraph, traveller notes, duration, price, hours and access. Every fact names its source and every image its licence. It exports a multi-list `.kmz` for Organic Maps. The test bed is Cambodia, with 15 reference POIs.

### Verdict after pre-fetch

The slug guess was partly right. It is an atlas, but a travel POI catalogue, not a terroir or GIS dataset.

- **Track A:** no fit with FlavorOrigins. The cartridge model is beverage and food terroir, not tourism. The reusable idea is the per-fact provenance card, which FlavorOrigins already approaches through source citations.
- **Track B:** a PWA with `maplibre-gl`, `d3` and eight Node dependencies is not a harness component.

**Tier: Context. Harness: NONE.** No brief. Keep as a reference for offline tile packaging and per-fact licensing.

### Open questions

- `[NEEDS VERIFICATION 2026-12-10]` Confirm the POI data provenance. If any layer derives from OpenStreetMap, ODbL applies and the data cannot enter FlavorOrigins.
