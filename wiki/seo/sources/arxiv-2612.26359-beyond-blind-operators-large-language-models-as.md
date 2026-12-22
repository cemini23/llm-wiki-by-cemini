---
title: "Beyond Blind Operators: Large Language Models as Semantic Guides in Evolutionary-Based Symbolic Regression (arXiv 2612.26359)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.26359-beyond-blind-operators-large-language-models-as.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Beyond Blind Operators: Large Language Models as Semantic Guides in Evolutionary-Based Symbolic Regression |
| Authors | Jiří Kubalík, Erik Derner, Naďa Fučíková, Robert Babuška |
| Affiliation | Czech Institute of Informatics, Robotics and Cybernetics, Czech Technical University in Prague; Delft University of Technology |
| Type | Preprint submitted to Swarm and Evolutionary Computation, arXiv:2612.26359v1 [cs.NE], 16 Dec 2026, 15 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.26359-beyond-blind-operators-large-language-models-as.pdf` |
| URL | https://arxiv.org/abs/2612.26359 |
| Pages | 15 |
| Read status | read (abstract, introduction, conclusion) |

## Narrative

SEER (Semantic Evolutionary Equation Regression) delegates some genetic-programming (GP) operations — parent selection, variation, or survival — to GPT-4.1 mini every fourth generation, while GP runs the rest. It tests which operation benefits most and at what token cost on three problems: a synthetic parallel-resistor law, a fermenter pressure dataset, and disc friction.

**Key results:**
- LLM **crossover/mutation** gives the most consistent improvement to the validation front in matched GP snapshots.
- In complete runs, LLM crossover/mutation enters the success region more often and earlier than GP on the friction problem; analysis-based generation does so on the resistor problem; no LLM configuration does on the fermenter problem.
- Among runs entering the success region, a lower best test RMSE than GP appears only once (analysis-based generation on friction).
- Cost: on Pressure, A4 used **123.3k input tokens per run** versus **573.4k** for S4; M4 recorded **USD 0.080** per run versus **USD 0.248** for X4.
- Conclusion: the LLM is most useful when it rewrites expressions themselves; a cheap non-reasoning model can fill this role.

**SEO relevance — none.** Symbolic regression and evolutionary optimization. No web search, ranking, crawl, citation or content surface. "Search" here is program/expression search. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — three problems, matched generation budget; API charges exclude GP computation and wall time; equal-total-cost comparison remains open.

## Snippets

> "In matched GP-run snapshots, LLM crossover/mutation gives the most consistent improvement to the validation front." [Source: arxiv-2612.26359-beyond-blind-operators-large-language-models-as.pdf p.1]

> "The LLM is thus most useful when it rewrites the expressions themselves, and a cheap model without reasoning can fill this role." [Source: arxiv-2612.26359-beyond-blind-operators-large-language-models-as.pdf p.11]

> "On Pressure, A4 used 123.3 thousand input tokens per run versus 573.4 thousand for S4; M4 incurred USD 0.080 per run versus USD 0.248 for X4." [Source: arxiv-2612.26359-beyond-blind-operators-large-language-models-as.pdf p.11]

## Dead Ends

**No SEO link.** Symbolic regression. No SERP, crawl, ranking or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
