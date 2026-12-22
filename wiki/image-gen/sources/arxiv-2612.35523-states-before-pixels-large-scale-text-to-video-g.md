---
title: "States Before Pixels: Large-scale Text-to-Video Generation in Representation Space (arXiv:2612.35523)"
type: source
related:
  - concepts/representation-space-video-generation.md
  - concepts/vae-latent-space-downstream-diffusion.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | States Before Pixels: Large-scale Text-to-Video Generation in Representation Space |
| Authors | Tianxing Wu*, Yuanzheng Ci, Kaixin Ding, Xin Tao (project lead), Pengfei Wan, Ziwei Liu (corresponding) |
| Affiliation | Nanyang Technological University; KlingAI Research; The University of Hong Kong |
| Type | Preprint, arXiv 2612.35523v1 [cs.CV] |
| arXiv | 2612.35523, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf` |
| URL | https://arxiv.org/abs/2612.35523 |
| Pages | 29 |
| Read status | read |

## Narrative

WorldFlow is a two-stage text-to-video generator. Stage one runs a text-conditioned flow model in the **native V-JEPA 2.1 representation space** and generates a latent world state. Stage two runs a conditional flow model in **LTX VAE space** and renders that state into RGB video, using the state and the text prompt as conditions. Both stages start from LTX-2.3 (22B). [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.1] [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.10]

### Why two spaces

The feature-similarity study says V-JEPA 2.1 clusters patches by object across frames, while LTX VAE latents follow color, texture, and local detail. A compressed V-JEPA latent moves toward the VAE pattern and loses object-level structure. So the paper models states natively, without extra compression. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.5]

The tokens lie on a hyperspherical manifold. Standard Euclidean flow matching with v-prediction converges poorly at this dimension. Riemannian flow matching on the manifold with v-prediction gives the lowest FVD at every evaluated checkpoint. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.3] [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.11]

### Key numbers

Setup: 768x448, 5 s, 24 FPS; internal million-scale corpus; 2,048 held-out validation videos; 30 Euler steps in both stages. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.10]

Table 1 (100k-step state generator): [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.11]

| Method | FVD | Subj. consist. | Backgr. consist. | Spatial rel. | Color |
|---|---|---|---|---|---|
| LTX-2.3 | 99.37 | 90.13 | 93.45 | 81.69 | 80.33 |
| LTX-2.3 + CT | 103.25 | 90.76 | 94.90 | 84.03 | 83.50 |
| WorldFlow (100k) | 83.57 | 92.10 | 94.94 | 85.66 | 84.41 |

Table 2 full VBench comparison: WorldFlow total 84.58, quality 84.97, semantic 83.00. The paper reports the best semantic score among the compared open-source models and comparable quality. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.11]

The condition ablation (Table 5, DINO similarity to the reference) shows the state sets the scene: no prompt 0.98, edited prompt 0.92, resampled state 0.76, no state 0.36, neither 0.07. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.14] Noise augmentation during renderer training lowers generated-state FVD from 85.36 to 83.57, while encoded-state FVD rises from 14.59 to 15.12. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.13]

The same generated state can decode to depth, optical flow, segmentation, DensePose, and skeleton with lightweight adapted renderers. Changing only the render prompt edits appearance without training. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.13]

### Domain fit and limits

**Domain fit: strong.** This is core text-to-video generation and a direct test of the VAE-latent versus VFM-representation choice. The main limit is cost: the full pipeline uses about 3x the sampling cost of the single-stage baseline, because stage two concatenates state tokens and doubles the self-attention sequence length. The authors call this the main limitation. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.10] All numbers are author-reported.

## Snippets

> "Our approach, WorldFlow, separates world-state modeling from visual rendering: a text-conditioned flow model first generates latent world states directly in native V-JEPA space, and a second-stage flow model then renders these states into high-quality videos in VAE space." [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.1]

> "The full pipeline requires about 3× the sampling cost of the single-stage baseline, as stage two concatenates state tokens and doubles the self-attention sequence length." [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.10]

> "Notably, dropping the prompt leaves similarity at 0.98, while dropping the state drives it to 0.36: this suggests that the results are predominantly determined by ŝ." [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.14]
