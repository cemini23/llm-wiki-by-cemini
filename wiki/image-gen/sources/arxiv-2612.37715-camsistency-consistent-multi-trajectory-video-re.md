---
title: "Camsistency: Consistent Multi-Trajectory Video Re-Rendering via Training-Free Attention Routing (arXiv 2612.37715)"
type: source
related:
  - concepts/camera-controlled-video-generation.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Camsistency: Consistent Multi-Trajectory Video Re-Rendering via Training-Free Attention Routing |
| Authors | Gal Fiebelman, Ishay Be'ery, Ianir Ideses, Sagie Benaim |
| Affiliation | Amazon Prime Video; The Hebrew University of Jerusalem |
| Type | Preprint, arXiv 2612.37715v1 [cs.CV] |
| arXiv | 2612.37715, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf` |
| URL | https://arxiv.org/abs/2612.37715 |
| Pages | 20 |
| Read status | read |

## Narrative

Camsistency re-renders one monocular video along several camera trajectories and makes the views agree in regions the input video never saw. It is training-free and works on a frozen camera-controlled video diffusion model. It adds no depth or geometry estimator to the backbone. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.1]

**Method.** The method reads the model's own attention. Observed tokens attend strongly to the input video; unobserved tokens attend less. A grounding gate identifies the unobserved tokens of each new view. Cross-view attention routing then takes the attention outputs of those tokens from a previously generated donor view. Observed regions keep following the input video. Each new view uses the closest earlier view as its donor. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.1] [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.6]

### Key numbers (two views, co-revealed regions)

| Backbone | Matched-pixel ratio before | After | Gain |
|---|---|---|---|
| ReCamMaster | 0.234 | 0.646 | 2.8x |
| Vista4D | 0.316 | 0.532 | 1.7x |
| Vista4D-Expand | 0.494 | 0.572 | 1.16x |

On AnyView-Bench, matched-pixel ratio rises from 0.474 to 0.689 with two views, and from 0.526 to 0.683 with four views. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.7] With four views on ReCamMaster, the co-revealed ratio rises from 0.236 to 0.584. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.7] Held-out PSNR of 4D reconstruction in unobserved regions improves by 4.2 dB, from 18.71 to 22.94. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.8]

### Ablations

The gate matters: a random gate reaches 0.492 co-revealed matched ratio against 0.634 for the grounding gate. Routing all tokens gives higher consistency but changes observed regions; the gate keeps observed-region PSNR near the unmodified model. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.8]

### Why it matters

This is a plug-and-play alignment layer for any camera-controlled model that conditions through joint self-attention. It needs no paired multi-view video data and no monocular depth. [TENTATIVE — all numbers are author-reported evaluations on three backbones]

### Limits

- The method inherits the limits of its backbone. [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.8]
- It requires the backbone's joint self-attention and a frame where the target camera coincides with the input camera.
- The parallel branch doubles denoising time for each view after the first.

## Snippets

> "by 2.8× in the co-revealed regions (from 0.234 to 0.646)." [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.6]

> "by 4.2 dB (from 18.71 to 22.94), indicating that the consistency gained in these regions transfers to the reconstruction." [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.8]

> "Second, it relies on the joint self-attention of the backbone, and its gate requires a frame in which the target camera coincides with the input camera." [Source: arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.pdf p.8]
