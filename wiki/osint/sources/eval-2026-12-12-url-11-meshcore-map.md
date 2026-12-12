---
title: "eval 2026-12-12 URL 11 — meshcore-profiles/map (LoRa node map, Context)"
type: source
related:
  - sources/eval-2026-12-12-url-12-npz-tactical-map.md
  - sources/eval-2026-12-12-url-13-mapbox-gl-js.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | meshcore-profiles/map |
| Source type | URL — GitHub repository, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://github.com/meshcore-profiles/map |
| License | **MIT** |
| Stars / commits / issues | 3 stars on the repo page; the organisation listing showed 1. Last commit December 2026 (`aefcd30`, IndexNow key and script). 0 issues in the organisation listing. Node.js >= 26, MongoDB, Redis |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document) |

## Narrative

A live map of global MeshCore off-grid LoRa network nodes. One codebase serves
map.meshcoreprofiles.com and mapa.meshcorepolska.org.

The stack is Leaflet and an ES-module front end over a Node 26 back end. State lives in
memory and Redis. Daily snapshots go to MongoDB. A MessagePack API (`GET /api/v1/nodes`)
serves the node list.

Features include distance measurement, node routing, terrain analysis with elevation
profile and optical line of sight, a theoretical radio coverage layer, and optional
visitor-supplied Esri, MapTiler or CARTO basemap keys. A recent commit adds an IndexNow
key and script, and a shared global SEO module.

### Why Context

- **Weight.** The live map needs Node 26, MongoDB and Redis. The shipped atlas stack is
  static: MapLibre GL JS and PMTiles with no back end. A live telemetry service adds a
  runtime the atlas does not have.
- **Duplicate.** The shipped SEO collector already automates IndexNow in Python. The
  repository's IndexNow script adds no new capability.
- **Small base.** Three stars and a single primary maintainer.

The reference value is architectural, not operational. Two parts are worth reading: a
compact MessagePack payload for geospatial node data, and a browser-side optical
line-of-sight terrain profile. Keep the code outside the atlas build.

### Open questions

- `[OPEN QUESTION 2026-12-12]` The terrain line-of-sight method was not read. Whether it
  uses a public elevation tile source with a licence compatible with the atlas is unknown.
