---
title: "AgenticEvolve — program search for primordial black hole inflation models"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agentic program search for primordial black hole models in single-field inflation |
| Authors | Ze-Yu Peng, Qing-Yu Lan, Zhan-He Wang, Gen Ye, Jun Zhang, Yun-Song Piao (University of Chinese Academy of Sciences) |
| arXiv | 2612.03968 |
| Version date | 2026-12-02 |
| Pages | 12 |
| Inbox location | `research to be indexed/seo/arxiv-2612.03968-agentic-program-search-for-primordial-black-hole.pdf` |
| Read status | skimmed (abstract, introduction) |

## Narrative

**No SEO link. This paper is out of scope for this wiki.**

The paper uses an LLM-driven evolutionary program search to build inflation potentials. The target is a single-field model that yields asteroid-mass primordial black holes as dark matter and still fits the CMB data.

The search engine is **AgenticEvolve** (arXiv:2610.31326), the authors' own framework. A run has several parallel searches, called islands. On each island an agent works in a persistent session. The agent proposes a model from its knowledge of published work, then designs and runs numerical experiments to revise it. This paper adds a computational interface: the evaluator's numerical solver. The solver computes the inflationary background, the curvature power spectrum, and the PBH mass function.

The agents found dozens of potentials. Each one makes asteroid-mass PBH dark matter under both the Planck and the ACT DR6 constraints on the spectral index `n_s`.

### Why it is not SEO work

The subject is theoretical cosmology. "Search" here is program search over potential functions. It does not touch web search, ranking, citations, or generative-engine visibility.

The one general lesson is a harness pattern: let an agent call a solver between evaluations. That pattern belongs to agent tooling, not to this wiki.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "The agents found dozens of potentials that generate asteroid-mass PBH dark matter under both the Planck and Atacama Cosmology Telescope (ACT) DR6 constraints on the spectral index ns at CMB scales." [Source: arxiv-2612.03968 p.1]

## Dead Ends

- **Reading the island design as a multi-query retrieval trick.** It is parallel program evolution, not query fan-out.
