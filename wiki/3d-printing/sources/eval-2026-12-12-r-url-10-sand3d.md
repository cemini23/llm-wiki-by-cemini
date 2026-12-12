---
title: "eval 2026-12-12 second batch URL 10 — Sandflow-ai/sand3d (LLM-native 3D CAD, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-10-sand3d.md
  - sources/eval-2026-12-12-r-url-14-layerling.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Sandflow-ai/sand3d |
| Source type | URL — GitHub repository. Section "URL 10" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/Sandflow-ai/sand3d |
| License | **Apache-2.0** for the library; **CC BY 4.0** for all six Hugging Face datasets |
| Stars / commits / issues | About 2.6k stars on the vendor site; 2,150+ verified on 2026-11-19. v1.6.3 as of 2026-11-06 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

### What it is

A Python procedural modeling library over Blender's `bpy`, built for LLM code generation. It uses a flat named-part vocabulary: part, face, edge, joint. The full API reference and `llms.txt` fit in about 3,643 tokens. Exports: GLB, URDF, USDA, IFC, OBJ, STL.

The accompanying corpus is six Hugging Face datasets with more than 116,000 3D-as-code objects, released under CC BY 4.0.

### Constraints that shape any use

- **Python 3.13 with bpy 5.2, or Python 3.11 with bpy 4.5.** There is no wheel for Python 3.12, so it cannot enter a Python 3.12 stdlib core. Use an isolated `uv` environment.
- **Units.** Internal dimensions are millimetres. Exported STL lengths are metres, so the slicer needs a 1000x scale.
- **Licence of output art.** CC BY 4.0 requires attribution on commercial reuse.

### Verdict

**Tier: Context. Harness: NONE.** Strong fit for parametric printed parts, such as a card-scanning jig or a slab tray, but no shipped stack has that as a named revenue gap. The token-efficiency numbers are vendor-only and were not reproduced.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Release stability beyond v1.6.3, and bpy 5.2 wheel behaviour on Python 3.13 on Apple Silicon.
- `[OPEN QUESTION 2026-12-12]` Whether the compact vocabulary holds on a part with many curved surfaces. No independent test exists.
