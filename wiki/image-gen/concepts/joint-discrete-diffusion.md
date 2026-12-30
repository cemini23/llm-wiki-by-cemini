---
title: Joint discrete diffusion with a CRF head (JoDD)
type: concept
related:
  - sources/arxiv-2612.29437-joint-discrete-diffusion.md
  - concepts/continuous-diffusion-language-model-sampling.md
  - concepts/discrete-diffusion-noise-schedule-theory.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: how do you make a masked diffusion model sample several tokens in one step without the joint errors of independent marginals? The evidence base is Bjerregaard and Winther (University of Copenhagen; DTU), arXiv:2612.29437 — @sources/arxiv-2612.29437-joint-discrete-diffusion.md.

## Narrative

**Peripheral fit.** JoDD is a discrete-diffusion text paper. It is weak-fit for an image-generation wiki. It is kept as a reference for joint within-step sampling in discrete diffusion; the wiki has no dLLM pipeline today.

**The problem.** Discrete diffusion language models reveal many tokens in parallel, but standard decoders predict each position's marginal independently. Individually plausible marginals can be jointly inconsistent ("the cat barks"). Quality breaks down at low step counts.

**The construction.** A small linear-chain conditional random field (CRF) head sits on a frozen diffusion backbone. The head has 72k-135k parameters (about 100k) and uses a low-rank contextual parameterization of pairwise transitions. It gives exact full-vocabulary normalization, marginalization, and sampling. Training uses a reveal-all objective that scores all missing clean tokens at once; the standard small-reveal ELBO supervises pairs only at rate r^2, so it barely trains token dependence. One trained head works at any denoising budget. [Source: arxiv-2612.29437-joint-discrete-diffusion.pdf p.1]

**Results.** Across four frozen backbones (iLLaDA 8B, Dream 7B, SDLLM-MDLM 1.7B, SDLLM-Duo 1.7B) one head beats native decoding in half the steps (1.9x throughput) at matched token entropy. [Source: arxiv-2612.29437-joint-discrete-diffusion.pdf p.1] In a human arena on iLLaDA 8B (320 comparisons, 16 reviewers), reviewers prefer JoDD over finetuned native (79%), CoDD (88%), and tensor train (86%) at matched generation time. [Source: arxiv-2612.29437-joint-discrete-diffusion.pdf p.9]

**Relation to image work.** If a discrete-token image model uses masked diffusion, the same CRF head could coordinate tokens sampled in the same step. [OPEN QUESTION 2026-12-22] Untested for visual tokens.

## Snippets

> "a single ∼100k-parameter head outperforms native decoding in half the steps (1.9× throughput) and matched token entropy." [Source: arxiv-2612.29437-joint-discrete-diffusion.pdf p.1]
