---
title: Stein-Bregman transport (unified theory of diffusion, IMM and drifting)
type: concept
related:
  - sources/arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: are diffusion, inductive moment matching (IMM), and drifting the same transport family with different coordinates? The evidence base is Rui Wang (Microsoft), arXiv:2612.18959 — @sources/arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.md.

## Narrative

The paper places three generator families in one Stein-Bregman transport family with three coordinates: the inductive horizon gamma = (t - r)/t, the density-power exponent alpha in [0, 1], and the field evaluation law. Diffusion is the coupled corner (transport by small steps). Drifting is the opposite corner: an uncoupled alpha = 1 field at the one-step horizon. IMM sits between them with an alpha = 0 field at an intermediate horizon. [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.2]

The analysis makes four practical claims:

- **Raw-sample evaluation hides higher-order mismatches.** A hidden component whose first distinguishing moment has order k* is folded into a degree-at-most-one field. Noise injection gives exact Wasserstein gradient flows for every alpha. [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.1]
- **The exponent trades tails against bias.** alpha = 0 is the exact MMD gradient flow; alpha > 0 is in general not the gradient flow of the smoothed divergence on the student law. [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.2]
- **Restart beats naive chaining.** Squared Wasserstein error of coupled regression scales between gamma^4 and gamma^2. Restart sampling contracts f-divergences unconditionally; naive deterministic chaining can corrupt a perfect one-step generator. [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.3]
- **Encoder choice changes the mismatch order.** A frozen nonlinear encoder gives an exact pullback Wasserstein flow and can reduce the mismatch order through an aligned Hermite projection. [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.3]

The proposed method, Wiener Bregman-Stein (WBS) transport, combines a clean-endpoint objective with restart sampling. On CIFAR-10 one-step generation it reports FID 18.34 at alpha = 1 (separate-compared against 28.9 for legacy drifting), with matched 25-30% FID reductions in two four-seed confirmations. [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.1] [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.3]

**Operator read.** Theory-level reference for the one-step/few-step distillation cluster. No checkpoint and no tool. Use it to choose design pieces: restart sampling and the noise-injected field are the principled parts; naive deterministic chaining is not. The empirical scale is small (CIFAR-10, 16x16 digits), and the scope is the Gaussian kernel with separate target/student normalizations.

## Snippets

> "At α = 1, this recipe reaches FID 18.34, Inception KID 8.70 × 10−3, precision 0.526, and recall 0.433 in a separate campaign from legacy drifting" [Source: arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.pdf p.3]
