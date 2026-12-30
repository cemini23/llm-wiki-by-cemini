---
title: "SimProgrammer: Simulating Human Behaviors with LLM-generated Programs (arXiv 2612.45002)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SimProgrammer: Simulating Human Behaviors with LLM-generated Programs |
| Authors | Daisuke Kikuta |
| Affiliation | NTT, Inc. |
| Type | Preprint, arXiv:2612.45002v1 [cs.LG], 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf` |
| URL | https://arxiv.org/abs/2612.45002 |
| Pages | 10 |
| Read status | read (abstract, intro, evaluation, results, conclusion) |

## Narrative

SimProgrammer is a framework that uses an LLM to simulate human decision-making with generated programs. Given a task description, the LLM generates both a simulation environment and a behavioral program that models how participants decide in that environment. The framework then runs the simulation and evaluates the program. It adds a general template for behavioral programs and an iterative optimization method that guides the LLM's search toward programs that generalize to unseen participants.

**Key results:**
- **Seven benchmarks.** Repeated prisoner's dilemma, public goods game, Swissmetro, airline itinerary choice, and three learning and decision-making tasks (MADM, RLWM, two-step). [Source: arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf p.5]
- **Rank.** Across seven benchmarks, SimProgrammer ranks first on **nine of 15** metrics and second on **four**. [Source: arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf p.6]
- **Examples.** Prisoner's dilemma log loss **0.247** vs CogFunSearch 0.291 and XGBoost 0.296. MADM accuracy **0.950** vs GeCCo 0.928. Two-step stay probability 0.0016 vs 0.0048 (CogFunSearch). [Source: arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf p.5]
- **Mixed cases.** On the public goods game log loss, CogFunSearch is slightly better (2.082 vs 2.097); on Swissmetro, SimProgrammer log loss is 0.663 vs CogFunSearch 0.699. [Source: arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf p.5]

**SEO relevance — no SEO link.** This is a behavioral simulation and LLM program-generation paper (cs.LG). It has no search, ranking, citation, or marketing surface. Filed in `seo/` by inbox routing only.

**Limits.** Author-reported; three runs per result. `[TENTATIVE]`.

## Snippets

> "The results demonstrate that it reproduces observed human behavior as accurately as or more accurately than existing methods on most tasks." [Source: arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf p.1]

> "Across seven benchmarks, SimProgrammer ranks first on nine of the 15 metrics and second on four." [Source: arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.pdf p.6]
