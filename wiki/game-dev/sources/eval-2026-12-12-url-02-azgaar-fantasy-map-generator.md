---
title: "eval 2026-12-12 URL 2 — Azgaar/Fantasy-Map-Generator (Extract, MIT)"
type: source
related:
  - entities/tools/fantasy-map-generator.md
  - concepts/agentic-pcg-level-design.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Azgaar/Fantasy-Map-Generator |
| Source type | URL — GitHub repository. URL 2 is one section inside the Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://github.com/Azgaar/Fantasy-Map-Generator |
| Licence | **MIT** — read in the licence file. Copyright Max Haniyeu (Azgaar). A licence clause affirms unrestricted commercial sale of derivative maps and assets |
| Stars / created | about 6,281 stars. Active December 2026 |
| Tier | **Extract** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — URL 2 is one section inside it |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation record plus operator Phase-0 facts) |

## Narrative

A client-side procedural world generator. It builds a Voronoi cell map and layers on heightmap, hydrology, climate, biomes, political states, cultures and burgs. It ships as a web app, as Electron installers and as a Nix flake. It is moving from plain JavaScript to TypeScript.

### Why Extract and not vendor

Do not vendor the application. The author states that the legacy UI codebase is messy, and the SVG renderer slows on dense maps. [Source: evaluation record, URL 2]

Take the algorithms and the architecture:

- Voronoi landmass and cell graph.
- Hydrology: rivers flow from height and water volume.
- Climate and biome rules.
- Political territory growth from capitals.
- Burg and settlement placement from habitability.
- The decoupling: settings to generators, generators to pure world data, world data to renderer. The editor path is UI to editors to world data to renderer. World data holds no logic and no render calls.

### Fit with Game-Time

Game-Time needs macro-geography that stays deterministic. Its hex and tile blueprint has noise, WFC and Voronoi, but no chain from tectonics to hydrology to biome to territory to settlement. FMG supplies that chain.

Requirements for the port:

- Use a seeded PRNG, so one seed regenerates the same world.
- Rasterise Voronoi cells to hex, or map the dual graph.
- Keep the pure world-data model free of render code.

### Licence and caution

MIT with a commercial-sale clause. Clean-room extraction is low risk. Do not reuse the fantasy UI templates, the Electron shell or the icon assets.

Open item: pick the cleanest TypeScript generator modules (heightmap, hydrology, biomes, states, burgs) for the hex grid. [NEEDS VERIFICATION 2026-12-12]
