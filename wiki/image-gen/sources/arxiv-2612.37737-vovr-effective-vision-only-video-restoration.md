---
title: "VOVR: Effective Vision-Only Video Restoration (arXiv 2612.37737)"
type: source
related:
  - concepts/vision-only-video-restoration.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | VOVR: Effective Vision-Only Video Restoration |
| Authors | Yujing Sun, Rongyuan Wu, Lingchen Sun, Shuaizheng Liu, Zhengqiang Zhang, Lei Zhang |
| Affiliation | The Hong Kong Polytechnic University; OPPO Research Institute |
| Type | Preprint, arXiv 2612.37737v1 [cs.CV] |
| arXiv | 2612.37737, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf` |
| URL | https://arxiv.org/abs/2612.37737 |
| Pages | 18 |
| Read status | read |

## Narrative

VOVR is a native vision-only video restoration model. It trains a generative video super-resolution/restoration model purely on visual data, with no text-to-image or text-to-video diffusion backbone. The paper argues that T2I-based restorers are temporally inconsistent and T2V-based restorers lose fine spatial detail, because both inherit synthesis-oriented priors. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.1] [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.2]

### Architecture

Two parts:

- **Bidirectional video autoencoder (BiAE).** It uses past and future frames to capture temporal context, which reduces latent ambiguity and improves fine-detail reconstruction.
- **Restoration-oriented DiT.** It is conditioned on visual features from a pretrained DINOv2 encoder and on optical flow from Unimatch, both extracted from the low-quality video. The flow supplies explicit motion; the visual features anchor generation to the observed content.

The model is trained on 90M images and 3M video clips with a progressive image-to-video, low-to-high-resolution schedule, then distilled to one-step inference. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.2] [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.5]

### Key numbers

- VOVR ranks first on FastVQA across all evaluated datasets, first on MUSIQ across all four datasets (UDM10, SPMCS, RealVSR, VideoLQ), and achieves the best DOVER on UDM10 and VideoLQ. It leads on A-FINE on all three paired benchmarks. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.7] [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.8]
- Controlled comparison with the same Wan2.1 DiT architecture: the vision-only, randomly initialized DiT raises RealVSR PSNR from 19.06 to 20.29 dB, SSIM from 0.548 to 0.587, LPIPS from 0.290 to 0.254, and DOVER from 37.37 to 39.90. VideoLQ DOVER rises from 36.16 to 36.64. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.7]
- User study: VOVR receives 68 of 120 votes (56.7%) against 13 of 120 (10.8%) for the strongest competitor. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.8]
- Ablations: replacing the bidirectional AE with a causal AE lowers DOVER from 38.25 to 32.72; removing the semantic condition lowers DOVER from 38.25 to 33.88; removing motion tokens raises warping error from 4.4 to 4.8. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.9]

### Why it matters

This is an alternative to adapting text-driven generators for restoration. It shows that restoration-specific priors can be learned from paired LQ/HQ video alone. It belongs with video super-resolution and restoration work. [TENTATIVE — all numbers are author-reported benchmarks]

### Limits

- Optical flow from heavily degraded low-quality video can be inaccurate and propagate errors.
- The autoencoder's spatial and temporal compression can lose fine structures such as small text. Pixel-space diffusion is suggested as a future direction. [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.9]

## Snippets

> "VOVR, a native Vision-Only Video Restoration model." [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.1]

> "On RealVSR, it achieves a lower warping error than all T2I-based methods, alongside the best MUSIQ and MANIQA scores." [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.8]

> "Replacing the bidirectional AE with a causal one clearly degrades all quality metrics (e.g., DOVER 38.25→32.72) with comparable E*_warp." [Source: arxiv-2612.37737-vovr-effective-vision-only-video-restoration.pdf p.9]
