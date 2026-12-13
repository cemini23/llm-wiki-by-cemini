---
title: "VITRO: extracting objects sealed in refractive containers (arXiv:2612.17345)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
read_status: read
maturity: draft
updated: 2026-12-13
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | VITRO: Extracting Objects Sealed in Refractive Containers with Gaussian Ray Tracing |
| **Authors** | Li-Zhong Szu-Tu, Ting-Lin Wu, Chia-Jui Chang, He Syu, Yi-Ruei Liu, Wei-Lun Chao, Yu-Lun Liu (NYCU; Boston University) |
| **Type** | arXiv:2612.17345v1 [cs.CV], 10 Dec 2026 |
| **Location** | `research to be indexed/image-gen/arxiv-2612.17345-vitro-extracting-objects-sealed-in-refractive-co.pdf` |
| **URL** | https://arxiv.org/abs/2612.17345 |
| **Retrieved** | 2026-12-13 |
| **Read status** | read (abstract + introduction) |

## Narrative

VITRO reconstructs an object that is sealed inside glass, resin or preserving fluid. Input is a set of photographs taken through the container. Output is the object alone, rendered from any viewpoint in real time.

This is inverse rendering and 3D reconstruction. It is not image or video generation.

The method follows each camera ray through the closed container. It splits the ray at the surface into straight segments using Snell's law, the Fresnel equations and total internal reflection. It treats the liquid as a medium inside the container. Container, medium and object stay separate. Turning off refraction and the medium leaves the object alone.

Two priors suppress haze from poorly observed directions:

- **Refracted Visual Hull (RVH)** marks empty space during training.
- **Ref-IDU** repairs object-only renders with a diffusion model guided by the distorted photographs.

Reported results: 394 FPS for the extracted object, over 4,000× faster than the implicit baseline ReNeuS. Chamfer distance 1.96 mm against 3.86 mm for the best implicit, Gaussian or coding-agent baseline on seven objects with pseudo ground truth. On real specimens the priors reduce haze magnitude by about two-thirds. `[TENTATIVE]` These are author-reported numbers from one paper.

### Why it matters here

The useful idea for this wiki is narrow: a diffusion model as a repair prior inside a non-generative reconstruction pipeline. The rest is capture technology for museums and specimen archives. It does not produce synthetic media, does not generate novel content, and does not train a generator.

## Snippets

> "VITRO halves the Chamfer distance of the best implicit, Gaussian, or coding-agent baseline (1.96 vs. 3.86 mm)." [Source: arxiv-2612.17345-vitro-extracting-objects-sealed-in-refractive-co.pdf p.1]

> "Because the container, the medium, and the object stay separate, turning off refraction and the medium leaves the object alone, which renders with straight rays at 394 FPS." [Source: arxiv-2612.17345-vitro-extracting-objects-sealed-in-refractive-co.pdf p.2]

## Dead Ends

**No honest link to image generation.** VITRO is a reconstruction and novel-view rendering method. It is filed here only because the SEO and image inboxes share an arXiv feed. The diffusion component is a training-time repair prior, not a generator. Track it under 3D capture, not under generation.
