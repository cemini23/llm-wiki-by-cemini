---
title: "MO-GEPA: Pareto-Aware Multi-Objective Search in Reflective Text Evolution (arXiv 2612.41428)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MO-GEPA: Pareto-Aware Multi-Objective Search in Reflective Text Evolution |
| Authors | Shabnam Hassani, Amin Nikanjam, Soroosh Shahtalebi |
| Affiliation | Huawei Canada, Toronto, Canada |
| Type | Conference paper (AAAI 2027), arXiv:2612.41428v1 [cs.AI], 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf` |
| URL | https://arxiv.org/abs/2612.41428 |
| Pages | 25 |
| Read status | read (abstract, intro, evaluation, results, conclusion) |

## Narrative

MO-GEPA extends GEPA, a reflective prompt optimizer, to multi-objective prompt search. The competing objectives are task accuracy and inference cost. MO-GEPA adds Pareto-aware parent selection over the full non-dominated set and a distance-based diversity archive. Each mutation is still a natural-language reflection on execution feedback. The paper compares the method with MO-CAPO and NSGA-II-PO on three tasks (AG News, GSM8K, Subj) and two open-weight models (Mistral-3.2-24B, Qwen3-30B), for six model–dataset settings.

**Key results:**
- **Front quality.** Across six settings, all three MO-GEPA variants have lower noisy R2 (nR2) and higher optimistic and pessimistic hypervolume than MO-CAPO and NSGA-II-PO in **five** settings. [Source: arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf p.1]
- **Compact archive.** The diversity-aware archive keeps **36% fewer prompts** than the full candidate-pool front, while keeping **99.2%** of that front's training-set hypervolume on average. [Source: arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf p.1]
- **Test non-dominance.** Its selected prompt stays non-dominated on test data in **12 of 18** runs, against 7 for the Pareto-based variant. [Source: arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf p.1]
- **Cost.** The highest-accuracy prompt from a discovered front reaches accuracy within **0.03** of single-objective GEPA at **2.3–9.2× lower** inference cost. [Source: arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf p.1]

**SEO relevance — weak fit for seo-wiki.** This is an automated prompt-optimization paper (cs.AI). "Search" means reflective prompt evolution. It has no web-search, ranking, crawl, or citation surface. A thin method steal exists for teams that tune prompt-based SEO/GEO classifiers under a cost budget. Filed in `seo/` by inbox routing only.

**Limits.** Three small classification/math tasks and two models; within-setting results vary. `[TENTATIVE]` — author-reported.

## Snippets

> "The diversity-aware archive keeps 36% fewer prompts than the full candidate-pool front of the same runs, while preserving nearly the same front quality (99.2% of that front's training-set hypervolume on average)" [Source: arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf p.1]

> "Table 1 shows that MO-GEPA improves the discovered accuracy–cost fronts over prior multi-objective prompt optimizers." [Source: arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.pdf p.5]
