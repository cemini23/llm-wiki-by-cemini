---
title: "NAR — native autoregressive few-step video diffusion (arXiv:2612.04334)"
type: source
tags: [paper, video-generation, autoregressive, distillation, few-step, training]
keywords: [NAR, native autoregressive, Causal Score Distillation, CSD, Decoupled Muon, KV writer, teacher forcing, VBench, FVD, Wan-DiT]
related:
  - concepts/native-autoregressive-video-pretraining.md
  - entities/models/nar-video.md
  - concepts/interactive-latency-autoregressive-video.md
  - concepts/one-step-autoregressive-video-distillation.md
  - concepts/context-matched-video-distillation.md
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Native Autoregressive Few-step Video Diffusion Model |
| Authors | Haoyu Wu, Weiyang Jin, Sijin Chen, Jun-hao Zhuang, Yaowei Li, Zihan Su, Songchun Zhang, Yuming Li, Zeyue Xue, Xihui Liu |
| Affiliation | HKU MMLab; Joy Future Academy, JD |
| Type | arXiv:2612.04334v1 [cs.CV], 2 Dec 2026, 24 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.04334-native-autoregressive-few-step-video-diffusion-m.pdf` |
| URL | https://arxiv.org/abs/2612.04334 · https://native-ar-video.github.io |
| Retrieved | 2026-12-06 |
| Read status | read (abstract, method, tables 1–5) |

## Narrative

**Question.** Most autoregressive video models start from a bidirectional pretrained model. That path needs extra stages — teacher forcing, ODE initialization, distribution matching — to bridge the gap between bidirectional and causal training. Each stage degrades the model. Can an AR video model train from scratch instead?

**Answer.** Yes. The paper presents the first complete native autoregressive (NAR) pipeline from pretraining to few-step distillation, with two changes:

1. **Multi-step AR pretraining** with an independent KV-cache writer and a **Decoupled Muon** optimizer. The KV writer encodes clean context frames; a separate network encodes the noisy target. Decoupling resolves the gradient conflict between cache commitment and denoising. Muon normalizes the clean-context and noisy-target gradients separately.
2. **Causal Score Distillation (CSD)**, which removes the bidirectional score model. The teacher is the native causal model itself, so it is structurally aligned with the student.

[Source: arxiv-2612.04334 p.1–2]

**Evidence for native AR.** In a camera-orbit case study, AR training interpolates from unseen start views and extrapolates over four orbits better than the bidirectional model. Teacher forcing decomposes each video into step-wise transitions, so the model learns reusable transitions instead of memorizing clip trajectories. [Source: arxiv-2612.04334 p.1–2]

**Numbers.**

- UCF-101 image-to-video, 300M Wan-DiT backbone: NAR beats the bidirectional model by **21.5%** in FVD and bidirectional-teacher-forcing training by **24.2%**.
- CSD at 8 NFE against Self Forcing and CMD: lower FVD and higher CLIP and IQ than both.
- VBench text-to-video, 100 prompts, single H200:

| Model | Total ↑ | Quality ↑ | Semantic ↑ | Dynamic ↑ | FPS ↑ | Latency ↓ |
|-------|---------|-----------|------------|-----------|-------|-----------|
| NAR-2B-Multistep | **84.70** | 85.47 | 81.61 | 86 | 1.33 | 2.71 s |
| NAR-0.6B-Multistep | 84.33 | 85.25 | 80.65 | 88 | 1.40 | 2.80 s |
| NAR-0.6B-4step | 83.14 | 85.17 | 75.01 | 73 | **44.07** | **0.04 s** |

The 2B model beats Wan2.1-1.3B (83.37) and MAGI-1-4.5B (78.88) and is comparable to Causal Forcing (84.04). It does this with fewer parameters and less training data. [Source: arxiv-2612.04334 p.8, Table 1]

**Ablations.** A 75M KV writer beats 300M on FVD, PSNR, and CLIP. Halving the per-frame KV size barely changes quality. Decoupled Muon reaches FVD 177 against 190 for AdamW. Clean per-frame context beats noisy context. [Source: arxiv-2612.04334 p.9, Tables 3–5]

**Limits.** The VBench result uses 100 prompts, a small sample. Scale stops at 0.6B and 2B. The site publishes a project page, not weights or code. `[TENTATIVE]` for any production use.

### Workspace relevance

This bears directly on the latency question at @concepts/interactive-latency-autoregressive-video.md. The 0.6B 4-step model reaches 44 FPS at 0.04 s per clip on one H200, which is the same throughput class as CMD. The lever is training-side: it removes the multi-stage adaptation that other few-step AR methods need. It does not change VAE decode or KV-cache write cost, which the FastFrames analysis shows dominate frame latency. See @concepts/native-autoregressive-video-pretraining.md and @entities/models/nar-video.md.

## Snippets

> "Video is a causal visual representation for temporal evolution, yet the common practice of training autoregressive video generators starts from a bidirectional pretrained model, requiring an additional ODE-init stage to bridge the gap." [Source: arxiv-2612.04334 p.1]

> "Causal Score Distillation (CSD) removes the need for a bidirectional score model in few-step distillation." [Source: arxiv-2612.04334 p.1]
