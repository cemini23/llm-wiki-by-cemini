---
title: LiteCa — training-free low-rank feature-cache compressor
type: entity
related:
  - sources/arxiv-2612-06318-liteca-memory-efficient-feature-caching.md
  - concepts/low-rank-adaln-feature-cache.md
  - concepts/budget-aware-diffusion-caching.md
  - entities/models/flux-1-dev.md
  - entities/models/qwen-image-2512.md
  - entities/models/hunyuanvideo-1-5.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Entity from the 2026-12-06 ingest of arXiv:2612.06318. Framework from National Yang Ming Chiao Tung University, project page public, no code stated.

Prompts this page: can an existing caching stack fit a smaller card or a larger resolution without retraining?

## Narrative

### What it is

A training-free, plug-and-play layer that sits behind a feature-caching host. It replaces per-module feature caches with K + 1 aggregated caches, built from a low-rank factorization of the AdaLN gates. Test-Time Correction refines quality online.

### Build

| Item | Value |
|------|-------|
| Type | Inference-time cache compressor |
| Assumption | Linear host extrapolator; low-rank AdaLN trajectories |
| Memory dial | Rank K (K = 0 is residual caching) |
| Hosts tested | TaylorSeer, HiCache, CG-Taylor, FreqCa |
| Image models | FLUX.1-dev, Qwen-Image-2512, Z-Image |
| Video models | HunyuanVideo, Wan2.1-14B, MiniMax-H3 |
| Timing hardware | NVIDIA Blackwell Pro 6000 |

### Cost profile

Cache memory falls 90–99%. Speedups are 3.14–4.88× over full-step inference, but the gain over the uncompressed host is small: TaylorSeer already gives 3.83× on FLUX, and LiteCa gives 4.88×. The main win is memory and quality, not speed.

### Fit with the local stack

The tested image and video models are all in or near the persona stack. This is the cheapest way to run a heavy video model at native resolution on one card.

### Status

`[OPEN QUESTION 2026-12-06]` No code repository stated; project page only. Phase-0 audit not run. No WIRE row; this page records a research framework.
