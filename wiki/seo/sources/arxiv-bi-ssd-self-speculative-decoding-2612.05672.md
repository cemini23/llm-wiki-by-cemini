---
title: "Bi-SSD — cheap draft subnets inside the target model"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Beyond the Drafting Boundary: Bi-Grained Self-Speculative Decoding via Verifier-Aligned Draft Subnets |
| Authors | Xinxin Zhang, Cheng Ji, Chao Wu (Nanjing University of Science and Technology), Pu Zhao (Northeastern University) |
| arXiv | 2612.05672 |
| Version date | 2026-12-03 |
| Pages | 10 |
| Inbox location | `research to be indexed/seo/arxiv-2612.05672-beyond-the-drafting-boundary-bi-grained-self-spe.pdf` |
| Read status | skimmed (abstract, introduction) |

## Narrative

**No SEO link. This paper is out of scope for this wiki.**

The paper is an inference-speed method for LLMs. In self-speculative decoding, the target model drafts tokens with a shorter internal path, then verifies them against its full self. Most designs shorten that path in depth only, by skipping layers, and keep every retained block at full width.

**Bi-SSD** searches for draft subnets inside the unchanged target model at two grains: blocks and MLP channels. It measures how each candidate part affects the verifier acceptance rate and the real latency, then builds subnets from that evidence. Probe-aware dynamic routing (PADR) picks a subnet per step, and exact batched verification keeps the output distribution of the full model.

The method needs no extra training and adds no separate draft model.

### Why it is not SEO work

The subject is decoding throughput. It does not touch web search, ranking, citations, or content.

The only adjacent interest is cost. A cheaper decoder lowers the price of a pipeline that runs a model over many pages. That is an infrastructure saving, not an SEO finding, and the paper measures no such pipeline.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "We propose training-free bi-grained self-speculative decoding (Bi-SSD), a framework that achieves fine-grained optimization of draft-side computation by searching for verifier-aligned draft subnets within the unchanged target model." [Source: arxiv-2612.05672 p.1]

## Dead Ends

- **Treating "subnet search" as keyword or index search.** It is a structural search over model weights.
