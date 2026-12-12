---
title: "eval 2026-12-10 URL 10 — Sandflow-ai/sand3d (LLM-native 3D CAD, Context)"
type: source
related:
  - sources/eval-2026-12-08-url-09-layerling.md
  - concepts/novice-cad-workflows.md
  - sources/eval-2026-12-12-r-url-10-sand3d.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Sandflow-ai/sand3d |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Batch Resource Evaluation (batch 2026-12-10) |
| URL | https://github.com/Sandflow-ai/sand3d |
| License | **Apache-2.0** library; **CC BY 4.0** for six Hugging Face datasets |
| Stars / commits / issues | 2.6k stars per the vendor; 2,150+ verified on 2026-11-19. v1.6.3. Issues NOT FOUND |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed |

## Narrative

A Python procedural 3D modelling library over Blender's `bpy`, built for LLM-authored code. A flat named-part vocabulary keeps the full API reference near 3,600 tokens. It exports GLB, URDF, USDA, IFC, OBJ and STL. Six CC BY 4.0 datasets hold more than 116,000 3D-as-code objects.

### Why Context and not Integrate

The fit is physical, not software. It could generate parametric STL for card-scanning jigs and slab trays for Collectibles, and orthographic props for Game-Time. Neither is a named revenue gap in a shipped stack today.

Two practical blockers:

- **No Python 3.12 wheel.** It needs Python 3.13 with `bpy` 5.2, or 3.11 with `bpy` 4.5. The Collectibles core is Python 3.12 stdlib. Any use stays in an isolated `uv` environment.
- **Vendor-only performance claims.** The 2–6x token reduction is not independently reproduced.
- **STL unit trap.** Internal dimensions are millimetres; exported STL lengths are metres. Scale by 1000 before slicing.

**Tier: Context. Harness: NONE.** Keep it beside Layerling as a high-value 3D-printing reference. No brief.
