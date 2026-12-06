---
title: NAR — native autoregressive few-step video model family
type: entity
related:
  - sources/arxiv-2612-04334-native-autoregressive-few-step-video-diffusion.md
  - concepts/native-autoregressive-video-pretraining.md
  - concepts/interactive-latency-autoregressive-video.md
  - concepts/one-step-autoregressive-video-distillation.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Entity from the 2026-12-06 ingest of arXiv:2612.04334. Research model family from HKU MMLab and JD Joy Future Academy, project page public, no weights stated.

Prompts this page: is a native AR video model usable, and what throughput does it reach?

## Narrative

### What it is

A family of autoregressive text-to-video models trained from scratch, without bidirectional pretraining. It covers multi-step and few-step variants at 0.6B and 2B.

### Build

| Item | Value |
|------|-------|
| Backbone | Wan-DiT |
| Sizes | 0.6B, 2B |
| Pretraining | Multi-step AR, independent KV writer, Decoupled Muon |
| Distillation | Causal Score Distillation (CSD), 8 NFE |
| Throughput | NAR-0.6B-4step 44.07 FPS on one H200 |
| VBench total | 84.70 (2B multistep), 83.14 (0.6B 4-step) |

### Cost profile

The 4-step 0.6B model runs a clip in 0.04 s on an H200. That is a sampler cost, not an end-to-end cost: VAE decode and KV-cache write are outside this number.

### Status

`[OPEN QUESTION 2026-12-06]` No code or weights published; project page only. Scale stops at 2B. Phase-0 audit not run. No WIRE row; this page records a research model family.

### Licence

No weights, so no licence to evaluate yet.
