---
title: "SnapIR: Capturing Web Search Over Time (arXiv 2612.18464)"
type: source
related:
  - concepts/retrieval-vs-citation-visibility-geo.md
  - concepts/geo-visibility-measurement.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.18464-snapir-capturing-web-search-over-time.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SnapIR: Capturing Web Search Over Time |
| Authors | Jüri Keller, Alisa Rieger, Timo Breuer, Philipp Schaer |
| Affiliation | TH Köln (Cologne University of Applied Sciences); GESIS — Leibniz Institute for the Social Sciences |
| Type | Preprint, arXiv:2612.18464v1 [cs.IR], 11 Dec 2026, 17 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.18464-snapir-capturing-web-search-over-time.pdf` |
| URL | https://arxiv.org/abs/2612.18464 |
| Pages | 17 |
| Read status | read (abstract, introduction, results, discussion) |

## Narrative

SnapIR is an open-source MIT-licensed Python toolkit and pipeline for collecting and assessing web-search snapshots over time. The seven steps are: fetch information needs (euro|topics debates), generate topics, generate queries, collect SERPs (SerpApi, Google page 1, UK), scrape the referenced pages, assess relevance (human or LLM), and export snapshots.

**Demonstration dataset.** 30 topics over three weeks (snapshot days 0–21; the full collection runs 28 Jul–15 Sep 2026, 2.6 TB, 742 thousand document snapshots and 10.6 thousand SERPs). 10 static topics (TREC Core 2018, 50 queries) and 20 dynamic news topics (100 queries). It captures every SERP component, including AI Overviews (AIOs), Top Stories, Related Questions, Discussions and Forums, and DMCA notices.

**Key results:**
- **AIO prevalence differs by topic type.** AIOs appear in **95.3%** of static-topic SERPs (1,048 of 1,100) but only **18.4%** of dynamic-topic SERPs (390 of 2,114). A median first AIO arrives on day 0 for static queries and day 4 for dynamic queries.
- **AIO citations barely overlap organic rankings.** Mean AIO source-ranking overlap is **0.232** for static topics and **0.162** for dynamic topics. AIO sources average 10.13 (static) and 7.48 (dynamic) distinct sources per overview.
- **Rankings are volatile, more so for dynamic topics.** Organic ranking similarity (RBO, p=0.8) falls from **0.423 at snapshot 1 to 0.201 at snapshot 21** for dynamic topics; static topics hold **0.801 and 0.751**. Creation and deletion rates at snapshot 21 reach **84.4% / 77.8%** dynamic versus **30.8% / 26.4%** static.
- **Pages themselves change.** Mean per-query text-change rate one day later is **10%** static and **19.5%** dynamic.
- **Other components persist differently.** Top Stories appear in **19.7%** of dynamic SERPs and **0.1%** of static SERPs; DMCA messages in **28.8%** dynamic versus **3.1%** static.

**SEO relevance — real, strongest of this batch.** This is not a local-SEO or GBP paper. It is a measurement instrument directly useful to GEO/AEO and SERP tracking. The AIO citation overlap and longitudinal volatility numbers give evidence that a single SERP snapshot misstates visibility, and that AI Overviews rely on a different document set than the organic top 10. The toolkit includes an agent skill and parses AIO citations, news banners, related searches and more.

**Limits.** Sample is 30 topics, snapshot days 0–21, Google UK via SerpApi. `[TENTATIVE]` — author-reported, preliminary. AIO source extraction was incomplete for 18.2% of dynamic and 8.2% of static overviews; source analysis is restricted to extracted cases. Legal limits (German UrhG §60d, GDPR) block open redistribution of the full crawl, so the sample dataset is released under CC licenses in camera-ready form.

## Snippets

> "The results indicate substantial differences in SERP components over time and across topic types." [Source: arxiv-2612.18464-snapir-capturing-web-search-over-time.pdf p.1]

> "AIOs are substantially more frequent for static topics, appearing in 95.3% of static-topic SERPs, compared with 18.4% of dynamic-topic SERPs." [Source: arxiv-2612.18464-snapir-capturing-web-search-over-time.pdf p.8]

> "the mean source-ranking overlap is generally low at 0.162 for dynamic topics and 0.232 for static topics." [Source: arxiv-2612.18464-snapir-capturing-web-search-over-time.pdf p.9]

> "AIOs and the first result page rely on different documents. Furthermore, the overview citations change over time, both at the URL and domain levels." [Source: arxiv-2612.18464-snapir-capturing-web-search-over-time.pdf p.12]
