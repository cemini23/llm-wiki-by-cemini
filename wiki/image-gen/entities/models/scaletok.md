---
title: ScaleTok — continuous tokenizer with an adjustable latent budget
type: entity
related:
  - sources/arxiv-2612-06314-scaletok-latent-token-budgets.md
  - concepts/latent-token-budget-allocation.md
  - concepts/vae-latent-space-downstream-diffusion.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Entity from the 2026-12-06 ingest of arXiv:2612.06314. Research tokenizer from Google and Virginia Tech, project page public, no code stated.

Prompts this page: is a variable-length latent tokenizer usable outside ImageNet?

## Narrative

### What it is

A continuous visual tokenizer whose latent sequence length is set independently of the patch grid. An allocation rule maps image area to token count. Continuous Aspect-Aware Positional Embeddings keep coordinates consistent across aspect ratios.

### Build

| Item | Value |
|------|-------|
| Backbone | ViT-B/16 |
| Training | ImageNet-1K, four geometries, one tokenizer per configuration |
| Allocation rules | Fixed, square-root, linear |
| Downstream check | DiT-XL class-conditional |
| Headline result | Square-root budget, gFID 1.73 against 1.84 linear, −53% DiT FLOPs at 512² |

### Cost profile

Not a runnable model. It is a tokenizer study that sets a design rule: token count can grow with √area while quality holds.

### Status

`[OPEN QUESTION 2026-12-06]` No code published. Class-conditional only. Phase-0 audit not run. No WIRE row; this page records a research tokenizer.
