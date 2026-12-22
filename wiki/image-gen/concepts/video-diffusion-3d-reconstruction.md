---
title: Video diffusion priors for feed-forward 3D reconstruction (GENMAP)
type: concept
related:
  - sources/arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.md
  - sources/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.md
  - concepts/static-template-4d-avatar-generation.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: which pretrained backbone scales best for feed-forward sparse-view 3D reconstruction — a DINO-style self-distilled image encoder, or a video diffusion transformer? The evidence base is GENMAP (CMU), arXiv:2612.22925 — @sources/arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.md.

## Narrative

Feed-forward reconstruction models such as VGGT, MapAnything, and Depth Anything 3 start from DINO-style image encoders. GENMAP replaces the backbone with a pretrained video diffusion transformer and decodes geometry (pointmap, depth), camera poses, intrinsics, and metric scale from sparse, unposed images in one forward pass. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.1]

**Why video generative pretraining.** Video generation is scalable self-supervision across viewpoint, appearance, and motion without 3D annotation. Video backbones now exceed ten billion parameters. GENMAP shows that, under the same post-training data (ScanNet++ v2), supervision, and schedule, video diffusion backbones from 1.3B to 14B improve much faster with size than DINO-initialized MapAnything models from 0.3B to 6.7B. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.1]

**Architecture change.** GENMAP does not reuse the pretrained video VAE encoder/decoder. It trains custom geometry decoders that predict one output per input pixel with no temporal subsampling. The paper says this choice matters for depth and pointmap accuracy. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.2]

**Results.** On the MapAnything benchmark (ETH3D, ScanNet++ v2, TartanAirV2-WB), the 14B model reduces pointmap relative error by 33% (two-view) and 30% (four-view) versus MapAnything (Apache), using about 16x fewer training images and 10x fewer multi-view samples. It beats VGGT-Omega and the 13-dataset MapAnything on average pointmap accuracy. The largest gains are on datasets seen in training; on excluded ETH3D, VGGT-Omega remains strongest. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.5]

**Where this belongs.** This is an inventory item in the 3D-consistency / world-model cluster, not a generation method. The open question is whether the same scaling trend holds for video generators applied to dynamic scenes. [OPEN QUESTION 2026-12-22]

**Related use of video diffusion priors.** GenDynA (arXiv:2612.35497) uses video diffusion models as a data generator, not as a reconstruction backbone. It tracks 4D avatar geometry from generated multi-view videos — @concepts/static-template-4d-avatar-generation.md.

## Snippets

> "We show that video diffusion models offer a stronger foundation for scaling 3D reconstruction, delivering greater gains in geometric accuracy as pretrained model capacity increases." [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.1]
