---
title: "Demographic Bias in Text-to-Image Generation: A Cross-Model Assessment of Occupational Stereotypes and Mitigation Strategies (arXiv 2612.37735)"
type: source
related:
  - concepts/t2i-demographic-bias-auditing.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Demographic Bias in Text-to-Image Generation: A Cross-Model Assessment of Occupational Stereotypes and Mitigation Strategies |
| Authors | Adnan Faisal, Shiti Chowdhury, Ajwad Abrar |
| Affiliation | Chittagong University of Engineering and Technology; Islamic University of Technology, Bangladesh |
| Type | Preprint, arXiv 2612.37735v1 [cs.CV] |
| arXiv | 2612.37735, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf` |
| URL | https://arxiv.org/abs/2612.37735 |
| Pages | 31 |
| Read status | read |

## Narrative

This is a cross-model audit of occupational demographic bias in text-to-image models. The authors generate 84,000 images from 420 occupational prompts across four models: Stable Diffusion 1.5, SDXL Turbo, PixArt-Σ, and Kandinsky 2.2. The prompts cover 20 professions and 21 variants under neutral, religion, nationality, positive-trait, and negative-trait conditions. Gender, age, and racial appearance are estimated with DeepFace, FairFace, and zero-shot CLIP, with human consensus labels for 200 sampled images. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.1] [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.2]

### Baseline bias

Of the 84,000 images, 69,144 (82.3%) contain a detectable face. Face detection coverage varies from 75.3% for SDXL Turbo to 93.0% for PixArt-Σ. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.18] Of the detected faces, 61,719 (89.3%) are classified as male-presenting and 7,425 (10.7%) as female-presenting. The pooled Mean Absolute Deviation (MAD) from gender parity is 39.3 percentage points. Female representation ranges from 6.9% for Kandinsky 2.2 to 15.7% for Stable Diffusion 1.5. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.18]

Prompt context changes the skew. Neutral prompts yield 11.1% female representation. Religion-conditioned prompts yield the lowest value, 8.4% (2.7 points below neutral). [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.19]

### Debiasing results

Prompt-based debiasing adds an explicit gender specification. On the 20 neutral occupational prompts it raises female representation in every model: Kandinsky 2.2 5.3% to 41.5%, PixArt-Σ 14.8% to 50.8%, Stable Diffusion 1.5 17.5% to 47.1%, SDXL Turbo 6.7% to 43.3%. All p < 0.001. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.22]

MAD from parity falls by 81–98% across the four models. PixArt-Σ has the lowest residual MAD (0.8 percentage points) and the highest compliance rate (99.7%). Stable Diffusion 1.5 reaches 2.9 percentage points residual MAD. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.22] [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.23]

Embedding-based debiasing is tested only on Stable Diffusion 1.5 and SDXL Turbo because it needs access to text-conditioning embeddings and per-model tuning. For Stable Diffusion 1.5 it gives 51.4% female representation with 97.3% compliance; neither method wins consistently across the two models. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.23]

### Why it matters

The paper separates aggregate gender balance from occupation-level fairness. A prompt can reach near parity overall and still leave specific professions skewed. It also documents classifier agreement and human validation: pairwise classifier agreement is 90.3–92.7%, and human-validation accuracy is 76.0% (DeepFace) to 80.0% (zero-shot CLIP) with Cohen's κ 0.633–0.667. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.18] Race results stay exploratory because racial classification accuracy is lower (64.4–78.0%). [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.19]

### Limits

- All demographic labels are classifier estimates of perceived presentation, not verified identity.
- Classifiers skew male on ambiguous faces (85.0% for FairFace). [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.19]
- Face-detection coverage varies by model, which can bias the estimated distributions.
- The authors call for multilingual prompts and broader demographic categories in future work. [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.27]

## Snippets

> "Overall, 61,719 images (89.3%) were classified as male-presenting and 7,425 (10.7%) as female-presenting, corresponding to a pooled Mean Absolute Deviation (MAD) of 39.3 percentage points from gender parity." [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.18]

> "Religion-conditioned prompts exhibited the lowest female representation (8.4%), a decrease of 2.7 percentage points relative to neutral prompts." [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.19]

> "Prompt-based debiasing reduced pooled Mean Absolute Deviation (MAD) from gender parity by 81–98% across the four models." [Source: arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.pdf p.27]
