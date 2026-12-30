---
title: Diffusion-LLM RL via energy-based Gibbs alignment (DGA)
type: concept
related:
  - sources/arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.md
  - concepts/discrete-diffusion-vla-reinforcement-learning.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: how do you run reinforcement learning on masked diffusion language models (dLLMs) when the sequence marginal likelihood is intractable? The evidence base is DGA (Sun Yat-sen University; Snap Inc., arXiv:2612.45238) — @sources/arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.md.

## Narrative

**The obstacle.** For masked diffusion models such as LLaDA, the marginal likelihood of a sequence integrates over all denoising paths. The exact log-probability is inaccessible, so standard policy-gradient methods are unstable or need costly tree-search rollouts or mean-field approximations. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.1]

**The construction.** DGA casts RL as variational distribution matching. It adds a prompt-conditioned residual energy function E_phi(x, q) to the diffusion policy, defining a Gibbs-optimal target and a joint policy. Minimizing KL divergence between them yields a two-stage procedure: (1) contrastive energy ranking within prompt groups; (2) weighted diffusion alignment using energy-derived importance weights. No sequence log-probability is evaluated. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.2]

**Results.** On LLaDA-8B-Instruct, DGA reaches 91.6% Pass@1 on Sudoku (strongest baseline wd1: 57.4%) and 76.6% on Countdown (wd1: 59.0%). It improves GSM8K 76.6 to 82.9 at 256 tokens and 80.0 to 83.4 at 512 tokens. On GSM8K it trains in 7.4 h against 9.0 h for Diffu-GRPO and 14.5 h for d-TreeRPO, and uses 13% less peak memory than d-TreeRPO (73.5 vs 84.5 GB). Inference uses direct sampling. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]

**Relation to the wiki.** This is a text-only dLLM alignment paper and a peripheral fit. It complements `@concepts/discrete-diffusion-vla-reinforcement-learning.md`, which applies RL to discrete diffusion action models. The same energy-based view could in principle align diffusion-based image or video generators, but this is untested. [OPEN QUESTION 2026-12-30]

**Limits.** The energy model needs a second adapter and extra GPU memory; evaluation covers only LLaDA-8B on reasoning and coding tasks; self-normalized importance sampling can have high variance. [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]

## Snippets

> "DGA reaches 91.6% on Sudoku and 76.6% on Countdown, outperforming the strongest baseline, wd1, by 34.2 and 17.6 points." [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.6]

> "Second, our experimental evaluation is currently limited to the LLaDA-8B backbone on reasoning and coding tasks." [Source: arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.pdf p.9]
