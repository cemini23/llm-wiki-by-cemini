---
title: "TRACER: Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models (arXiv:2612.35525)"
type: source
related:
  - concepts/quantized-causal-world-models.md
  - concepts/causal-clip-attention-long-video.md
  - concepts/world-models-video-generation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | TRACER: Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models |
| Authors | Yufeng Yuan*, Shuaiting Li* (equal contribution), Jiahao Wang, Jingye Chen, Qiuyu Wang, Hao Ouyang, Yujun Shen, Haibin Shen, Yao Yao (corresponding) |
| Affiliation | Nanjing University; Zhejiang University; Ant Group |
| Type | Preprint, arXiv 2612.35525v1 [cs.CV] |
| arXiv | 2612.35525, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf` |
| URL | https://arxiv.org/abs/2612.35525 |
| Pages | 27 |
| Read status | read |

## Narrative

TRACER is a post-quantization calibration method for **causal video world models**. These models generate video sequentially under camera and action control. Their DiT backbones have high memory and latency cost. Weight-activation quantization (W3A8, W4A8) works on bidirectional video diffusion, but on causal models it causes visual quality to degrade over long rollouts. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.1]

### The cause

In a causal model, K/V projections write each chunk into the KV cache once. Later chunks read that cache many times across denoising steps. Quantizing the K/V projections compounds error forward. The diagnostic shows that restoring BF16 K/V only in current-chunk denoising delays decay; restoring BF16 K/V during KV cache construction also tracks the BF16 reference. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.2]

### The method

TRACER measures first-order **causal attention sensitivity**: how much future-chunk attention outputs respond to a perturbation in each cached K/V channel. It spends a finite rank-32 low-rank budget on the most impactful error directions. Residuals are fit in closed form against BF16 targets on self-generated quantized trajectories with two-pass recollection, then compressed by input- and sensitivity-weighted SVD. Base quantizers stay frozen. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.2] [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.7]

### Key numbers

Setup: four world models (HY-World 1.5 at ~14 s, 1280x704, 16 fps; LingBot-World 2.0 1.3B; Matrix-Game 2.0 at ~10 s, 640x352, 16 fps; LingBot-World 2.0 14B at ~15 s, 832x480, 16 fps), four quantizers (GPTQ, TurboBoA, SVDQuant, DVD-Quant), 16 calibration trajectories, rank r = 32. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.4] [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.6]

| Result | Value |
|---|---|
| W3A8 imaging quality, mean gain | +2.43 points (up to +5.39 on LingBot-World 2.0 1.3B GPTQ W3A8) |
| W3A8 tail imaging quality (`Imagetail`, last 3 s) | +3.22 points mean |
| W4A8 imaging quality, mean gain | +0.81 points (tail +1.12) |
| HY-World 1.5 GPTQ W3A8, Image | 49.66 -> 51.73 |
| HY-World 1.5 GPTQ W3A8, Imagetail | 39.80 -> 41.37 |
| HY-World 1.5 TurboBoA W3A8, Image | 60.22 -> 64.51 |
| HY-World 1.5 BF16, Image / Imagetail | 68.79 / 68.44 |

[Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.5] [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.6]

The rank-32 comparison on HY-World 1.5 GPTQ W3A8 (11.80M extra BF16 parameters per method) reports Image: GPTQ 49.66, Residual RRR 50.11, LoRC 50.73, QERA-Exact 51.35, TRACER 51.73. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.7]

Efficiency claims: under W4A8, end-to-end latency drops by up to 30.7% and peak memory by 59.0% against BF16. With W4A8 GPTQ, the paper reports 4.77%-17.05% lower latency and 13.58%-58.98% lower peak memory vs BF16, at at most 2.95% latency and 0.05 GiB overhead over GPTQ. This enables the 14B model in 48 GiB. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.1] [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.2]

### Domain fit and limits

**Domain fit: strong** for the image-gen video-generation and world-model efficiency cluster. It is a quantization and calibration method, not a new generator.

Limits: the method depends on the base quantizer preserving useful generative structure; severe backbone degradation can exceed the capacity of the local correction; and the sensitivity metric is a local diagonal approximation on calibration trajectories. [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.21] Numbers are author-reported.

## Snippets

> "Under W4A8, TRACER reduces end-to-end latency by up to 30.7% and peak memory by 59.0% over BF16." [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.1]

> "Across four causal world models and four quantizers, TRACER raises W3A8 imaging quality by 2.43 points on average (up to 5.39; +3.22 tail)" [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.2]

> "With TRACER, overall imaging quality (Image) improves by an average of 2.43 and 0.81 points under W3A8 and W4A8, respectively." [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.6]

> "TRACER refines an existing quantized model through low-rank K/V corrections, so its effectiveness depends on the base quantizer preserving useful generative structure." [Source: arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.pdf p.21]
