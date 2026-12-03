---
title: "HPD — hierarchy-preserving diffusion for generative recommendation"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Bidirectional Across Items, Sequential Within IDs: Hierarchy-Preserving Masked Discrete Diffusion for Generative Recommendation |
| Authors | Katherine Tieu, Dongqi Fu, Si Zhang, Hanqing Zeng, Chenglin Wei, Yinglong Xia, Hong Li, Jingrui He (Meta; UIUC) |
| arXiv | 2611.37093 [cs.AI] |
| Version date | 2026-11-27 |
| Pages | 15 |
| Inbox location | `research to be indexed/seo/arxiv-2611.37093-bidirectional-across-items-sequential-within-ids.pdf` |
| Read status | skimmed (first 8 pages) |

## Narrative

**No SEO link. This paper is a product recommender system, not a search system.**

The paper studies **generative recommendation**. A model encodes each item as a short sequence of **semantic IDs** (SIDs). It then predicts the SID of the next item a user will open.

Under residual quantization, an SID is a coarse-to-fine description. The first code names a coarse region of the item-embedding space. Each later code encodes the residual left by the codes before it.

Most SID recommenders use an autoregressive language model. That model predicts one token at a time, left to right. The order suits the inside of one SID. But the same left-to-right rule is also applied between different items, where it has no need.

The authors propose **Hierarchy-Preserving Diffusion (HPD)**. It is a masked discrete diffusion formulation with two levels:

1. **Across SIDs** — full self-attention, so the model sees the whole interaction sequence.
2. **Within one SID** — prefix-independent masking, so every corrupted sequence keeps an observed prefix and masks only the suffix.

A training pipeline first tunes only the new SID-token embeddings and output weights while the backbone stays fixed. It then tunes all parameters jointly. A catalog-constrained beam search decodes each target SID from coarse to fine.

### Reported results

The study compares two autoregressive/diffusion model pairs at the same size: Qwen3-8B against LLaDA-8B-Base, and Qwen2.5-7B against Dream-7B-Base. It uses three Amazon domains: Industrial and Scientific, Office Products, and Baby Products.

- HPD beats its matched autoregressive model on Hit Rate and NDCG at every evaluated cutoff.
- In the 8B LLaDA comparison, HPD is best or tied-best in all 18 reported metric–domain combinations.
- HPD beats the SID-token-only ablation on every metric for Dream-7B-Base on Industrial and Scientific, and for LLaDA-8B-Base on Baby Products.

### Why it is not SEO work

The task is next-item recommendation on a product catalog. It ranks items for one user from that user's own history. It does not rank pages for a query. It does not model citations, crawlers, or answer engines. The relation to search is only the shared word "retrieval" inside generative recommenders.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "Generative recommendation represents items as hierarchical semantic IDs (SIDs) and models next-item prediction as sequence generation." [Source: arxiv-2611.37093 p.1]

> "In the 8B LLaDA comparison, HPD obtains the best or tied-best score across all 18 reported metric–domain combinations." [Source: arxiv-2611.37093 p.1]

## Dead Ends

- **Reading "retrieval" here as web retrieval.** In this paper retrieval means fetching catalog items for one user, not fetching documents for a query.
