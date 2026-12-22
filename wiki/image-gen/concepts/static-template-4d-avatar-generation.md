---
title: Static-template 4D avatar generation from video diffusion priors
type: concept
tags: [concept, avatar, 4d-generation, video-diffusion, neural-rendering, human-animation]
keywords: [GenDynA, static template, video diffusion prior, 4D tracking, clothing dynamics, neural deferred renderer, texel]
related:
  - sources/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.md
  - concepts/video-diffusion-3d-reconstruction.md
maturity: draft
created: 2026-12-22
updated: 2026-12-22
---

## Raw Concept

Question this page answers: can a dynamic, animatable 4D human avatar come from one static textured template, without a subject-specific multi-view studio capture? The evidence base is GenDynA (MPI for Informatics; Google), arXiv:2612.35497 — @sources/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.md.

## Narrative

Studio-captured animatable avatars are the high-fidelity default, but the multi-view capture cost limits scale. GenDynA replaces that capture with video diffusion models. The input is a static textured template reconstructed from rest-pose images. The output is an animatable avatar with motion-dependent clothing geometry and appearance. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.1]

The pipeline runs in two parts. First, a two-stage video generator makes training data. A motion-driven image animation model (MiniMax H3) animates sparse rest-pose views to keep identity stable. A view-interpolation video diffusion model (4DAnyone) then makes dense, pose- and view-synchronized multi-view videos. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.2]

Second, the generated videos are not 3D-consistent. So template-based non-rigid registration aligns the template mesh, then refines the surface with normals. The tracked 4D performances supervise dense per-texel deformations and a dynamic normal map. A neural deferred renderer turns albedo and normal maps into RGB. Each generated frame acts as an independent monocular observation, which avoids multi-view ghosting. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.2]

GenDynA reports 26.55 PSNR, 0.0502 LPIPS, and 18.1 FVD against 71.5 FVD for ExAvatar on novel poses. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.7]

Limits: finite generated data weakens out-of-distribution poses; the fixed mesh cannot change clothing topology; and the avatar is not relightable. [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.15]

Where it sits: this is an avatar / 4D-generation item, peripheral to core image generation. It pairs with @concepts/video-diffusion-3d-reconstruction.md, which uses video diffusion backbones to reconstruct geometry. GenDynA uses video diffusion models as a data generator for geometry instead.

## Snippets

> "We present GenDynA, which learns a dynamic and animatable avatar from a static textured template reconstructed from rest-pose images, without additional subject-specific performance capture." [Source: arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.pdf p.1]
