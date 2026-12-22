---
title: Representation-space video generation (world states before pixels)
type: concept
tags: [concept, video-generation, representation-space, flow-matching, world-model, V-JEPA]
keywords: [WorldFlow, V-JEPA 2.1, representation space, Riemannian flow matching, hyperspherical, world state, VAE latent space, LTX-2.3]
related:
  - sources/arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.md
  - concepts/vae-latent-space-downstream-diffusion.md
maturity: draft
created: 2026-12-22
updated: 2026-12-22
---

## Raw Concept

Question this page answers: should video generation model VAE latents, or the native representations of a video foundation model? The evidence base is WorldFlow (NTU; KlingAI Research; HKU), arXiv:2612.35523 — @sources/arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.md.

## Narrative

Latent video diffusion works in VAE space. The VAE objective favors pixel reconstruction, so its latents track color and texture more than scene structure. V-JEPA 2.1 representations do the opposite: they cluster patches by object across frames, but discard fine pixel detail. WorldFlow uses both spaces and splits the work. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.5]

Stage one is a text-conditioned flow model in native V-JEPA 2.1 space. It generates a latent world state. Stage two is a conditional flow model in LTX VAE space. It renders the state into RGB video, using the state and a render prompt. Both stages start from LTX-2.3 (22B). [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.1]

The paper reports one key geometry result. The representation tokens lie on a hypersphere. Standard Euclidean flow matching with v-prediction converges poorly at this high dimension. Riemannian flow matching with v-prediction gives the lowest FVD at every evaluated checkpoint. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.3]

Numbers at 100k steps: FVD 83.57 against 99.37 for LTX-2.3 and 103.25 for the matched continued-training baseline. VBench full totals: 84.58 total and 83.00 semantic, the best semantic score among the compared open-source models. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.11]

The state carries more than appearance. Adapted renderers decode it to depth, optical flow, segmentation, DensePose, and skeleton. Re-rendering with a new prompt edits appearance without training: DINO similarity stays at 0.98 without a prompt but falls to 0.36 without the state. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.14]

The main cost is about 3x the sampling cost of the single-stage baseline. [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.10]

Where it sits: this is a direct extension of @concepts/vae-latent-space-downstream-diffusion.md. That page asks what makes a good latent codec. This page asks whether to generate in a VFM representation instead.

## Snippets

> "The full pipeline requires about 3× the sampling cost of the single-stage baseline, as stage two concatenates state tokens and doubles the self-attention sequence length." [Source: arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.pdf p.10]
