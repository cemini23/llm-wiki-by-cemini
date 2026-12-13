---
title: Sparse edit maps — compute follows the edit region
type: concept
related:
  - sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md
  - concepts/pixel-space-programmatic-image-editing.md
  - sources/arxiv-2612-11698-revelio-sparse-edit-maps.md
  - concepts/causal-multi-turn-image-editing.md
  - concepts/layered-diffusion-content-preserving-video-editing.md
  - concepts/budget-aware-diffusion-caching.md
maturity: draft
created: 2026-12-10
updated: 2026-12-13
---

## Raw Concept

The question this page answers: **can an editor change only the tokens that must change, and keep every other token exact?** The evidence base is Revelio (arXiv:2612.11698).

## Narrative

**The default cost model is wrong for local edits.** A diffusion editor encodes the input, denoises a full set of output tokens from noise, and decodes them. Every token is new, so identity drifts and compute is fixed by image size, not by edit size.

**The finding.** A local edit lives in a few latent tokens. Paste the edited tokens into the input latent around the edit region, and the edit is intact. Every other pixel is almost unchanged. Preservation becomes a property of the latent copy, not a side effect of training.

**The method has two stages.** A map predictor marks the tokens that will change, including tokens for new content. A sparse editor denoises only the marked tokens; all other tokens are copied from the input and never enter the network. Compute then follows the edit area.

**What it buys.**
- **Exact preservation.** Unedited regions are copied, not regenerated.
- **Edit-proportional compute.** The paper reports 2.8 to 3.9 times less DiT compute.
- **Drift-free multi-turn chains.** Each turn preserves the previous state exactly, so errors do not accumulate.
- **Map-guided control.** The user can move or resize the map to choose the edit location.

**What it costs.**
- The predictor adds one forward step before every edit.
- The gain depends on map precision. A missed region stays unedited, because the copy is literal.
- The method needs access to the base editor's latent interface. It is not a black-box wrapper.

**Relation to neighbours.** Caching (@concepts/budget-aware-diffusion-caching.md) skips redundant compute across steps but still processes every token. Layered compositing (@concepts/layered-diffusion-content-preserving-video-editing.md) preserves content in RGB space and still pays full generation cost. Sparse edit maps change which tokens exist at all. The three are complementary.

## Snippets

> "Every output token is regenerated, whether the edit needs it or not. Nothing keeps the unedited content unchanged. And the compute does not depend on the size of the edit." [Source: arxiv-2612.11698 p.1]

## Dead Ends

- **Reading the map as a mask.** A user-drawn mask cannot mark where new content will appear. The predictor must infer that region.
- **Expecting this from a hosted API editor.** The method needs latent-level access. A text-in, image-out endpoint cannot expose it.
