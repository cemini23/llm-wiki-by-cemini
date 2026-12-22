---
title: "EigenMark: Robust and Undetectable Image Watermarking (arXiv:2612.19030)"
type: source
related:
  - concepts/black-box-semantic-watermarking.md
  - concepts/t2i-model-ownership-verification.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | EigenMark: Robust and Undetectable Image Watermarking |
| Authors | Syamantak Kumar, Brian Jiang, Noah Golowich, Purnamrita Sarkar |
| Affiliation | Department of Computer Science and Department of Statistics, The University of Texas at Austin |
| Type | Preprint, arXiv 2612.19030v1 [cs.CR] |
| arXiv | 2612.19030, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf` |
| URL | https://arxiv.org/abs/2612.19030 |
| Pages | 50 |
| Read status | read |

## Narrative

EigenMark is a latent-space watermark for diffusion-generated images. The problem it attacks: edits such as crop-resize keep the visible content but perturb the recovered latent, so a watermark detector fails. The paper finds a stable subspace of the latent in which a pseudorandom code survives both editing and diffusion inversion.

### Method

- Builds on the PRC watermark of Gunn, Zhao and Song (GZS25): pseudorandom codewords are embedded in an orthonormal basis of the latent.
- Instead of the full latent, EigenMark learns a low-variance subspace from latent recovery errors. The recovery covariance is estimated in the Fourier basis with high-dimensional covariance estimation.
- Under a Gaussian data model, diffusion inversion attenuates perturbations along high-data-variance directions. Restricting the code to low-variance coordinates therefore gives asymptotically perfect detection, while the full-dimensional detector has no power beyond its false-positive rate.
- The construction preserves the marginal generation distribution and inherits computational undetectability under the PRC security assumptions. [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.1]

### Results

Across 16 edits, the mean detection rate improves over the full-dimensional PRC watermark from 66.6% to 95.0% on MS-COCO, and from 67.3% to 96.3% on Stable Diffusion Prompts. [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.1]

- Restricting GZS-PRC to Fourier directions alone already improves mean detection; the learned subspace adds a further gain (95.0% and 96.3%). [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.17]
- On five added spatial transformations the learned subspace reaches 99.0% mean detection on MS-COCO and 99.7% on SDP. [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.18]
- Image quality is reported as on par with the baselines; the full-dimensional embedding improves detection by less than one point. [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.19]

### Why it matters

This is the robustness half of provenance watermarking: content-preserving edits are the common evasion. The claim is theoretical plus empirical: a learned low-variance subspace is the difference between a detector that works and one that has no asymptotic power. It sits alongside the black-box selection watermark (distortion-free, needs many samples) and model-ownership verification.

### Limits

- The theory assumes an anisotropic Gaussian recovery-error model and a Gaussian data model.
- The security claims rest on the PRC assumptions and are not tested against an adaptive attacker.
- Author-only numbers on two prompt sets. [TENTATIVE]

## Snippets

> "We introduce EigenMark, a watermarking scheme that brings together ideas from cryptography, classical signal processing, diffusion theory, and high-dimensional statistics." [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.1]

> "Across 16 edits, mean detection improves over the full-dimensional PRC watermark of Gunn et al. from 66.6% to 95.0% on Microsoft Common Objects in Context (MS-COCO) and from 67.3% to 96.3% on Stable Diffusion Prompts" [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.1]

> "The learned subspace achieves near-perfect detection across the five added spatial transformations, with mean detection rates of 99.0% on MS-COCO and 99.7%" [Source: arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.pdf p.18]
