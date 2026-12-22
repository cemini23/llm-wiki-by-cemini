---
title: "GenDynA: Generating 4D Surface Dynamics for Static Avatars from Video Diffusion Priors (arXiv:2612.35497)"
type: source
related:
  - concepts/static-template-4d-avatar-generation.md
  - concepts/video-diffusion-3d-reconstruction.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | GenDynA: Generating 4D Surface Dynamics for Static Avatars from Video Diffusion Priors |
| Authors | Heming Zhu*, Jianchun Chen* (equal contribution), Daoye Wang, Xu Chen, Alexandros Lattas, Paulo Gotardo, Thabo Beeler, Christian Theobalt, Marc Habermann |
| Affiliation | Max Planck Institute for Informatics, Saarland Informatics Campus; Google, Switzerland; Google, UK; Saarbrücken Research Center for Visual Computing, Interaction and Artificial Intelligence |
| Type | Preprint, arXiv 2612.35497v1 [cs.CV] |
| arXiv | 2612.35497, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf` |
| URL | https://arxiv.org/abs/2612.35497 |
| Pages | 17 |
| Read status | read |

## Narrative

GenDynA creates a photorealistic, animatable 3D human avatar from one static textured template reconstructed from rest-pose images. It needs no subject-specific multi-view studio capture and no extra performance capture. The idea is to treat video diffusion models as a surrogate for performance capture: the generated multi-view videos supply the 4D training data. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.1]

### Pipeline

1. **Two-stage video generation.** A motion-driven image animation model (MiniMax H3) first animates rest-pose renderings from a few sparse viewpoints, so identity stays stable across clips. Then a view-interpolation video diffusion model (4DAnyone) generates dense, pose- and view-synchronized multi-view videos. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.2]
2. **Consistent 4D tracking.** The generated videos are not perfectly 3D-consistent. The method registers the shared template mesh to the generated performances with correspondence-guided coarse alignment and normal-based surface refinement. This recovers spatially and temporally coherent 4D surfaces. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.1]
3. **Dynamic avatar + neural deferred renderer.** The avatar learns dense per-texel deformations plus a dynamic normal map. A neural deferred renderer maps rasterized albedo and normals to RGB. Each generated frame is treated as an independent monocular observation, which avoids ghosting from imperfect multi-view alignment. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.2] No video generation runs at inference time.

### Key numbers

Novel-pose synthesis on calibrated multi-view studio data, averaged over four subjects (Table 1): [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.7]

| Method | PSNR | SSIM | LPIPS | FVD |
|---|---|---|---|---|
| LHM++ | 24.19 | 0.9399 | 0.0626 | 81.2 |
| DynaAvatar | 25.55 | 0.9421 | 0.0733 | 118.0 |
| PERSONA | 24.90 | 0.9410 | 0.0809 | 109.2 |
| ExAvatar | 26.50 | 0.9437 | 0.0705 | 71.5 |
| GenDynA | 26.55 | 0.9436 | 0.0502 | 18.1 |

The ablation on avatar representation (Table 2) reports GenDynA at 28.35 PSNR, 0.922 SSIM, 0.084 LPIPS, 14.0 FVD. The same table reports MiniMax H3 + tracking at 28.16 / 0.918 / 0.109 / 15.7, and 4DAnyone without tracking at 26.45 / 0.915 / 0.147 / 40.5. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.8]

### Domain fit and limits

**Domain fit: moderate and peripheral.** The paper is an avatar / 4D generation method, not a new image generator. Its domain weight comes from two parts: video diffusion models as a data generator, and neural rendering of the resulting 4D surface. It belongs in the image-gen human-animation and 3D-consistency cluster. All numbers are author-reported; no independent replication is present.

Limits stated by the authors: the finite generated training data limits robustness on out-of-distribution poses; the fixed template mesh cannot represent clothing topology changes; and the learned appearance cannot be relit under novel illumination. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.15]

## Snippets

> "We present GenDynA, which learns a dynamic and animatable avatar from a static textured template reconstructed from rest-pose images, without additional subject-specific performance capture." [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.1]

> "our method achieves the highest PSNR and outperforms all baselines by a large margin on the perceptual metrics LPIPS and FVD." [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.7]

> "The current method has three major limitations: the finite generated training data limits the robustness under out-of-distribution poses, the fixed template mesh cannot represent topological changes of the clothing, and the learned appearance cannot be relit under novel illumination." [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.15]
