---
title: Vision-only video restoration (VOVR)
type: concept
related:
  - sources/arxiv-2612.37737-vovr-effective-vision-only-video-restoration.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: can a generative video restoration model learn its priors from visual data alone, instead of adapting a text-to-image or text-to-video diffusion backbone? The evidence base is VOVR (Hong Kong Polytechnic University; OPPO Research Institute, arXiv:2612.37737) — @sources/arxiv-2612.37737-vovr-effective-vision-only-video-restoration.md.

## Narrative

**Why the native route.** Mainstream generative VSR/VR methods adapt Stable Diffusion (T2I) or CogVideoX/Wan (T2V) backbones. T2I-based methods restore rich per-frame detail but are temporally inconsistent; T2V-based methods are smoother but lose fine spatial detail. Both inherit a synthesis-oriented prior, while restoration is a constrained task whose content and motion are already given by the low-quality input. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.1]

**Architecture.** VOVR trains from scratch on visual data. A bidirectional video autoencoder uses both past and future frames to reduce latent ambiguity. A restoration-oriented DiT is conditioned on DINOv2 visual features and Unimatch optical flow from the low-quality video. The model is trained on 90M images and 3M video clips and distilled to one-step inference. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.2]

**Results.** With a matched Wan2.1 DiT architecture, the vision-only randomized model raises RealVSR PSNR from 19.06 to 20.29 dB and DOVER from 37.37 to 39.90. VOVR ranks first on FastVQA across all datasets and first on MUSIQ across all four datasets. In a user study, it receives 56.7% of votes (68/120) against 10.8% for the strongest competitor. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.7]

**Trade-offs.** Optical flow from heavily degraded input can be inaccurate. The autoencoder's compression can lose small structures such as text. The paper suggests pixel-space diffusion as a next step. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.9]

## Snippets

> "VOVR, a native Vision-Only Video Restoration model." [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.1]

> "Replacing the bidirectional AE with a causal one clearly degrades all quality metrics (e.g., DOVER 38.25→32.72)." [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.9]
