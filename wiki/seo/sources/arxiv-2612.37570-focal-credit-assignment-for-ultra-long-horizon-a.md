---
title: "Focal Credit Assignment for Ultra Long-Horizon Agentic Reinforcement Learning (arXiv 2612.37570)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Focal Credit Assignment for Ultra Long-Horizon Agentic Reinforcement Learning |
| Authors | Shengda Fan, Zihao Tang, Shengze Huang, Murong Ma, Haizhen Huang, Weiwei Deng, Yeyun Gong, Jian Jiao, Yankai Lin |
| Affiliation | Renmin University of China; Microsoft; Zhejiang University; National University of Singapore |
| Type | Conference paper (ICLR 2027), arXiv:2612.37570v1 [cs.LG], 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf` |
| URL | https://arxiv.org/abs/2612.37570 |
| Pages | 19 |
| Read status | read (abstract, introduction, results, conclusion) |

## Narrative

FocalRL targets credit assignment in long-horizon agent RL. GRPO gives the same trajectory-level advantage to every action, even when one action caused a failure. The authors show that nearly 30% of training groups have zero reward variance in software-agent training. FocalRL uses a rubric-based local repair loop. An LLM locator finds consequential errors in a failed trajectory and writes repair rubrics. The system restores the state before each error and samples short local continuations, scored against the rubrics. These local groups are combined with outcome-scored full-trajectory groups for policy optimization.

**Key results:**
- **Deep research search agent.** A FocalRL agent on Qwen3.5-9B reaches **57.9%** on BrowseComp, stated as state of the art among sub-10B models. [Source: arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf p.1]
- **Gain over GRPO.** The Qwen3.5-9B GRPO baseline scores **43.5%** on the full BrowseComp set, so FocalRL-9B has a **14.4-point** advantage. FocalRL-4B reaches **41.3** on BrowseComp and **46.1** on BrowseComp-ZH. [Source: arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf p.7]
- **Coding.** On SWE-bench Verified and SWE-bench Lite, FocalRL raises the resolved rate by **5.0** and **6.4** percentage points. [Source: arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf p.7]
- **Training cost.** Measured training time rises from 32 to 40 hours (+25%), with +7.0% total cost; the authors report a 4.76 mean accuracy gain across five benchmarks. [Source: arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf p.10]

**SEO relevance — weak fit for seo-wiki.** This is an RL and agent-training paper (cs.LG). It concerns how deep-research agents that browse the web are trained, not how pages rank, are crawled, or are cited. It has no SEO measurement or playbook surface. Filed here by inbox routing; the ccc-wiki search-agent lane (`@ccc-wiki/concepts/verifiable-search-agent-environment.md`) is a closer fit.

**Limits.** BrowseComp results use the first 200 questions in places. Gains come with extra training cost and latency (locator and PRM calls). `[TENTATIVE]` — author-reported.

## Snippets

> "Our deep research agent built on Qwen3.5-9B achieves 57.9% accuracy on BrowseComp, setting a new state-of-the-art among sub-10B models." [Source: arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf p.1]

> "Under the same evaluation setup, the Qwen3.5-9B GRPO baseline scores 43.5% on the full BrowseComp benchmark, giving FocalRL-9B a 14.4-point advantage." [Source: arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.pdf p.7]
