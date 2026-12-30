---
title: "Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment (arXiv 2612.45238)"
type: source
related:
  - concepts/diffusion-llm-gibbs-alignment.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment |
| Authors | Yijia Fan, Jing Yang, Mingyu Liu, Kaitong Cai, Jian Wang, Keze Wang, Jusheng Zhang |
| Affiliation | Sun Yat-sen University; Snap Inc. |
| Type | Preprint, arXiv 2612.45238v1 [cs.LG] |
| arXiv | 2612.45238, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf` |
| URL | https://arxiv.org/abs/2612.45238 |
| Pages | 11 |
| Read status | read |

## Narrative

Diffusion-Gibbs Alignment (DGA) is an RL method for diffusion large language models (dLLMs). For masked diffusion models such as LLaDA, the marginal sequence likelihood integrates over all denoising paths and is intractable, so standard policy-gradient methods are unstable or costly. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.1]

### Method

DGA casts RL for dLLMs as distribution matching. It adds a prompt-conditioned residual energy function E_phi(x, q) to the diffusion policy, which defines a Gibbs-optimal target and a joint policy. Minimizing their KL divergence gives two steps: first learn the energy function by contrastive ranking within prompt groups, then update the policy with weighted diffusion alignment using the energy-derived importance weights. The method never evaluates sequence log-probabilities. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.1] [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.2]

### Key numbers (LLaDA-8B-Instruct base, Pass@1)

| Task | DGA | LLaDA base | Strongest baseline (method) |
|---|---|---|---|
| Sudoku | 91.6% | 6.9% | 57.4% (wd1) |
| Countdown | 76.6% | 17.6% | 59.0% (wd1) |
| GSM8K (256 / 512) | 82.9 / 83.4 | 76.6 / 80.0 | 79.7 / 81.3 (Diffu-GRPO) |
| Math500 (256 / 512) | 36.6 / 38.2 | 33.0 / 35.8 | 36.2 / 39.4 (Diffu-GRPO) |
| MBPP (256 / 512) | 34.8 / 45.9 | 32.9 / 40.5 | 36.0 / 42.8 (wd1 / VRPO) |

Source: [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.8]

On GSM8K at the same 61,440-rollout budget, DGA trains in 7.4 h, against 9.0 h for Diffu-GRPO and 14.5 h for d-TreeRPO. It uses 0.82x the GPU cost of Diffu-GRPO and 13% less peak memory than d-TreeRPO (73.5 GB vs 84.5 GB). Inference uses plain direct sampling. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.2] [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]

### Why it matters

This is a text-generation paper, so its fit to an image-generation wiki is peripheral. It belongs with discrete/continuous diffusion language-model work and RL post-training. It offers a route to align masked diffusion language models without sequence log-probabilities. [TENTATIVE — author-reported results on one 8B backbone]

### Limits

- Training the auxiliary energy function needs a second adapter and more GPU memory than simpler baselines. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]
- Evaluation covers only the LLaDA-8B backbone on reasoning and coding tasks.
- Self-normalized importance sampling may have high variance when the proposal diverges from the Gibbs target.

## Snippets

> "DGA reaches 91.6% on Sudoku and 76.6% on Countdown, outperforming the strongest baseline, wd1, by 34.2 and 17.6 points." [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.6]

> "Compared to the tree-based baseline d-TreeRPO, DGA finishes training 2× faster (7.4h vs. 14.5h) and uses 13% less peak memory (73.5 GB vs. 84.5 GB)." [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]

> "Second, our experimental evaluation is currently limited to the LLaDA-8B backbone on reasoning and coding tasks." [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]
