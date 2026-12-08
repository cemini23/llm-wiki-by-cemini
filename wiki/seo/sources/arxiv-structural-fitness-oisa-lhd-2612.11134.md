---
title: "Online instance space analysis — evaluation fidelity in LLM-driven heuristic design (arXiv 2612.11134)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Enhancing Structural Fitness Evaluation Fidelity in LLM-driven Automated Heuristic Design via Affordable Parameter Optimization |
| **Authors** | Qinglong Hu, Xialiang Tong, Mingxuan Yuan, Qingfu Zhang (City University of Hong Kong, Huawei Noah's Ark Lab) |
| **arXiv** | 2612.11134 |
| **Filename** | `arxiv-2612.11134-enhancing-structural-fitness-evaluation-fidelity.pdf` |
| **Location** | `research to be indexed/seo/arxiv-2612.11134-enhancing-structural-fitness-evaluation-fidelity.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 25 |
| **Read status** | skimmed (abstract, introduction) |

## Narrative

LLM-driven heuristic design (LHD) uses a model to write candidate solvers inside an evolutionary or tree-search loop. The paper finds a measurement flaw in that loop. Most frameworks score each candidate with the parameter values the LLM happened to write. Untuned parameters distort the score, so the ranking of candidates can invert. A genuinely better structure can rank low because its defaults are bad.

The proposed fix, Online Instance Space Analysis (OISA), makes in-the-loop parameter tuning affordable. It profiles the evaluation data as it accumulates and keeps a representative coreset of instances. Across three LHD methods and three tasks, final heuristic quality holds while evaluation cost falls by up to 45.6%. Code is at `https://github.com/QingL2000/OISA`. [TENTATIVE — single source]

**SEO bearing: none.** The domain is algorithm design for optimization tasks. There is no web surface in the paper.

The only general lesson is about **comparison design**, and it is not an SEO result: when you compare candidates, tune each candidate before you rank it, or the ranking measures the defaults and not the structure.

## Snippets

> "We identify a key flaw in this evaluation practice: unoptimized parameters distort the structural fitness evaluation of candidate heuristics, triggering rank inversions that misdirect the search process." [Source: arxiv-2612.11134-enhancing-structural-fitness-evaluation-fidelity.pdf p.1]

> "Experiments across three representative LHD methods spanning three tasks show that OISA consistently maintains final heuristic performance while reducing evaluation costs by up to 45.6%." [Source: arxiv-2612.11134-enhancing-structural-fitness-evaluation-fidelity.pdf p.1]

## Dead Ends

- **No SEO transfer.** The paper studies heuristic search for optimization problems. A rank-inversion caution is a general measurement lesson, not evidence about search, content or citations. Record only.
