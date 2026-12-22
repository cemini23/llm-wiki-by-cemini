---
title: "GENMAP: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors (arXiv:2612.22925)"
type: source
related:
  - concepts/video-diffusion-3d-reconstruction.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | GENMAP: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors |
| Authors | Qi Wu, Tarasha Khurana, Deva Ramanan, Khiem Vuong |
| Affiliation | Carnegie Mellon University |
| Type | Preprint, arXiv 2612.22925v1 [cs.CV] |
| arXiv | 2612.22925, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf` |
| URL | https://arxiv.org/abs/2612.22925 |
| Pages | 18 |
| Read status | read |

## Narrative

GENMAP is a feed-forward multi-view 3D reconstruction model. It takes sparse, unposed images and predicts scene geometry (pointmap, depth), camera poses, intrinsics, and metric scale in one forward pass.

### The claim

Most feed-forward reconstruction models (VGGT, MapAnything, Depth Anything 3) start from DINO-style self-distilled image encoders. GENMAP instead starts from pretrained video diffusion transformers (Wan 2.1, from 1.3B to 14B parameters). With the same training data, supervision, and schedule, the video diffusion backbones improve much faster with size than DINO-initialized MapAnything models (0.3B to 6.7B). V-JEPA 2.1 is the non-generative video baseline. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.1]

A notable architecture choice: GENMAP does not reuse the pretrained video VAE encoder/decoder. It trains custom decoders that predict geometry per input pixel with no temporal subsampling.

### Results

On the MapAnything benchmark (average of ETH3D, ScanNet++ v2, TartanAirV2-WB), the 14B model reduces pointmap relative error by 33% (two-view) and 30% (four-view) versus MapAnything (Apache). It uses the same six datasets but about 16x fewer training images and 10x fewer multi-view samples. It also beats VGGT-Omega and the 13-dataset MapAnything (CC BY-NC) on average pointmap accuracy. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.5]

| Model | 2-view point rel err | 4-view point rel err |
|---|---|---|
| GENMAP (14B) | 0.091 | 0.116 |
| VGGT-Omega | 0.119 | 0.129 |
| MapAnything (Apache) | 0.135 | 0.166 |
| Depth Anything 3 | 0.191 | 0.219 |

The largest gains are on ScanNet++ v2 and TartanAirV2-WB (in training); on the excluded ETH3D, VGGT-Omega stays strongest. [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.5]

### Why it matters

This is evidence that video generative pretraining is a stronger scaling foundation for 3D reconstruction than DINO self-distillation. For this wiki it is an inventory-grade 3D vision result: there is no generation objective at inference and no prompt path. It bears on the sparse-view/3D-consistency line of world models.

### Limits

- Inference-focused comparison; no video generation.
- The advantage concentrates on datasets seen in training.
- The two-view gap is described as a sign that video generative priors help more with more observations.
- Author-only numbers. [TENTATIVE]

## Snippets

> "We show that video diffusion models offer a stronger foundation for scaling 3D reconstruction, delivering greater gains in geometric accuracy as pretrained model capacity increases." [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.1]

> "It reduces average pointmap error by over 30% relative to MapAnything (Apache) while seeing substantially fewer training images." [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.1]

> "Compared with MapAnything (Apache), which uses the same six training datasets, our model reduces pointmap relative error by 33% and 30% with two and four views" [Source: arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.pdf p.5]
