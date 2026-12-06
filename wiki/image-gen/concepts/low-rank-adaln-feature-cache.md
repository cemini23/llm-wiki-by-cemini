---
title: Low-rank AdaLN feature cache for diffusion inference
type: concept
tags: [concept, inference, caching, diffusion, memory, adaln]
keywords: [low-rank cache, AdaLN modulation, feature caching, Test-Time Correction, TaylorSeer, HiCache, cache memory, rank budget]
related:
  - sources/arxiv-2612-06318-liteca-memory-efficient-feature-caching.md
  - entities/models/liteca.md
  - concepts/budget-aware-diffusion-caching.md
  - entities/models/flux-1-dev.md
  - entities/models/qwen-image-2512.md
  - entities/models/hunyuanvideo-1-5.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Question this page answers: feature caching cuts compute, but the cache itself costs memory. Can the cache shrink without losing the quality gain?

From LiteCa (arXiv:2612.06318, National Yang Ming Chiao Tung University), ingested 2026-12-06. See @sources/arxiv-2612-06318-liteca-memory-efficient-feature-caching.md.

## Narrative

### The cost the caching papers hide

A DiT runs the same blocks at every denoising step. Feature caching runs the full network only at anchor steps and estimates the skipped steps. Forecasting hosts — TaylorSeer, HiCache — fit the recent feature history and extrapolate.

The saving is compute. The bill is memory. Module-level caching keeps one feature tensor per module, plus its history. Higher-order extrapolation keeps more history. On a video DiT at high resolution, the cache passes the GPU budget on its own. The paper reports TaylorSeer on HunyuanVideo at 720p across 129 frames exceeding a 96 GiB single-GPU budget.

### The observation

AdaLN modulates each block with a gate, a scale, and a shift, all functions of the timestep. Those trajectories are low-rank across timesteps. The gate curves have a similar shape, and the singular values of the module-by-timestep matrix decay quickly. The property holds on FLUX.1-dev and Qwen-Image, so it is not one model's quirk. `[TENTATIVE]` — two model families in one paper.

### The factorization

Take the gate for module `ℓ` at step `t`. Split it into a time-varying basis `b_k(t)` and a time-invariant module weight `w_lk`. Sum over modules. The sum collapses the module features into `K` aggregated caches plus one residual cache. The rank `K` is the memory dial:

- `K = 0` gives plain residual caching — one cache, cheapest, least accurate.
- Larger `K` approaches module-level caching.
- One representation spans both endpoints.

### Test-Time Correction

Choosing `K` fixes how much module detail you keep. Test-Time Correction then estimates a correction coefficient at the existing anchor steps. It is online, with no offline search and no change to the host forecaster. It raises quality beyond both fixed endpoints. The paper reports that the best coefficient can lie away from `K = 0` and `K = 1`.

### What it buys

Cache memory falls 90.6–99.17% on image models and 91.1–99.2% on video models. Speedups run 3.14–4.88× over full-step inference. Quality rises at every evaluated rank in the four model–host image pairs.

On FLUX.1-dev, TaylorSeer uses 6.012 GiB and runs at 3.83×. LiteCa at rank 1 uses 0.141 GiB and runs at 4.88×, with higher PSNR. On HunyuanVideo, 28.367 GiB falls to 0.934 GiB, and latency falls from 43.0 s to 39.0 s.

### Relation to the caching stack

This sits inside @concepts/budget-aware-diffusion-caching.md. ReCache and BudCache decide *which* steps to recompute. LiteCa decides *how to store* the features those schedules use. The two compose: a budget-aware schedule sets the anchors, and LiteCa compresses the cache behind them.

### Practical reading

The lever is memory, not step count. It lets an existing caching stack fit a smaller card, or run a larger resolution, without retraining. Order of work: measure cache size first, then latency. If the cache already fits, rank 0 or 1 is enough. If it does not, rank buys quality back.

### Limits

- The method assumes a linear host extrapolator and low-rank AdaLN trajectories. Both are empirical, not guaranteed.
- The best rank depends on the model and the host, so it needs a small sweep.
- Quality is measured by PSNR, SSIM, and LPIPS against a full-step reference, not by human study.
- The paper states no code repository.
- Timings are on Blackwell Pro 6000 cards.

## Snippets

> "Storing module-level features and their historical states introduces substantial cache memory overhead." [Source: arxiv-2612.06318 p.1]

> "LiteCa replaces L module-level caches with only K + 1 caches per history node." [Source: arxiv-2612.06318 p.6]
