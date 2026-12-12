---
title: "eval 2026-12-12 URL 13 — mapbox/mapbox-gl-js (proprietary map SDK, Pass)"
type: source
related:
  - sources/eval-2026-12-12-url-11-meshcore-map.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | mapbox/mapbox-gl-js |
| Source type | URL — GitHub repository, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://github.com/mapbox/mapbox-gl-js |
| License | **Proprietary.** Mapbox Web SDK Licence and Mapbox terms of service. Not open source since v2.0 in December 2020 |
| Stars / commits / issues | 12.5k stars. Active December 2026, v3.36.1, updated within 12 hours. 1.4k open issues. TypeScript and WebGL |
| Tier | **Pass** (dead end) |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document) |

## Narrative

An interactive vector-map Web SDK in TypeScript and WebGL. Version 3.36.1 adds 3D terrain,
procedural buildings, raster-array layers, a TileProvider for PMTiles raster tiles, Meshopt
v1 models, client-side fontstack compositing, and a TypeScript 7 upgrade.

### Why Pass

- **Licence.** The Mapbox Web SDK Licence limits use to paid, metered Mapbox plans. It
  forbids changes to billing, accounting or data-collection code. It transmits
  de-identified usage and location telemetry. This fails the permissive-only rule.
- **Cost.** Every map load is a metered SaaS charge. API tokens need management.
- **Already covered.** The shipped atlas stack runs MapLibre GL JS, the BSD-3-Clause fork
  of the pre-v2.0 code, with self-hosted PMTiles. It costs no API fee and has no telemetry.

This is a dead end, not a candidate. MapLibre GL JS v6.21+ is the canonical choice for a
map stack. Record the technical feature list only as a comparison point when MapLibre lags
on a specific feature.
