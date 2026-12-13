---
title: "eval 2026-12-13 URL 10 — pengx17/live2d-forge (Context, layered PSD and QA gates)"
type: source
related:
  - concepts/amodal-intrinsic-layer-decomposition.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | pengx17/live2d-forge |
| Source type | URL — GitHub repository. URL 10 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/pengx17/live2d-forge |
| Licence | **MIT** reported on the project site `live2d-workflow.pages.dev` |
| Stars / commits / issues | 285 stars. Active; updated within 8 hours on the GitHub topic listing. Issue count not found |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

A JavaScript CLI and a pure-WebGPU browser stage. It turns a single character illustration into a Live2D rig. The pipeline decomposes one image into five perception maps and 44 single-hop layered PSD components. It gates the output with 27 automated QA checks and runs a dual-backend Colab and NB3 workflow.

It does not fit any active product. Anime and VTuber skeletal rigging does not serve the castle-sim or RTS work. Game-Time needs 2D hex and tilemap strategy sprites and UI assets, not 44-layer Live2D character rigs.

It is Context for two architectural ideas:

1. **Single-image layered decomposition.** One image becomes explicit, named layers.
2. **Multi-gate visual QA.** A pipeline of 27 automated checks that stops a bad layer before rigging.

Both transfer to image asset pipelines. Neither requires adoption of the tool.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The "NB3" perception and layering backend may need a proprietary cloud image API (for example Gemini Nano Banana 3), not local open weights. Confirm this before any revisit.
- `[NEEDS VERIFICATION 2026-12-13]` The MIT licence is reported on the project site and was not read from a repository LICENSE file.
