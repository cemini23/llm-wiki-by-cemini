---
title: "AMoMo: The Future as a Query for World Motion Models (arXiv:2612.29449)"
type: source
related:
  - concepts/latent-action-learning-video-dit.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | AMoMo: The Future as a Query for World Motion Models |
| Authors | Xiaoqian Liang, Hongyuan Chen, Yongshan Zhu, Binbin Huang, Anpei Chen |
| Affiliation | Westlake University; The University of Hong Kong |
| Type | Preprint, arXiv 2612.29449v1 [cs.CV] |
| arXiv | 2612.29449, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf` |
| URL | https://arxiv.org/abs/2612.29449 |
| Pages | 18 |
| Read status | read |

## Narrative

AMoMo is a world motion model. From one RGB image and a language instruction it predicts a contact point and the subsequent metric 3D motion of the contacted part. It uses the future as a query: one forward pass of a pretrained video diffusion transformer with noise-initialized future tokens, without generating any future image.

### Method

- In a video DiT, future tokens start as noise and attend to the observed frame to decide how to denoise. AMoMo aggregates future-to-observed attention on the observed image grid and fuses it with instruction-conditioned observed-frame features. [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.1]
- The readout is fused with observed depth; a decoder predicts a heatmap and a depth map for each affordance waypoint. Contact is the first waypoint. Camera intrinsics lift waypoints into a 3D trajectory.
- Trains the decoder and LoRA adapters jointly with heatmap, depth, and 3D losses, using trajectory supervision only; no video-generation objective. [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.2]

### Results

- Seven test sets (scanned scenes, real robot observations, simulated interactions): average displacement error 13.8 cm vs 24.7 cm for AFUN and 27.4 cm for 3D-HAMSTER. Training uses about 1/23 as many trajectory samples as 3D-HAMSTER. [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.2]
- Inference: 0.352 s per prediction, vs 3.91 s for 3D-HAMSTER and 661 s for Dream2Flow. [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.2]
- Contact and motion are learned jointly: without contact input, contact localization is harder for small parts. [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.8]

### Why it matters

This is a second route to reading a video DiT without rendering video: attention from noise future tokens to observed tokens. It shares the latent-action-learning idea (a video DiT prior as a motion representation) but here the goal is a geometric 3D trajectory and contact point, not a policy.

### Limits

- Requires metric depth; monocular depth scale errors shift the whole trajectory.
- Without contact input, small target parts are hard to localize.
- Predicts a single contact and the following motion; multi-contact tasks are future work.
- Weak fit for image generation; peripheral embodied-AI/motion paper. [TENTATIVE — author-only numbers]

## Snippets

> "We introduce AMoMo, a world motion model that uses the future as a query to predict contact and the subsequent metric 3D motion from a single RGB image and a language instruction." [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.1]

> "Across seven test sets, AMoMo lowers the average displacement error to 13.8 cm from 24.7 cm for the strongest baseline, and runs in 0.35 s per prediction." [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.1]

> "Each prediction takes 0.352 s, compared with 3.91 s for 3D-HAMSTER and 661 s for Dream2Flow." [Source: arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.pdf p.2]
