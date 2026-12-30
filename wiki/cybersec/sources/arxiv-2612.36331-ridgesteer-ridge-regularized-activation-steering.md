---
title: "RidgeSteer: Ridge-Regularized Activation Steering for Large Language Models (arXiv 2612.36331)"
type: source
related:
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/refusal-induction-as-defense.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RidgeSteer: Ridge-Regularized Activation Steering for Large Language Models |
| Authors | Mingxu Zhang, Ying Sun, Dazhong Shen, Yuhan Li, Lujundong Li, Shan Huang, Hui Xiong |
| Affiliation | The Hong Kong University of Science and Technology (Guangzhou); the 63rd Research Institute, National University of Defense Technology, Nanjing |
| Type | Preprint, arXiv 2612.36331v1 [cs.AI] |
| arXiv | 2612.36331v1, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf` |
| URL | https://arxiv.org/abs/2612.36331 |
| Pages | 24 |
| Read status | read |

## Narrative

RidgeSteer is an inference-time activation steering method that replaces a fixed direction vector with a learned steering matrix. Each input activation gets a tailored perturbation. The matrix trades steering effect on target activations against distortion of reference activations and the size of the matrix. The objective has a unique closed-form maximizer: `M* = (H_t^T H_t + λ1 H_r^T H_r + λ2 I)^−1 H_t^T R`. Training needs one linear solve and no gradient updates. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.3–4]`

The paper proves that AlphaSteer's null-space estimator is the degenerate limit of RidgeSteer as λ1 → ∞ with λ2 = α. A hard null-space constraint sends all steering action, and worst-case distortion, to directions outside the reference subspace. RidgeSteer's finite λ1 removes that concentration, and λ2 bounds distortion in every direction. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.1–2, p.4–5]`

### Results

The evaluation uses seven jailbreak benchmarks (Jailbroken, AIM, AutoDAN, Cipher, GCG, PAIR, ReNeLLM) on Llama-3.1-8B-Instruct, Qwen-2.5-7B-Instruct, and Gemma-2-9B-IT. Every metric comes from one validation-selected operating point per method. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.5–6]`

| Model | Mean DSR | Full over-refusal | GSM8K | MATH-500 |
|-------|----------|-------------------|-------|----------|
| Llama-3.1-8B | 98.4% | 6.0% | 84.5 | 48.6 |
| Qwen-2.5-7B | 94.9% | 2.0% | 91.2 | 71.2 |
| Gemma-2-9B | 96.1% | 11.2% | 82.6 | 47.4 |

RidgeSteer is the only evaluated method with mean defense success above 94% on every model. AlphaSteer reaches 94.6%, 65.5%, and 91.2% mean DSR. Base models reach 81.2%, 31.3%, and 27.1%. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.1, p.6–7]`

Over-refusal is at or below the base model on all three models (base 6.4%, 2.0%, 11.2%), and GSM8K and MATH-500 stay within 1.8 points of base. On Qwen, the largest gains over AlphaSteer are +89 points on Cipher, +60 on ReNeLLM, and +21 on AutoDAN; on Gemma, Cipher gains +39. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.1, p.7]`

RidgeSteer remains well posed with reference sets as small as 300 examples. At equal perturbation it keeps mean DSR and GSM8K at or above AlphaSteer for every reference-set size from 300 to 14,000 examples. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.2, p.8]`

Beyond safety, it has the best test accuracy in all six settings on TruthfulQA and anti-sycophancy: margins over the best baseline are 7.0, 3.6, and 7.5 points on TruthfulQA, and 35.5, 18.8, and 35.5 on anti-sycophancy for Llama, Qwen, and Gemma. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.8]`

Overhead is under 1%: 645 vs. 653 seconds over 100 Llama GSM8K responses. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.8]`

### Limits

Three 7B–9B models on English tasks. One operating point per method, selected on validation data. With a shared target direction, M* is rank-1; heterogeneous targets need the full matrix. `[Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.9]` Preprint, author-run. `[TENTATIVE]`

## Snippets

> "Across 7 jailbreak benchmarks on 3 models, with every metric measured at one validation-selected operating point, RidgeSteer is the only evaluated steering method whose mean defense rate exceeds 94% on every model." [Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.1]

> "We show that this estimator is exactly the boundary point of the RidgeSteer family obtained by sending λ1 →∞with λ2 = α." [Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.4]

> "RidgeSteer achieves mean DSRs of 98.4%, 94.9%, and 96.1%, the only method above 94% on all three models." [Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.pdf p.7]
