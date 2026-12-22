---
title: "RankGPO: Efficient Reward Alignment for Video Flow Models via Listwise Ranking (arXiv:2612.29448)"
type: source
related:
  - concepts/grpo-i2v-post-training.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | RankGPO: Efficient Reward Alignment for Video Flow Models via Listwise Ranking |
| Authors | Connor Dunlop, Pinar Yanardag |
| Affiliation | Virginia Tech |
| Type | Preprint, arXiv 2612.29448v1 [cs.CV] |
| arXiv | 2612.29448, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf` |
| URL | https://arxiv.org/abs/2612.29448 |
| Pages | 17 |
| Read status | read |

## Narrative

RankGPO aligns video flow-matching models with reward models. It avoids the ODE-to-SDE conversion that GRPO needs for stochastic exploration, so training runs on the deterministic ODE sampler.

### Method

- Reformulates reward alignment as a group-level listwise ranking problem: draw k videos per prompt with the deterministic ODE sampler, score them with the reward model, and convert rewards into a soft target ranking.
- A ListNet-style cross-entropy matches the ranking induced by flow-matching velocity prediction errors to the reward-induced ranking. Videos the reward model prefers should have lower velocity error. [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.1]
- Two regularizers: a velocity-space proximity term to a reference (trust region) and a one-sided drift penalty on group-mean flow-matching error. [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.4]

### Results

Trained on Wan2.1 (and applied to SANA-Video), compared with DanceGRPO.

- Under VQ training, visual quality 2.916 -> 3.424; under MQ training, motion quality 0.838 -> 1.433. Improvements transfer to out-of-domain metrics. [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]
- Compute: HPS+CLIP, DanceGRPO 102.22 GPU-hours over 1000 steps, RankGPO 5.11 GPU-hours over 200 steps (about 20x reduction); VQ+MQ+TA, 18.75 vs 74.17 GPU-hours (4x). [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]
- User study: 30 Prolific participants prefer RankGPO across all four criteria (overall, prompt alignment, visual quality, motion quality). [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]
- Tradeoff: beyond 150 steps, CLIP-T slightly decreases (0.692 -> 0.687 at 250 steps) while in-domain VQ/MQ rewards rise; default is 150 steps. [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]
- Swapping the velocity proximity term out (Lrank alone) drops HPS to 0.090 and CLIP-T to 0.589, so the regularizers matter. [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]

### Why it matters

This is the GRPO-for-video-flow update in the wiki: the reward alignment is a ranking loss over deterministic trajectories, not a policy gradient over noise-injected SDE paths. It removes the expensive ODE-to-SDE conversion step and is complementary to the multi-reward GRPO work (DanceGRPO).

### Limits

- Continuous reward models (HPS+CLIP, VQ/MQ/TA) only; no human-label alignment.
- Requires k samples per prompt per group.
- Author-only numbers on Wan2.1 and SANA-Video. [TENTATIVE]

## Snippets

> "We propose a groupwise policy optimization algorithm that directly learns from the relative ranking among samples drawn from the same prompt." [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.1]

> "In the HPS+CLIP setting, DanceGRPO requires 102.22 GPU-hours over 1000 steps, whereas RankGPO converges in 5.11 GPU-hours over 200 steps, a roughly 20× reduction in total compute." [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]

> "under VQ training, RankGPO improves visual quality from 2.916 → 3.424 and under MQ training, motion quality improves from 0.838 → 1.433." [Source: arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.pdf p.7]
