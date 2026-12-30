---
title: "Bias-Optimal Neural Universal Search With Large Language Models (arXiv 2612.37003)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Bias-Optimal Neural Universal Search With Large Language Models |
| Authors | Jürgen Schmidhuber, Yanning Dai, Yifan Xu, Wenyi Wang, Firas Laakom, Li Nanbo, Yuhui Wang |
| Affiliation | Center of Excellence for Generative AI, KAUST; Dalle Molle Institute for Artificial Intelligence Research (IDSIA) |
| Type | Preprint, arXiv:2612.37003v1 [cs.AI], 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf` |
| URL | https://arxiv.org/abs/2612.37003 |
| Pages | 26 |
| Read status | read (abstract, introduction, experiments, conclusion) |

## Narrative

BONUS (Bias-Optimal Neural Universal Search) replaces the maximum-entropy program prior of classical Levin-style universal search with the next-token distribution of a code-writing LLM. The LLM emits a self-delimiting program token by token. Each program test gets runtime proportional to the program probability times total search time so far. If a phase fails, the search backtracks, doubles the runtime limit, and repeats. The method is near-bias-optimal: it solves a problem of size k in O(f(k)) steps if a solution of that cost exists. Earlier solved programs are fed back to the LLM as in OOPS, so the solver can reuse them.

**Key results:**
- **HumanEval and MBPP (Qwen3 4B–32B).** BONUS reaches **97.6–99.4%** on HumanEval and **93.6–97.6%** on MBPP, against greedy decoding at **76.8–89.6%** and **64.4–74.4%**. [Source: arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf p.8]
- **SciCode (Qwen3.8-27B).** BONUS reaches **59.0%**, against greedy **38.5%** and multi-sample **44.4%**. Solution reuse lifts success from **45.5% to 59.0%** and lowers mean token cost per sub-problem from 45,504 to 38,691. [Source: arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf p.9]
- **Puzzles.** BONUS reaches **100%** on Game of 24 and **96–100%** on the 2×2×2 Rubik's Cube. [Source: arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf p.10]

**SEO relevance — weak fit for seo-wiki.** This is an LLM program-search and test-time-compute paper (cs.AI). It has no SERP, crawl, ranking, citation, local-SEO, or GEO surface. "Search" means search over programs, not web search. It is filed here only because the digest put it in the seo inbox. It belongs to the ccc-wiki agent/harness lane (compare `@ccc-wiki/concepts/harness-evolution-vs-test-time-scaling-baseline.md`).

**Limits.** All results are author-reported on standard code and puzzle benchmarks. The method needs a cheap verifier (unit tests, puzzle rules); open-ended text tasks have no such check. `[TENTATIVE]` — one paper, no independent replication.

## Snippets

> "Here we replace such low-bias, uninformative distributions by a tremendous bias towards typical human-written programs, through our novel Bias-Optimal Neural Universal Search (BONUS) for Foundation Models / Large Language Models (LLMs) that have learned to write code." [Source: arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf p.1]

> "Solving from scratch, i.e., without exploiting previous solutions, reduces the success rate from 59.0% to 45.5% and increases the mean token cost per sub-problem by 17.6%." [Source: arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf p.9]

> "BONUS consistently outperforms all decoding baselines, achieving success rates of 100% on Game of 24 and 96–100% on Rubik's Cube." [Source: arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.pdf p.10]
