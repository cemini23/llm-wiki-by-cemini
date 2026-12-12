---
title: "eval 2026-12-12 second batch URL 7 — AntiqueAtlasTeam/AntiqueAtlas (Pass)"
type: source
related:
  - sources/eval-2026-12-10-url-07-antiqueatlas.md
  - sources/eval-2026-12-12-r-url-06-atlas-2023.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | AntiqueAtlasTeam/AntiqueAtlas |
| Source type | URL — GitHub repository. Section "URL 7" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/AntiqueAtlasTeam/AntiqueAtlas |
| License | **GPL-3.0** |
| Stars / commits / issues | 267 stars, 104–105 forks. GitHub issues active through 2026-10-27. 83 open issues |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A Java Minecraft mod for Forge, NeoForge and Fabric. It draws a hand-drawn parchment world map from biome-keyed tiles, with waypoints, markers, PNG export and a tile API.

Three reasons it stops here:

- **Licence.** GPL-3.0, and the art packs are CC BY-NC-SA. Both violate the zero-copyleft rule on the game and atlas projects.
- **Runtime.** Java against a Minecraft modding API. Nothing transfers to a browser or TypeScript stack.
- **Scope.** A cosmetic world map is not a mechanic.

The one idea worth a sentence: biome-keyed parchment tiles read well in an exploration game. That is an art note, not a dependency.

## Dead Ends

- Java mod code as a reference implementation. The API surface is Minecraft-specific and the licence blocks reuse.
