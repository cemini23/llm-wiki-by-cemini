---
title: "LiteCa — memory-efficient feature caching for diffusion (arXiv:2612.06318)"
type: source
tags: [paper, inference, optimization, caching, diffusion, memory]
keywords: [LiteCa, feature caching, AdaLN, low-rank, Test-Time Correction, TaylorSeer, HiCache, FLUX, Qwen-Image, HunyuanVideo, Wan, MiniMax-H3]
related:
  - concepts/low-rank-adaln-feature-cache.md
  - entities/models/liteca.md
  - concepts/budget-aware-diffusion-caching.md
  - entities/models/flux-1-dev.md
  - entities/models/qwen-image-2512.md
  - entities/models/hunyuanvideo-1-5.md
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration |
| Authors | Mian-Heng Shan, Cheng-De Fan, Cheng-Yu Yang, Cheng-Kuan Lin, Yu-Chee Tseng, Yu-Lun Liu |
| Affiliation | Department of Computer Science, National Yang Ming Chiao Tung University |
| Type | arXiv:2612.06318v1 [cs.CV], 3 Dec 2026, preprint under review, 36 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.06318-liteca-memory-efficient-feature-caching-for-diff.pdf` |
| URL | https://arxiv.org/abs/2612.06318 · https://samynhn.github.io/LiteCa/ |
| Retrieved | 2026-12-06 |
| Read status | read (abstract, method, results tables) |

## Narrative

**Problem.** Forecasting-based feature caching (TaylorSeer, HiCache, and similar) skips DiT evaluations by reusing or extrapolating module features. The compute saving is real, but the cache is expensive: every module and every history order needs its own feature tensor. Higher-order extrapolation needs more history, so memory grows with the order. The paper calls this a memory-for-computation trade-off.

**Observation.** AdaLN modulation parameters split into gate, scale, and shift. Their trajectories over denoising steps have a strong low-rank structure. The gate curves are near-identical in shape across timesteps, and the singular-value spectrum of the module-by-timestep matrix decays fast. The same holds on FLUX.1-dev and Qwen-Image. [Source: arxiv-2612.06318 p.2, p.5]

**Method.** LiteCa factorizes each gate into a time-varying basis `b_k(t)` and a time-invariant module weight `w_lk`. That lets it sum module features into **K aggregated caches plus one residual cache**, replacing L module caches with K + 1. Rank K sets the memory budget. K = 0 reduces to plain residual caching; larger K approaches module-level caching. A **Test-Time Correction** step estimates a correction coefficient at existing anchor steps. It improves quality without changing the host forecaster and without an offline search. [Source: arxiv-2612.06318 p.5–6]

The method is training-free and plug-and-play. It runs on top of TaylorSeer, HiCache, CG-Taylor, and FreqCa.

**Results.** Cache memory falls **90.6–99.17%** on text-to-image and **91.1–99.2%** on text-to-video, with speedups of 3.14–4.88× over full-step inference.

| Model | Host | Cache | Latency | Speedup | PSNR |
|-------|------|-------|---------|---------|------|
| FLUX.1-dev | TaylorSeer | 6.012 GiB → **0.141 GiB** (rank 1) | 4.263 → 3.345 s | 3.83× → 4.88× | 16.03 → 16.92 |
| Qwen-Image-2512 | HiCache | 16.93 GiB → **0.281 GiB** | — | 3.19× | 20.02 |
| HunyuanVideo | TaylorSeer | 28.367 GiB → **0.934 GiB** (rank 3) | 42.99 → 39.02 s | 3.12× → 3.43× | 20.99 → 22.45 |
| MiniMax-H3 | TaylorSeer | 19.56 GiB → **0.78 GiB** | — | 4.64× → 5.69× | — |

Quality rises at every evaluated rank in all four model–host image pairs. The optimal rank differs by model and host: rank 1 for FLUX with TaylorSeer, rank 0 for Qwen-Image with HiCache. [Source: arxiv-2612.06318 p.7–9, p.32]

**Memory ceiling.** At native video settings, TaylorSeer on HunyuanVideo (720p, 129 frames) and MiniMax-H3 (1344×768, 124 frames) exceeds a 96 GiB single-GPU budget. LiteCa at rank 0–2 fits, using about 69–73 GiB peak on MiniMax-H3. [Source: arxiv-2612.06318 p.30]

**Limits.** The method assumes the host extrapolator is linear in its cached features and that the AdaLN trajectories are low-rank. Both hold empirically on tested models, not by construction. Quality is judged by PSNR, SSIM, and LPIPS against a full-step reference, not by human study. The paper states no code repository; the project page is public. All timings run on NVIDIA Blackwell Pro 6000 GPUs. `[TENTATIVE]` for older cards.

### Workspace relevance

This is a **memory** lever, not a step-count lever. It lets an existing caching stack run on a smaller card or at a larger resolution. Four of the six tested models are already in the persona stack: FLUX.1-dev, Qwen-Image-2512, HunyuanVideo, Wan 2.1. For the video VAE and token-budget question, this paper does not change decode cost — it shrinks the DiT feature cache. See @concepts/low-rank-adaln-feature-cache.md, @concepts/budget-aware-diffusion-caching.md, and @entities/models/liteca.md.

## Snippets

> "The Adaptive Layer Normalization (AdaLN) modulation parameters exhibit a low-rank structure, enabling LiteCa to build a more compact cache representation with an adjustable rank for different memory budgets." [Source: arxiv-2612.06318 p.1]

> "LiteCa reduces feature-cache memory by 90–99% compared with module-level caching, while improving both inference speed and generation quality." [Source: arxiv-2612.06318 p.1]
