---
title: "Evolutionary-Potential-Aware Iterative Preference Learning for LLM-Based Automatic Heuristic Design (arXiv 2612.37335)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Evolutionary-Potential-Aware Iterative Preference Learning for LLM-Based Automatic Heuristic Design |
| Authors | Jiawei Xu, Zhuo-Yong Huang, Feng-Feng Wei, Wei-Neng Chen |
| Affiliation | School of Software Engineering; School of Computer Science and Engineering, South China University of Technology |
| Type | Preprint, arXiv:2612.37335v1 [cs.AI], 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf` |
| URL | https://arxiv.org/abs/2612.37335 |
| Pages | 35 |
| Read status | read (abstract, introduction, method, results, conclusion) |

## Narrative

MCTS-EPPL is a search-and-learn loop for automatic heuristic design (AHD). A Monte Carlo Tree Search (MCTS) keeps candidate heuristics in a tree. After each expansion, new descendant results update an Evolutionary Potential Score (EPS) of the ancestors. The method turns pairwise rank reversals in EPS into DPO preference pairs. It adds these "search-feedback" pairs to adjacent on-policy pairs that rate immediate heuristic quality. The pairs fine-tune a local quantized 7B LLM with DPO (LoRA updates about 1.05% of the parameters). The updated LLM then guides the next MCTS steps.

**Key results:**
- **Best in 8 of 9 ACO task–scale settings.** With shared operator weights, MCTS-EPPL has the best LLM-based AHD result in eight of nine ACO task–scale settings and converges fast on all four tasks. [Source: arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf p.1]
- **Tasks.** Four problems: Orienteering Problem (OP), CVRP, Multiple Knapsack Problem (MKP) under ACO, and TSP under Guided Local Search. [Source: arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf p.6]
- **Against MCTS+DPO.** MCTS-EPPL gives a better final mean search objective than MCTS+DPO on all four tasks. [Source: arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf p.9]
- **Cost.** Search takes 3.18 h for MCTS-EPPL, against 1.44 h for CALM and 13.25 h for EvoTune on the same hardware. [Source: arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf p.10]

**SEO relevance — weak fit for seo-wiki.** It is an optimization-methodology paper: MCTS, DPO, and combinatorial optimization (cs.AI). It has no web-search, indexing, ranking, or content surface. "Search" means search over heuristics. Filed in `seo/` by inbox routing only; the ccc-wiki evolution lane (`@ccc-wiki/concepts/cost-aware-program-evolution.md`) is a closer home.

**Limits.** Results are on four combinatorial benchmarks with a 7B local model. Authors report single-paper results. `[TENTATIVE]`.

## Snippets

> "With shared operator weights and a quantized 7B model, MCTS-EPPL achieves the best LLM-based AHD result in eight of nine ACO task–scale settings and converges rapidly across all four tasks." [Source: arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf p.1]

> "MCTS-EPPL achieves a better final mean search objective than MCTS+DPO on all four tasks." [Source: arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.pdf p.9]
