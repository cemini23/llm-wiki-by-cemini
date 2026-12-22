---
title: "PolyCoSci: A Recurrent Agent Harness for Polymer Discovery with Molecular Dynamics (arXiv 2612.19022)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.19022-polycosci-a-recurrent-agent-harness-for-polymer.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | PolyCoSci: A Recurrent Agent Harness for Polymer Discovery with Molecular Dynamics |
| Authors | Guoyue Xu, Renzheng Zhang, Yuhan Liu, Sobin Alosious, Mengzhao Jia, Zehong Wang, Qian Ouyang, Yanfang (Fanny) Ye, Meng Jiang, Tengfei Luo |
| Affiliation | University of Notre Dame; MIT; Lucy Family Institute for Data and Society |
| Type | Preprint, arXiv:2612.19022v1 [cs.AI], 11 Dec 2026, 24 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.19022-polycosci-a-recurrent-agent-harness-for-polymer.pdf` |
| URL | https://arxiv.org/abs/2612.19022 |
| Pages | 24 |
| Read status | read (abstract, introduction) |

## Narrative

PolyCoSci is a recurrent LLM agent harness for polymer discovery. In each round the agent writes a SMARTS substructure query that defines a polymer family, receives graph-neural-network rankings over the ~1M-structure PI1M library, selects a batch, and sends it to all-atom molecular dynamics (MD) on HPC. Categorical MD outcomes (above, near, below target thermal conductivity) feed the next round.

**Key results.** Two independent campaigns, four thermal-conductivity targets from **0.45 to 0.60 W m⁻¹ K⁻¹**, budget **80 MD evaluations** each. The agent cleared all four targets in **27 and 30 evaluations**. In campaign 1 it explored aramids for all three rounds; **12 of 27** candidates were at or above 0.45 W m⁻¹ K⁻¹ versus **0 of 30** random polymers. In campaign 2 it explored para-aramids for three rounds without clearing 0.50, then switched to rigid-rod polyimides and cleared the rest in one round. A no-agent control continued the GNN ranking of para-aramids; **none of 26** further candidates cleared 0.55 W m⁻¹ K⁻¹.

**SEO relevance — none.** This is materials science and agent-driven scientific discovery. It has no web search, ranking, citation, crawl or content surface. It is filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — author-reported, two campaigns with fixed targets. An MD equilibration plus conductivity calculation costs about 1.4 × 10³ core-hours; the harness may transfer to other materials, but that is untested here.

## Snippets

> "The agent cleared all four targets with 27 and 30 evaluations, respectively." [Source: arxiv-2612.19022-polycosci-a-recurrent-agent-harness-for-polymer.pdf p.1]

> "In the first campaign, it explored aramids in all three rounds, and 12 of its 27 candidates were at or above 0.45 W m−1 K−1, whereas none of 30 randomly selected polymers was." [Source: arxiv-2612.19022-polycosci-a-recurrent-agent-harness-for-polymer.pdf p.1]

> "None of the 26 further candidates cleared the 0.55 W m−1 K−1 target." [Source: arxiv-2612.19022-polycosci-a-recurrent-agent-harness-for-polymer.pdf p.1]

## Dead Ends

**No SEO link.** Polymer discovery with MD. No SEC/SERP, crawl, rank or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
