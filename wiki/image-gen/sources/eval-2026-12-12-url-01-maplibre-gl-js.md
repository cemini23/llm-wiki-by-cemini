---
title: "eval 2026-12-12 URL 1 — maplibre/maplibre-gl-js (Integrate premise failed, version-pin Fix)"
type: source
related:
  - entities/tools/maplibre-gl-js.md
  - "@osint-wiki/concepts/atlas-engine.md"
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | maplibre/maplibre-gl-js |
| Source type | URL — GitHub repository. URL 1 is one section inside the Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://github.com/maplibre/maplibre-gl-js |
| Licence | **BSD-3-Clause** — `LICENSE.txt` is the standard three-clause text. GitHub reports NOASSERTION |
| Stars / created | about 12,300 stars. Active in December 2026; main moved to v6.22.0 |
| Tier | **Integrate — premise failed. Downgraded to a version-pin Fix** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — URL 1 is one section inside it |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation record plus operator Phase-0 facts) |

## Narrative

### The evaluation premise is wrong

The document says to upgrade Atlas101 to v6.21.0+ "to verify/close CVE-2026-85061". That premise fails.

- The advisory is real. OSV lists **GHSA-jrc7-96c5-q579**, aliased **CVE-2026-85061**. It is an XSS sanitizer bypass in `DOM.sanitize()`.
- The affected range is **introduced in 6.0.0 and fixed in 6.4.1**.
- The Atlas101 `pnpm-lock.yaml` resolves `maplibre-gl@6.20.0`. That version is far past the fix. **It is not vulnerable. There is nothing to close.**

A fix that is already installed is not a reason to act. Do not write a work item to chase the CVE.

### The real defect

`apps/web/package.json` declares `"maplibre-gl": "latest"`. That is an unpinned version spec. Any install can pull an arbitrary future version, including a regression or a malicious release.

This is a supply-chain defect. It is a better finding than the CVE. The correct action is small: replace `latest` with an exact version, then let the lockfile control upgrades.

### What the library offers

- v6.x is TypeScript and WebGL2, ESM-only since v6.0.0.
- v6.15 added experimental custom planar CRS through `addProjection()` with proj4.
- v6.20 added W3C CSS layer blend modes (`*-layer-blend`).
- Later releases added CPU DEM terrain raycasting, integer vertex attributes and MapLibre Tile accept headers.

The print and cartography levers stand on their own. They do not need the security story.

### Judgement

The Integrate grade survives only as a version pin. The capability claims (planar projections, blend modes) are worth a later look for the map-print pipeline. The security claim in the document is closed by the existing lock entry. [CONFIRMED — OSV advisory plus local lockfile reading, 2026-12-12]

The document also notes open issue #9265, a clamp regression reported on v6.16.0 to v6.21.0. Check it before any deliberate version move.
