---
title: Italy historical GIS boundaries — precision tiers and coverage gaps
type: concept
related:
  - sources/italy-historical-gis-dataset-audit-2026-12-06.md
  - concepts/historical-jurisdiction-atlas.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

The question this page answers: **which tiers of historical Italian boundary can ship under a permissive licence, and where must the atlas admit a proxy or a point?**

Source: `@sources/italy-historical-gis-dataset-audit-2026-12-06.md`. That source is an LLM-produced licence audit. Read its verdicts as claims, not established facts. This page keeps only the structure: the precision contract and the coverage gaps.

## Narrative

### The precision contract

The atlas binds every rendered layer to one of four `boundary_precision` tiers. The tier tells the user how much to trust the line. A citizenship or genealogy researcher must never see a 2026 border on a 1563 map without a label.

| Tier | What it means | Where it comes from |
|------|---------------|---------------------|
| `exact_historical` | Official contemporaneous or reconstructed boundary | ISTAT 1861–1981 provinces, ISTAT 1991–2026 comuni, geojson-italy intra-year acts |
| `epoch_generalized` | Treaty-era macro sovereign or ecclesiastical boundary | Cliopatria, quarantine-filtered OHM, clean-room public-domain plates |
| `modern_proxy_labeled` | Geometry derived by dissolving modern ISTAT polygons | Restoration provinces, Archivi di Stato jurisdictions, modern dioceses |
| `point_jurisdiction` | Seat, centroid, or cathedral point where no permissive polygon exists | Pre-1991 suppressed comuni, pre-1861 towns, cathedral cities |

The tiers are ordered from strongest to weakest evidence. A layer may downgrade, never upgrade, across time. A suppressed comune cannot claim `exact_historical` for 1890 if only a 1991 polygon exists.

### Coverage gaps

These gaps set what the atlas can draw:

- **ISTAT historical polygons cover 1861–1981 at macro and provincial scale.** Provincial shapefiles are documented for 1931–1981. No open municipal polygons exist for 1861–1981.
- **Open municipal polygons start at 1991.** ISTAT annual snapshots run 1991–2026. geojson-italy adds intra-year dates from 2001.
- **No verified permissive polygons exist for pre-1861 sub-national divisions.** Two Sicilies provinces, Papal Legazioni, Piedmontese Divisioni, and Lombardy-Venetia have no clean vector source.
- **No verified permissive polygons exist for Catholic dioceses.** No Italian diocese vector dataset passes a strict commercial plus MIT gate.
- **No verified permissive polygons exist for the 105 Archivi di Stato jurisdictions.** The atlas derives them by dissolving ISTAT polygons.
- **No open polygons exist for 1861–1990 suppressed comuni.** Each becomes a `point_jurisdiction` centroid, joined to its absorbing modern polygon.

### The licence rule that outranks the label

A CC0 label on a dataset is not proof that the geometry is safe. OpenHistoricalMap is CC0-dedicated, but much of its coastline, water, and stream geometry came from OpenStreetMap under CC-BY-SA 2.0.

So the atlas must trace each feature to its upstream geometry. The rule for OHM is a quarantine filter: drop every non-allowlisted `license=*` object, strip OSM coast and water tags, and clip to clean ISTAT coastlines. Use OHM only as a supplement, never as a standalone baseline.

This rule generalizes. Before a source enters the ETL, check the licence of the vertices, not only the licence of the wrapper.

### What is settled and what is not

Settled here: the four tiers, the coverage dates, and the rule that a dataset label does not prove geometry safety. These follow from ISTAT's published coverage and OHM's own licence policy.

Not settled here: every licence verdict in the source audit. The GO, CONDITIONAL, and BLOCKED rows are the document's claims. Each needs a check against the repository or licence text before it drives a build. The size models (20.62 MB, 16.9x) are estimates, not measurements.
