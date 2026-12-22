---
title: "From Relevance to Utility: Yuanbao Search for LLM Agents (arXiv 2612.29115)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.29115-from-relevance-to-utility-yuanbao-search-for-llm.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | From Relevance to Utility: Yuanbao Search for LLM Agents — Rubric-Aligned Retrieval, Ranking, and Selection |
| Authors | Yu Lu, Lixin Zou, Jane Xi, Kailin Jiang, Haiming Xu, Dujun Qing, Yangqi Chen, Hui Xu, Qiaolin Xia, Yi Zhang, Qianwen Ma, Shuang Zeng, Wen Wang, Zuowei Zhu, Anfeng Cheng, Fuyong Zhu, Reeds Li, Hao Wang, Haijin Liang, Haibo Shi |
| Affiliation | Tencent Inc.; Wuhan University |
| Type | Preprint, arXiv:2612.29115v1 [cs.IR], 17 Dec 2026, 29 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.29115-from-relevance-to-utility-yuanbao-search-for-llm.pdf` |
| URL | https://arxiv.org/abs/2612.29115 |
| Pages | 29 |
| Read status | read (abstract, introduction, online experiments) |

## Narrative

Yuanbao Search is Tencent's search engine built for LLM agents rather than human browsing. It unifies retrieval, ranking and document selection under one query-specific rubric that defines document utility and set utility for downstream generation. Components: a rubric-based Labeler, an offline set-level selection teacher, a FineGist compressed ranking memory (~300:1 compression) and an online Gist Selector.

**Key results:**
- **Online A/B on 5% of production traffic over 14 days.** Each component added separately gives GSB lifts of **+1.92%** (utility-aligned retrieval), **+4.89%** (ranking) and **+6.85%** (selection), all p < 0.05. The full pipeline gives **+11.30%** end-to-end answer-quality improvement over the online production baseline.
- Rubric quality: full rubric reaches **79.3%** pairwise agreement with human verdicts; no rubric 68.7%.
- Labeler pairwise ordering (PNR): full method **4.85** vs SFT teacher 4.67 (+4.0%), zero-shot backbone 2.61 (−44.2% vs SFT).
- Retrieval Recall@1K gains: +11.2 to +14.2 across pools.

**SEO relevance — weak fit for seo-wiki; it is really an agentic-search / IR systems paper.** Yuanbao optimizes how a proprietary engine selects a document set for an LLM answer. It has no public web-ranking surface, no crawl/indexability guidance and no citation-visibility measurement. A thin GEO read is that AI-search selection optimizes **set-level utility** for the generator, not position in a human top-10, so classic rank-tracking does not describe it. Treat that as an inference, not a finding. Filed through @concepts/corpus-overflow-out-of-scope.md.

**Limits.** `[TENTATIVE]` — author-reported industrial A/B on one Tencent product; no public benchmark or dataset; component lifts overlap (sum +13.66% vs net +11.30%).

## Snippets

> "Deployed in Yuanbao Search, the pipeline improves end-to-end answer quality by 11.30% over the online production baseline." [Source: arxiv-2612.29115-from-relevance-to-utility-yuanbao-search-for-llm.pdf p.1]

> "Selection provides the largest gain (+6.85%), because set-level supervision directly targets the evidence set passed to the agent, which the end-to-end evaluation measures." [Source: arxiv-2612.29115-from-relevance-to-utility-yuanbao-search-for-llm.pdf p.23]

## Dead Ends

**Weak SEO fit.** Tencent agentic-search pipeline. No SERP, crawl, ranking-factor or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
