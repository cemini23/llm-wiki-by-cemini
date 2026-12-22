---
title: "Agentic Controller Design from Quantitative and Natural-Language Feedback (arXiv 2612.22550)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.22550-agentic-controller-design-from-quantitative-and.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agentic Controller Design from Quantitative and Natural-Language Feedback |
| Authors | Davide Risi, Cristian Brugnara, Manas Mejari, Marco Forgione, Loris Roveda, Dario Piga |
| Affiliation | SUPSI / IDSIA (Lugano); Politecnico di Milano |
| Type | Preprint, arXiv:2612.22550v1 [cs.RO], 14 Dec 2026, 31 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.22550-agentic-controller-design-from-quantitative-and.pdf` |
| URL | https://arxiv.org/abs/2612.22550 |
| Pages | 31 |
| Read status | read (abstract, introduction) |

## Narrative

ACTA (Autonomous Controller Tuning Agent) is a coding-agent framework that tunes controllers from two feedback modes: a scalar design cost (quantitative) and plain-language operator feedback (qualitative). The protocol freezes the task, evaluation pipeline and hard constraints; the agent edits controller code, reward or interfaces, and a predefined acceptance rule handles stochastic synthesis variability.

**Key results.** Three simulated case studies:
1. **orca_inhand** — dexterous in-hand cube reorientation; ACTA tunes an RL policy and "outperforms random search and Bayesian optimization with one third of their training runs."
2. **carla_overtake** — MPC and path planner for overtaking in CARLA; four plain-English sentences from a human driver yield fast and cautious driving styles.
3. **nanodrone** — multi-quadrotor crossing with collision avoidance; operator feedback guides settling, safety and smoothness trade-offs.

**SEO relevance — none.** This is control engineering and coding-agent automation. It has no web search, ranking, citation, crawl or content surface. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — three simulated case studies; no physical deployment. Natural-language tuning is evaluated with small numbers of operator statements.

## Snippets

> "ACTA tunes a reinforcement learning policy and outperforms random search and Bayesian optimization with one third of their training runs" [Source: arxiv-2612.22550-agentic-controller-design-from-quantitative-and.pdf p.1]

> "the agent acts directly on the controller implementation and can modify components such as the reward or cost, the observation and action interfaces, and the architecture, independently of the underlying control method." [Source: arxiv-2612.22550-agentic-controller-design-from-quantitative-and.pdf p.2]

## Dead Ends

**No SEO link.** Controller tuning by coding agents. Robotics/control domain; no SEO surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
