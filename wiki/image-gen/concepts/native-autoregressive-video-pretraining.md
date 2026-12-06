---
title: Native autoregressive video pretraining
type: concept
tags: [concept, video-generation, autoregressive, pretraining, distillation]
keywords: [native autoregressive, NAR, bidirectional pretraining gap, Causal Score Distillation, Decoupled Muon, KV writer, teacher forcing, few-step]
related:
  - sources/arxiv-2612-04334-native-autoregressive-few-step-video-diffusion.md
  - entities/models/nar-video.md
  - concepts/interactive-latency-autoregressive-video.md
  - concepts/one-step-autoregressive-video-distillation.md
  - concepts/context-matched-video-distillation.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Question this page answers: must an autoregressive video model start from a bidirectional model, and what does starting from scratch change?

From NAR (arXiv:2612.04334, HKU MMLab and JD Joy Future Academy), ingested 2026-12-06. See @sources/arxiv-2612-04334-native-autoregressive-few-step-video-diffusion.md.

## Narrative

### The adaptation tax

Almost every few-step autoregressive video model starts from a bidirectional model. The bidirectional model denoises all frames at once, which ignores the causal order of video. To make it causal and fast, the pipeline adds stages: teacher forcing, ODE initialization, distribution matching distillation. Each stage is a chance to lose quality. Causal Forcing and similar methods pay this tax.

### The alternative

Train the AR model from scratch. Two mechanisms make it work.

**An independent KV-cache writer.** The writer encodes clean context frames into the cache. A separate network encodes the noisy target. Splitting the two jobs removes the gradient conflict between "write the cache" and "denoise the frame". Smaller writers work better: a 75M writer beats 300M on FVD, PSNR, and CLIP.

**Decoupled Muon.** Muon normalizes gradients. Decoupled Muon normalizes the clean-context and noisy-target gradients separately. It reaches FVD 177 against 190 for AdamW.

### Distillation without a bidirectional score model

Causal Score Distillation (CSD) uses the native causal teacher as its own score model. That teacher is aligned with the student by construction, so there is no adaptation gap. Prior methods use a bidirectional teacher that sees future frames the student cannot see. CSD at 8 NFE beats Self Forcing and CMD on FVD, CLIP, and image quality.

### Why native AR helps beyond speed

A camera-orbit case study shows the native model interpolates from unseen start views and extrapolates over four orbits better than the bidirectional model. The proposed reason: teacher forcing splits each video into step-wise transitions, so the model learns reusable transitions instead of memorizing whole clips. `[TENTATIVE]` — one paper, one case study.

### The numbers

The 2B model reaches VBench total 84.70, above Wan2.1-1.3B at 83.37 and MAGI-1-4.5B at 78.88. The 0.6B 4-step model reaches 44.07 FPS and 0.04 s per clip on one H200, with total 83.14. That throughput matches CMD at a much smaller model.

### Relation to the latency question

This bears on @concepts/interactive-latency-autoregressive-video.md, but only partly. It raises the ceiling on DiT throughput. It does not touch VAE decode or KV-cache write, which the FastFrames analysis shows take over half of frame latency. A 44 FPS model still waits on its decoder. So this is a training-side lever that makes the sampler cheap, not a full latency fix.

It also changes the distillation story in @concepts/one-step-autoregressive-video-distillation.md and @concepts/context-matched-video-distillation.md. The teacher can be causal from the start.

### Limits

- The VBench sample is 100 prompts.
- The largest model is 2B; no production-scale weights exist.
- The project page publishes no code or weights.
- Gains are measured on one GPU class (H200).

## Snippets

> "Most existing video generation models still start from bidirectional pretraining, where the model jointly denoises all video frames overlooking the causal structure of video data." [Source: arxiv-2612.04334 p.2]

> "We present the first complete native autoregressive video pipeline from pretraining to few-step distillation." [Source: arxiv-2612.04334 p.1]
