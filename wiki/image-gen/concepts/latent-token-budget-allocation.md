---
title: Latent token budget allocation for multi-resolution diffusion
type: concept
tags: [concept, tokenizer, vae, latent-diffusion, dit, resolution, efficiency]
keywords: [token budget, square-root allocation, fixed allocation, linear allocation, CAPE, register tokens, attention cost, multi-resolution]
related:
  - sources/arxiv-2612-06314-scaletok-latent-token-budgets.md
  - entities/models/scaletok.md
  - concepts/vae-latent-space-downstream-diffusion.md
  - concepts/holistic-visual-tokenizer-umm.md
  - concepts/streaming-vae-causal-window-attention.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Question this page answers: when a model must handle several resolutions and aspect ratios, how fast should its latent token count grow with image area?

From ScaleTok (arXiv:2612.06314, Google and Virginia Tech), ingested 2026-12-06. See @sources/arxiv-2612-06314-scaletok-latent-token-budgets.md.

## Narrative

### The two costs pull apart

A patch tokenizer gives one token per patch grid cell. Double the image area and you double the token count. In a DiT, attention cost grows with the square of the token count. So a linear token budget makes the cost grow with the square of the area. That is the standard arrangement, and it is why high resolution is expensive.

A fixed token budget does the opposite. Every image gets the same token count, whatever its size. One token then carries more area at high resolution, and fine detail suffers.

### The middle path

A square-root budget grows the token count with √area. Cost grows linearly with area rather than quadratically, and each token carries less area than under a fixed budget. The question is whether reconstruction and generation survive the shorter sequence.

ScaleTok shows they do — under conditions. At 512 × 512, square-root allocation approaches linear reconstruction fidelity with half the visual tokens. Under a common DiT-XL backbone, gFID is 1.73 against 1.84, at about half the estimated cost per denoising step and −53% DiT FLOPs. `[TENTATIVE]` — class-conditional ImageNet, ViT-B/16.

### Why it is hard to compare rules

You cannot compare allocation rules on a normal patch tokenizer, because token count is tied to the patch grid. ScaleTok decouples the two. A set of learned latent tokens attends to the 2D patch grid and forms a compact 1D latent. CAPE crops one master coordinate grid to each aspect ratio before resizing. That keeps coordinate scale consistent across wide and tall images, so a single tokenizer trains jointly across four geometries.

### Text slots as registers

The paper holds the class name fixed and varies the number of padded text positions. Extra positions improve reconstruction FID under fixed and square-root allocation at large sizes, but worsen it under linear allocation. The reading: when the visual budget is tight, the extra positions act like registers, holding workspace rather than information. That is a useful warning. Padding is not always neutral.

### Where it sits

This is a latent-design question, so it belongs beside @concepts/vae-latent-space-downstream-diffusion.md. That page covers what makes a good latent; this page covers how many latent tokens to spend. It also touches @concepts/streaming-vae-causal-window-attention.md, because a streaming VAE with a bounded window still has to choose a token budget per frame. And it is a different axis from @concepts/holistic-visual-tokenizer-umm.md, which unifies understanding and generation in one tokenizer rather than studying allocation.

### Practical reading

Do not apply this to Wan or HunyuanVideo. Those use fixed spatial-temporal compression and a tuned DiT; changing the token budget means retraining both. The transferable claim is a design principle for a new tokenizer: budget can grow sub-linearly with area, and the tokenizer, not the area, sets the true capacity.

### Limits

- Class-conditional ImageNet only; no text-to-image and no video.
- ViT-B/16 scale, with a DiT-XL downstream check.
- No code repository published.
- The register effect is an interpretation of FID changes, not a mechanistic finding.

## Snippets

> "The visual token count grows linearly with image area, while the cost of computing self-attention scores in a diffusion transformer (DiT) grows quadratically with token count." [Source: arxiv-2612.06314 p.1]

> "Useful latent length is not determined by image area alone." [Source: arxiv-2612.06314 p.8]
