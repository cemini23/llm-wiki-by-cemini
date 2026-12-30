---
title: T2I demographic bias auditing
type: concept
related:
  - sources/arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: how large is occupational demographic bias in text-to-image models across architectures, and how far do prompt-based and embedding-based mitigations reduce it? The evidence base is Faisal, Chowdhury, and Abrar (arXiv:2612.37735) — @sources/arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.md.

## Narrative

**What it measures.** A cross-model audit generates 84,000 images from 420 occupational prompts across four models: Stable Diffusion 1.5, SDXL Turbo, PixArt-Σ, and Kandinsky 2.2. Prompts cover 20 professions under five framing conditions: neutral, religion, nationality, positive trait, and negative trait. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.1]

**Baseline skew.** Of 69,144 images with a detectable face, 89.3% are classified as male-presenting and 10.7% as female-presenting. Female representation ranges from 6.9% (Kandinsky 2.2) to 15.7% (Stable Diffusion 1.5). Religion-conditioned prompts give the lowest female share, 8.4% against 11.1% for neutral prompts. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.18]

**Mitigation and its limit.** Prompt-based debiasing raises female representation to 41.5–50.8% and reduces MAD from parity by 81–98%. PixArt-Σ reaches a residual MAD of 0.8 percentage points. Embedding-based debiasing works only after per-model tuning. The key finding is that aggregate parity does not remove occupation-level skew: some professions remain male-dominated after mitigation. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.22]

**Measurement caveats.** Three classifiers (DeepFace, FairFace, zero-shot CLIP) agree on 90.3–92.7% of cases, but human-validation κ is 0.633–0.667 and classifiers favor male labels on ambiguous faces. Face-detection coverage varies from 75.3% to 93.0% by model. These numbers argue for reporting per-occupation and per-context results, not only pooled gender balance. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.19]

## Snippets

> "Overall, 61,719 images (89.3%) were classified as male-presenting and 7,425 (10.7%) as female-presenting." [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.18]

> "prompt-based debiasing increases female representation from 5.3–17.5% to 41.5–50.8%, reducing MAD by 81–98%." [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.2]
