---
title: Pixel-space programmatic image editing (Code as Pixels)
type: concept
related:
  - sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md
  - concepts/code-proxy-video-control.md
  - concepts/sparse-edit-map-local-generation.md
  - concepts/test-time-scaling-visual-generation.md
  - concepts/causal-multi-turn-image-editing.md
  - sources/arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.md
  - concepts/pixel-programming-video-generation.md
maturity: draft
updated: 2026-12-30
---

## Raw Concept

The question this page answers: **should precise control of an image come from prompt text, from latent manipulation, or from an executable program on decoded pixels?** The evidence base is Code as Pixels (arXiv:2612.17346).

## Narrative

**Two control surfaces fail in different ways.** A text prompt cannot state an exact glyph, a count or a coordinate. A latent-space edit operates on entangled features, so a local change leaks into global appearance, and errors accumulate across turns.

**The third surface: pixels, edited by code.** Decode a clean latent estimate mid-generation, let a coding agent edit it in Python, then denoise only the changed region. The program is exact and inspectable. The diffusion model restores realism.

**What the code layer buys.**
- **Exact glyphs and counts.** A program can draw text or place N objects.
- **Bounded change.** The mask is explicit, so unmasked pixels keep their identity.
- **Drift-free multi-turn.** Each turn re-masks from the difference, so earlier content does not decay.
- **Test-time scaling.** More refinement rounds buy accuracy, with a verifier in the loop.

**What it costs.** A coding agent runs between denoising steps. That is more orchestration than one diffusion call. The trade is control for latency and per-image cost.

**Relation to neighbours.** Sparse edit maps decide *which tokens* to denoise and make compute follow the edit region. Code as Pixels decides *which pixels to change and how*, using a program as the editor. The two are complementary: a mask from code is a natural input to a sparse sampler. Code-proxy video control is the video form of the same instinct, but needs a trained proxy renderer; here the backbone stays frozen.

**Limits.** The approach depends on a capable coding agent. The paper reports benchmark wins but no cost model. `[OPEN QUESTION 2026-12-13]` Does it hold for photographic edits where "exact" is not well defined, or mainly for layout, text and object counts?

## Snippets

> "We argue that precise control belongs instead in explicit pixel space" [Source: sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md]
