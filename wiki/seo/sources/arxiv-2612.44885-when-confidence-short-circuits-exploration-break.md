---
title: "When Confidence Short-Circuits Exploration: Breaking the Homogenization Trap with Tree Search in Adaptive LLM Test-Time Scaling (arXiv 2612.44885)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | When Confidence Short-Circuits Exploration: Breaking the Homogenization Trap with Tree Search in Adaptive LLM Test-Time Scaling |
| Authors | Jiahao Yuan, Ziyang Wang, Chunhang Zheng, Jinyang Wu, Siyu Yan, Xinglin Wang, Zhiqing Cui, Hanqing Wang, Yue Wang, Kai Ma |
| Affiliation | Not stated on p.1 (project page: noesisthink-ai-lab.github.io/CoRe-Search/) |
| Type | Preprint, arXiv:2612.44885v1 [cs.LG], 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf` |
| URL | https://arxiv.org/abs/2612.44885 |
| Pages | 24 |
| Read status | read (abstract, intro, experiments, conclusion, limitations) |

## Narrative

The paper describes a "homogenization trap" in adaptive test-time scaling. Mode-seeking post-training (RLVR, SFT) concentrates probability on one canonical trajectory. A single-policy confidence gate then cannot tell a correct deterministic step from confident collapse. The authors propose CoRe-Search, a training-free tree-search method. It triggers expansion with a parallel reference prefill or a black-box probe. It forks a short opening pivot beside an intact policy anchor, then protects new branches for a fixed horizon. The method runs on open-weight models and black-box APIs.

**Key results:**
- **Main claim.** Across planning, math, code, and open-ended benchmarks, CoRe-Search beats single-policy gates and uniform expansion. It also cuts token and API-call budgets against unselective forking and exhaustive long-horizon search. [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.1]
- **Planning.** CoRe-Search beats Always Fork and exact-rate Random on Llama-3.1-8B (**35.3%** vs 33.3% / 33.7%) and matches Always Fork on Qwen3-8B (**18.0%**). Single-policy gates collapse to **0%** on 6-block horizons. [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.6]
- **MATH Hard.** Anchored search keeps k=1 sharpness and beats SFT from k=8, reaching **88.0%** at k=64. [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.6]
- **Benchmarks.** BlocksWorld, MATH, AIME 2024–2025, LiveCodeBench, WildBench, BeyondAIME, CMIMC 2025. [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.6]

**SEO relevance — no SEO link.** This is an LLM reasoning and test-time-compute paper (cs.LG). "Tree search" means search over reasoning paths, not web search. It has no SEO, GEO, or marketing surface. Related ccc-wiki lane: `@ccc-wiki/concepts/harness-evolution-vs-test-time-scaling-baseline.md`.

**Limits.** White-box gating needs a shared-tokenizer reference prior; black-box setups use semantic probing. Process verifiers show typicality bias. [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.9] `[TENTATIVE]`.

## Snippets

> "Mode-seeking post-training breaks both premises: Reverse-KL alignment concentrates mass on canonical trajectories with vanishing penalty for erased modes, so wrong dominant strategies match deterministic steps in low entropy and consensus." [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.1]

> "CoRe-Search beats Always Fork and exact-rate Random on Llama-3.1-8B (35.3% vs. 33.3%/33.7%), matches Always Fork on Qwen3-8B (18.0%)" [Source: arxiv-2612.44885-when-confidence-short-circuits-exploration-break.pdf p.6]
