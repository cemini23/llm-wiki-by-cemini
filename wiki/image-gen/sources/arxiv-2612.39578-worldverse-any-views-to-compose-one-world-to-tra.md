---
title: "WorldVerse: Any Views To Compose, One World To Traverse (arXiv 2612.39578)"
type: source
related:
  - concepts/multi-view-3d-consistent-world-models.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | WorldVerse: Any Views To Compose, One World To Traverse |
| Authors | Yuxue Yang, Chenjie Cao, Yisu Zhang, Xuhui Zuo, Yuyang Yin, Junta Wu, Lue Fan, Chunchao Guo, Tengfei Wang, Zhaoxiang Zhang |
| Affiliation | University of Chinese Academy of Sciences; Institute of Automation, Chinese Academy of Sciences; Tencent Hunyuan |
| Type | Preprint, arXiv 2612.39578v1 [cs.CV] |
| arXiv | 2612.39578, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf` |
| URL | https://arxiv.org/abs/2612.39578 |
| Pages | 20 |
| Read status | read |

## Narrative

WorldVerse is a video-diffusion world model that unifies camera control, arbitrary view layout, and cross-view consistency. It accepts discrete views, continuous trajectories, or a mix, and generates them in one pass. It also supports revisits to previously observed or generated locations. [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.1] [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.2]

### Three designs

1. **Frame-wise latents with bidirectional joint attention.** The video VAE drops temporal compression, so each view is an independent latent. Clean reference and noisy target latents interact through bidirectional joint attention. This decouples views from ordered clips.
2. **RankRoPE.** Rank-based rotary positional encoding replaces frame indices with 3D camera-pose ranks. Neighboring poses get small relative phase offsets, view order becomes permutation-invariant, and revisits keep spatial memory.
3. **Unified 3D rendering guidance.** The model injects point-cloud or 3D Gaussian Splatting priors alongside Plücker rays. It trains with camera-only input as well, so it keeps generative priors across unobserved and corrupted regions.

A windowed autoregressive 4-step variant, WorldVerse-AR, handles streaming exploration. [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.1] [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.13]

### Key numbers

| Benchmark | WorldVerse result |
|---|---|
| Orbia (720 cases) | Overall 77.41; second overall, first among open-source models (2.17 ahead of WorldCrafter 75.24) |
| WorldExam Scene Revisit | PSNR 26.69 dB (+4.97 over NeoVerse 21.72), SSIM 0.819, LPIPS 0.086, score 94.88 |
| DL3DV sparse-view NVS | PSNR 18.52, SSIM 0.558, LPIPS 0.344 |
| Mip-NeRF 360 sparse-view NVS | PSNR 17.04, SSIM 0.346, LPIPS 0.472 |

Sources: [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.8] [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.8] [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.8] WorldVerse exceeds the strongest baseline by 2.69 dB on three-view DL3DV. [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.10] With 3D priors, camera-only PSNR is 17.14 versus 18.18 with optimized 3DGS and 18.49 with SplatAnything. [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.10]

### Why it matters

This addresses the split between view-based models and trajectory-based models. It provides a single model for sparse views, trajectories, and revisits, with pose-ranked attention and optional 3D priors. Inference is not real time: 80 frames take 35.3 s on eight H20 GPUs after optimization. [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.13] [TENTATIVE — author-reported numbers]

### Limits

- It targets static 3D scenes and does not model dynamic object motion or physical interactions. [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.13]
- Severe camera-pose errors from upstream 3D reconstruction can degrade target alignment.
- Dropping temporal VAE compression multiplies latent tokens; 80 frames need 35.3 s on eight H20 GPUs.

## Snippets

> "First, it targets static 3D scenes without modeling dynamic object motion or physical interactions." [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.13]

> "WorldVerse ranks second overall (77.41) and first among open-source models, 2.17 points ahead of WorldCrafter [30]." [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.8]

> "With these optimizations, generating 80 frames takes 231.4 s on one H20 GPU and 35.3 s on eight H20 GPUs." [Source: arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.pdf p.13]
