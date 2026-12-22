---
title: "WebSearchActions: Harnessing Site Search Endpoints for Agentic and Federated Search (arXiv 2612.26861)"
type: source
related:
  - concepts/schema-markup-local.md
  - concepts/agent-ready-website-local-bm.md
  - "@ccc-wiki/concepts/agent-first-web-framework.md"
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | WebSearchActions: Harnessing Site Search Endpoints for Agentic and Federated Search |
| Authors | Michael Dinzinger, Saber Zerhoudi, Michael Granitzer |
| Affiliation | University of Passau; Interdisciplinary Transformation University Austria (IT:U), Linz |
| Type | Preprint, arXiv:2612.26861v1 [cs.IR], 16 Dec 2026, 3 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.pdf` |
| URL | https://arxiv.org/abs/2612.26861 |
| Pages | 3 |
| Read status | read (full paper) |

## Narrative

WebSearchActions turns the `SearchAction` markup that websites declare in schema.org into a registry of site-search endpoints that LLM agents can select and call for federated search over the open web. It builds from the 2024 Web Data Commons `SearchAction` release (October 2024 Common Crawl): 10,081,308 records de-duplicated to **7,941,993 declared endpoints on 6,713,767 domains**; a validated core of **130,484** sites with a working, annotated endpoint. It also releases a 586-query site-selection benchmark and a public search service (MCP server, REST API, agent skill).

**Key results:**
- **63.1%** of random sites (95% CI [62.7, 63.6]) and **53.3%** of popular sites have a working declared endpoint (Table 1). The largest failure cause is robots.txt being unreachable or disallowing the search URL.
- **Coverage gap:** on average **64%** (95% CI 56–71%) of a site's own top-10 search results are missing from Brave web search restricted to that site (60% with LLM-written queries in the site's language).
- **Site-selection benchmark** (583 scored queries): LLM reranker **nDCG@10 0.669** vs dense 0.503, BM25 0.276, popularity 0.193 (p < 0.001 per step).
- LLM site annotations matter: replacing them with raw homepage text lowers rerank nDCG@10 by **0.079–0.088**; query-based sampling lowers it by 0.147–0.180.

**SEO relevance — real, and the second genuine SEO paper in this batch.** This is technical SEO at the schema.org layer. `WebSite` + `SearchAction` markup was the sitelinks-search-box signal, and Google removed that feature in November 2024 — but the markup remains on the web. The paper shows it now functions as an **agent-search discovery surface**: 7.9M declared endpoints and 130k validated working ones, and site search finds content a general engine misses (64%). For a local business, a working site-search URL is a cheap, machine-readable action surface for AI agents, alongside the `LocalBusiness`/`Service` schema already documented in @concepts/schema-markup-local.md. It also feeds @concepts/agent-ready-website-local-bm.md ("can an agent act on it").

**Limits.** `[TENTATIVE]` — author-reported. Only **1.6%** of declared sites are validated; coverage gap measured on one engine (Brave); Common Crawl/WDC bias toward English; LLM-written annotations and generated queries are not all human-checked. Google sitelinks search box is retired, so the SEO payoff is agent discovery, not Google SERP sitelinks.

## Snippets

> "on average, 64% of a site’s own top-10 search results are missing from Brave web search restricted to that site." [Source: arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.pdf p.1]

> "Google used this markup for its sitelinks search box and removed that feature in November 2024 [9], but the markup remains on the web" [Source: arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.pdf p.1]

> "We also release a benchmark for site selection, the federated-search task of choosing the right site for an information need, with 586 queries and validated LLM relevance labels. On it, an LLM reranker reaches an nDCG@10 of 0.669, while the word-matching baseline BM25 reaches only 0.276." [Source: arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.pdf p.1]

> "We validate and describe only 1.6% of the declared sites" [Source: arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.pdf p.4]

## Dead Ends

- **Not a Google ranking lever.** The sitelinks search box is gone since November 2024. Do not present `SearchAction` as a classic rich-result play.
- **Keep it as an agent-action layer.** Market it as a low-cost machine-readable endpoint for agents, not a ranking factor. `[TENTATIVE]`
