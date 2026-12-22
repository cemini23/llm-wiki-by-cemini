---
title: "PathMark: Structured Encoding and Two-Stage List Decoding for Multi-Bit LLM Watermarking (arXiv 2612.27116)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
  - "@ccc-wiki/concepts/semantic-action-cluster-watermarking.md"
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.27116-pathmark-structured-encoding-and-two-stage-list.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | PathMark: Structured Encoding and Two-Stage List Decoding for Multi-Bit LLM Watermarking |
| Authors | Yupeng Qiu, Han Fang, Ee-Chien Chang |
| Affiliation | National University of Singapore; University of Science and Technology of China |
| Type | Preprint, arXiv:2612.27116v1 [cs.CR], 16 Dec 2026, 23 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.27116-pathmark-structured-encoding-and-two-stage-list.pdf` |
| URL | https://arxiv.org/abs/2612.27116 |
| Pages | 23 |
| Read status | read (abstract, introduction) |

## Narrative

PathMark is a multi-bit LLM watermarking framework for source tracing. It encodes overlapping message-bit groups as successive transitions along a finite-state trellis path, so adjacent transitions share bits and signals. Decoding uses two stages: a list-Viterbi search shortlists candidate complete messages, then a pair-level objective reranks candidates using the reliability of adjacent token pairs. The paper proves the watermark preserves the original LLM sequence distribution and gives false-positive control.

**Key results:**
- Against **16 multi-bit baselines**, PathMark improves complete message recovery rate after paraphrasing by **37.20 percentage points** over the strongest baseline (35.40%).
- On LFQA with Gemma, PathMark recovers **72.60%** of messages after paraphrasing versus **35.40%** for ClockMark (37.20-point gap). On C4, the paraphrasing gains are **37.00 points** with Gemma and **33.00 points** with Llama.
- Robustness to editing: after 30% random deletion, PathMark recovers **93.80–95.20%** of messages across four settings. With half the tokens deleted, it still recovers 30.20–48.00% of messages, more than four times ClockMark in each setting.

**SEO relevance — none.** This is LLM watermarking and cryptographic provenance. It has no web search, ranking, citation, crawl or content surface. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only. Cross-link: @ccc-wiki/concepts/semantic-action-cluster-watermarking.md.

**Limits.** `[TENTATIVE]` — author-reported on two base models (Gemma 2 9B, Llama 3 8B) and two datasets (C4, LFQA). Recovers complete message only when watermark persists through edits; paraphrasing remains hardest.

## Snippets

> "it improves the complete message recovery rate after paraphrasing by 37.20 percentage points over the strongest of 16 baselines." [Source: arxiv-2612.27116-pathmark-structured-encoding-and-two-stage-list.pdf p.1]

> "During decoding, PathMark first exploits this structure to efficiently shortlist complete candidate messages from noisy aggregated observations, avoiding exhaustive search." [Source: arxiv-2612.27116-pathmark-structured-encoding-and-two-stage-list.pdf p.1]

## Dead Ends

**No SEO link.** LLM watermarking for source tracing. No SERP, crawl, ranking or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
