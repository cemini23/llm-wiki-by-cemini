---
title: "Fantasy-Map-Generator — MIT Voronoi world generator (Extract only)"
type: entity
related:
  - sources/eval-2026-12-12-url-02-azgaar-fantasy-map-generator.md
  - concepts/agentic-pcg-level-design.md
updated: 2026-12-12
maturity: draft
---

## Raw Concept

Surfaced by `sources/eval-2026-12-12-url-02-azgaar-fantasy-map-generator.md`, URL 2, batch 2026-12-12. Graded Extract into the Game-Time workstream.

The question this page answers: which parts of FMG are safe and useful to take, and which parts are not?

## Narrative

### What it is

A browser-based fantasy world generator. It produces a full macro-geography from one seed: landmass, heightmap, rivers, climate, biomes, states, cultures and settlements.

### Licence

MIT. The file names Copyright Max Haniyeu (Azgaar). It adds a clause that permits unrestricted commercial sale of derivative maps and assets. [CONFIRMED — licence file read 2026-12-12]

### What to take

- The Voronoi cell engine and its cell graph.
- Hydrology, climate and biome rules.
- Territory growth and burg placement.
- The architecture: settings to generators, pure world data, renderer. Editors sit on a parallel path into the same world data.

### What not to take

- The legacy UI codebase.
- The SVG renderer, which slows on dense maps.
- The fantasy templates, Electron shell and icon assets.

### Constraint for the port

Game-Time is deterministic and offline-first. The port must use a seeded PRNG and must keep world state free of render calls. A single seed must regenerate an identical world.

### Status

Extract candidate. No code adopted yet. Module selection is open. [NEEDS VERIFICATION 2026-12-12]
