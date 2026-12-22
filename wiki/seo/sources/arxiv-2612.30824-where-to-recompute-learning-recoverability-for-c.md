---
title: "Where to Recompute: Learning Recoverability for Compute-Efficient LLM Reasoning (arXiv 2612.30824)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.30824-where-to-recompute-learning-recoverability-for-c.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Where to Recompute: Learning Recoverability for Compute-Efficient LLM Reasoning |
| Authors | Haoyu Wang, Guangyuan Dong, Xiaoguang Zhu, Jiachen Luo, Haoran Liu, Liang He |
| Affiliation | Nankai University; NExT Research Centre, National University of Singapore; Stanford University; Technical University of Munich; The Chinese University of Hong Kong |
| Type | Preprint, arXiv:2612.30824v1 [cs.AI], 18 Dec 2026, 58 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.30824-where-to-recompute-learning-recoverability-for-c.pdf` |
| URL | https://arxiv.org/abs/2612.30824 |
| Pages | 58 |
| Read status | read (abstract, introduction, limitations) |

## Narrative

RAVEC (Recoverability-Aware Value of Computation) decides where and how much to recompute in test-time LLM reasoning. It learns post-selection repair and damage of a prefix intervention from randomized same-parent interventions with a frozen generator and selector; a finite-horizon controller then chooses a reopening position, suffix budget, or STOP. Code is released on GitHub.

**Key results:**
- Across **14 open models** and **12 benchmarks**, RAVEC improves core macro accuracy over adapted persistent-pool search (PB-SMC) by **1.34 points** on average at equal expected operations.
- At matched accuracy it reduces computation by **20.8% on MATH-500** and **25.4% on LiveCodeBench**, and by **8.9%** and **10.2%** relative to a tuned full-pool PB-SMC variant.
- Training on selected outputs instead of coverage raises Qwen3-8B's MATH-500/LiveCodeBench accuracy by 1.7/2.8 points; rescoring a fixed candidate bank with a different selector changes the preferred position for **23.1%** of diagnostic parents.

**SEO relevance — none.** LLM inference efficiency and test-time compute allocation. No web search, ranking, crawl, citation or content surface. It is an inference-cost and reasoning-control paper, not a search-visibility paper. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — author-reported. Action space is suffix replacement after a complete answer; controller depends on hidden states and the frozen selector, so changing either requires refitting; single-request latency is worse than parallel best-of-N.

## Snippets

> "Across 14 open models and 12 benchmarks, RAVEC improves core macro accuracy over adapted persistent-pool search (PB-SMC) by 1.34 points on average at equal expected operations, and at matched accuracy it reduces computation by 20.8% on MATH-500 and 25.4% on LiveCodeBench" [Source: arxiv-2612.30824-where-to-recompute-learning-recoverability-for-c.pdf p.1]

> "A controller transferred unchanged to a new selector falls below PB-SMC, so a selector change should be accompanied by at least a bank-only refit" [Source: arxiv-2612.30824-where-to-recompute-learning-recoverability-for-c.pdf p.55]

## Dead Ends

**No SEO link.** Compute-efficient LLM reasoning. No SERP, crawl, ranking or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
