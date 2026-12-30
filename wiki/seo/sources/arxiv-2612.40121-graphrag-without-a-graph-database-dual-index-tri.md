---
title: "GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine (arXiv 2612.40121)"
type: source
related:
  - concepts/retrieval-vs-citation-visibility-geo.md
  - concepts/passage-evidence-screening-geo.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine |
| Authors | Yeongji Noh, Mintae Kim, Youngsub Han, Byoung-Ki Jeon, Sangyeob Lee |
| Affiliation | LG Uplus, Seoul, South Korea |
| Type | Preprint, arXiv:2612.40121v1 [cs.CL], 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf` |
| URL | https://arxiv.org/abs/2612.40121 |
| Pages | 17 |
| Read status | read (abstract, intro, results, conclusion, limitations) |

## Narrative

The paper tests whether LLM-extracted (subject, relation, object) triplets can live in a second index of an existing text-search engine. The index uses the same hybrid pipeline as text: BM25, dense retrieval, and a reranker. No graph database and no traversal algorithm are used. The main finding is that **delivery form decides the gain**. Folding the same verbalized triplets into document bodies lowers retrieval below the text-only baseline. Indexing them separately, with per-index quotas and a document-id union, raises recall.

**Key results:**
- **Industrial corpus (26K Korean customer-support documents; 762-query gold set).** The separate dual index raises recall@10 by **+9.1pp**. [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1]
- **Answer accuracy.** It rises **+4.6pp** on average over four GPT-5.1 runs (+2.4 to +7.1pp, all positive), at **+0.3–0.9%** retrieval latency. Six open-weight runs average **+3.9pp** (sign test p=0.13). [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1, p.4]
- **Token-matched control.** The second index gains on four of five corpora and loses on ESCI (**−0.69pp**); the authors say the cause of the gain size is not yet known. [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1]
- **Against HippoRAG2.** On MultiHop-RAG, with the same answer LLM and reranker, the dual index leads end-to-end by **+1.82pp** and **+4.83pp** with two answer LLMs. On HotpotQA there is no end-to-end gain, as retrieval is near saturated. [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1]

**SEO relevance — real, and the strongest fit in this batch.** This is not a local-SEO paper. It is a retrieval-architecture paper for AI answer engines. It bears directly on GEO/AEO: the documents an AI answer cites are chosen by the hybrid retriever, and document structure (chunk body vs. separate structured-fact index) changes which evidence is retrieved. The finding that inline triplets hurt while a separate index helps supports the wiki rule that page structure and extractability affect retrieval visibility. See @concepts/retrieval-vs-citation-visibility-geo.md and @concepts/passage-evidence-screening-geo.md.

**Limits.** Offline feasibility study on a fixed snapshot; not deployed to live traffic. The token-matched control is mixed, and the paper states it does not yet know what determines the gain size. `[TENTATIVE]`.

## Snippets

> "inlining the identical verbalized triplets into document bodies lowers retrieval below the text-only baseline, while indexing them separately raises recall@10 by +9.1pp on a 762-query gold set." [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1]

> "On the industrial corpus, answer accuracy rises +4.6pp on average over four GPT-5.1 runs (+2.4 to +7.1pp, every run positive), at +0.3–0.9% retrieval latency." [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1]

> "we do not yet know what determines the size of the gain." [Source: arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.pdf p.1]
