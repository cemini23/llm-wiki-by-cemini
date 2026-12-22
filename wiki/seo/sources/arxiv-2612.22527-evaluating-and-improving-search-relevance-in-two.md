---
title: "Evaluating and Improving Search Relevance in Two-sided Marketplaces with Human-Aligned Multimodal LLMs (arXiv 2612.22527)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.22527-evaluating-and-improving-search-relevance-in-two.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Evaluating and Improving Search Relevance in Two-sided Marketplaces with Human-Aligned Multimodal LLMs |
| Authors | David Blincoe, Oriane Cavrois, Yuqing Zhang, Orson Adams, Susan Liu, Congzhe Su |
| Affiliation | Etsy, Inc. (Brooklyn, NY) |
| Type | Conference paper (SIGIR-AP 2026), arXiv:2612.22527v1 [cs.IR], 14 Dec 2026, 10 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.22527-evaluating-and-improving-search-relevance-in-two.pdf` |
| URL | https://arxiv.org/abs/2612.22527 |
| Pages | 10 |
| Read status | read (abstract, results, conclusion) |

## Narrative

Etsy's production system for semantic search relevance. An LLM annotator is aligned to expert relevance judgments (few-shot curated examples, chain-of-thought, self-consistency) and labels listings. A multimodal offline teacher is trained on those labels plus rationales, then distilled into a low-latency three-tower student for retrieval-stage filtering.

**Key results:**
- LLM annotator macro F1 **0.730** with the full prompt; removing image information lowers it to **0.716**, removing extended text to **0.722**.
- Offline teacher macro F1 rises from **0.690 to 0.714** with images; rationale supervision adds to **0.714** (post-label) versus **0.696** without rationales.
- Online student runs at **<25 ms p90** model latency and **<250 ms** end-to-end serving.
- Live A/B retrieval filtering reduces irrelevant listings by **7.2% relative** on U.S. organic traffic and **11%** international (p < 0.001), and **17% relative** on page 1 of Ads (p = 0.008). Ads conversion rate rises **+0.67%** (p = 0.01).
- Passing student scores to the Ads ranker lifts gross merchandise sales **+0.45%** (p = 0.024) and Ads CVR **+0.47%** (p = 0.018).

**SEO relevance — weak fit for seo-wiki; it is really an e-commerce IR / RecSys paper.** It concerns internal marketplace search over Etsy listings, not web crawling, Google ranking, GBP, local pack or AI-engine citations. The generic lesson (LLM relevance judges aligned to experts; visual signals help borderline cases) is tangential to GEO content evaluation, but the paper makes no SEO claim. Filed through @concepts/corpus-overflow-out-of-scope.md.

**Limits.** `[TENTATIVE]` — author-reported industrial A/B. The online relevance metric is teacher-agreement, not blind human judgment; the golden set was reused during prompt iteration; A/B results had no blind human assessors.

## Snippets

> "incorporating image features improved macro F1 from 0.690 to 0.714, with consistent gains across all relevance classes." [Source: arxiv-2612.22527-evaluating-and-improving-search-relevance-in-two.pdf p.7]

> "Deployed as a retrieval filter, the student model significantly reduced irrelevant listings in organic search, by 7.2% relative on U.S. traffic and 11% on international traffic (p < 0.001), and on page 1 of Ads, by 17% relative (p = 0.008)." [Source: arxiv-2612.22527-evaluating-and-improving-search-relevance-in-two.pdf p.9]

> "yielding a +0.67% lift in Ads conversion rate (CVR) (p = 0.01)." [Source: arxiv-2612.22527-evaluating-and-improving-search-relevance-in-two.pdf p.9]

## Dead Ends

**Weak SEO fit.** Etsy internal product-search relevance. No SERP, crawl, citation or local-search surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
