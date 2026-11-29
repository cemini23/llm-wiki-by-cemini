---
title: Pixel-space video diffusion without a latent bottleneck
type: concept
maturity: draft
related:
  - sources/arxiv-jvt-pixel-space-video-diffusion-2611.18549.md
  - concepts/pixel-space-image-matting.md
  - sources/arxiv-2611-34929-pixelmatte-pixel-space-image-matting.md
  - concepts/streaming-vae-causal-window-attention.md
  - sources/arxiv-2611-34912-livevae-streaming-video-vae.md
updated: 2026-11-29
---

## Raw Concept

Question this page answers: does video diffusion still need a pretrained autoencoder and a U-Net?

From JVT (arXiv 2611.18549).

## Narrative

The default stack is latent diffusion: encode video into a learned latent, denoise there, decode. The cost is a fixed lossy bottleneck and a second model to train and ship.

JVT operates directly on high-dimensional pixels with a large-patch DiT-style transformer, without an autoencoder, auxiliary detailers, cascaded refinement, or U-Net skips. The paper's work is finding a patch-embedding and normalisation combination that makes this efficient enough to be competitive with latent baselines on class-conditioned and unconditional generation.

The structural payoff is joint modality generation. Because everything is in pixel space, camera-conditioned RGB and disparity can be produced together. That improves camera following over RGB-only baselines and yields explicit geometry at inference without a separate reconstruction stage.

Why it matters for a pipeline: removing the autoencoder removes a whole failure class (reconstruction artefacts) and a whole model from the dependency graph. The open cost is compute at high resolution, which the paper addresses by design rather than by scaling.

[TENTATIVE] One preprint's abstract. The ablations and the actual compute numbers were not read.

### Two 2026-11 siblings

The "drop the VAE" argument now has an image-side case and a counter-case.

PixelMatte (@concepts/pixel-space-image-matting.md) applies the same reasoning to image matting. Alpha is high-frequency; a latent codec compresses it away. A pixel-space transformer predicts alpha directly and cuts SAD by 30–44% on real-image matting benchmarks.

The counter-case is LiveVAE (@concepts/streaming-vae-causal-window-attention.md). It shows a pretrained VAE does not need global context — its effective receptive field is local — so a streaming VAE on causal window attention is a drop-in replacement at 3–6× speed. The lesson is not "always drop the VAE". It is "audit the VAE's cost and locality before you decide".

## Snippets

> "The pixel-space formulation of JVT also naturally supports joint generation of pixel-aligned modalities."
