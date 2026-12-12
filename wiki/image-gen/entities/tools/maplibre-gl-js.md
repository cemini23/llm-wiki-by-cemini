---
title: "MapLibre GL JS — BSD-3-Clause WebGL2 vector map renderer"
type: entity
related:
  - sources/eval-2026-12-12-url-01-maplibre-gl-js.md
  - "@osint-wiki/concepts/atlas-engine.md"
updated: 2026-12-12
maturity: draft
---

## Raw Concept

Surfaced by `sources/eval-2026-12-12-url-01-maplibre-gl-js.md`, URL 1, batch 2026-12-12. Graded Integrate. The premise failed at Phase-0 and the action became a version pin.

The question this page answers: what is MapLibre GL JS, which version is safe, and how should Atlas101 declare it?

## Narrative

### What it is

A client-side vector tile renderer. TypeScript, WebGL2, ESM-only from v6.0.0. It renders PMTiles and other vector sources in the browser without a map server.

### Licence

BSD-3-Clause. The `LICENSE.txt` file holds the standard three-clause text. GitHub shows NOASSERTION because the repository carries more than one notice. [CONFIRMED — licence file read 2026-12-12]

### Security position

| Field | Value |
|---|---|
| Advisory | GHSA-jrc7-96c5-q579 |
| Alias | CVE-2026-85061 |
| Class | XSS sanitizer bypass in `DOM.sanitize()` |
| Introduced | 6.0.0 |
| Fixed | 6.4.1 |

Atlas101 pins `maplibre-gl@6.20.0` in `pnpm-lock.yaml`. That version is not vulnerable. [CONFIRMED — OSV plus lockfile, 2026-12-12]

### The open defect

Atlas101 `apps/web/package.json` declares `"maplibre-gl": "latest"`. An unpinned spec defeats the lockfile guarantee. Pin an exact version.

### Capability notes

- v6.15 added `addProjection()` with proj4 for experimental planar CRS. This removes Mercator distortion for regional print maps.
- v6.20 added W3C CSS layer blend modes (`*-layer-blend`) for layered hillshade and terroir styling.
- Later releases added CPU DEM terrain raycasting and MapLibre Tile accept headers.

Open issue #9265 reports a clamp regression on v6.16.0 to v6.21.0. Check it before a version move.
