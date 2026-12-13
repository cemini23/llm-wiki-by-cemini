---
title: "Can coding agents build search engines? — Search-Engine Bench (arXiv 2612.16984)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
read_status: read
maturity: draft
updated: 2026-12-13
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Can Coding Agents Build Search Engines? |
| **Authors** | Jianlyu Chen, Bingyu Yan, Haoran Jin, Niklas Muennighoff, Jianjin Zhang, Nan Wang, Jiahao Wang, Lei Xiong, Siqi Bao, Chaozhuo Li, Qiwei Ye, Defu Lian, Zheng Liu (USTC; BAAI; Stanford; CAS; RUC; HKUST; PolyU) |
| **Type** | arXiv:2612.16984v1 [cs.IR], 10 Dec 2026 |
| **Location** | `research to be indexed/seo/arxiv-2612.16984-can-coding-agents-build-search-engines.pdf` |
| **URL** | https://arxiv.org/abs/2612.16984 |
| **Retrieved** | 2026-12-13 |
| **Read status** | read (abstract + introduction) |

## Narrative

The paper introduces **Search-Engine Bench**, a benchmark of 47 tasks for coding agents that build and optimize search engines. Tasks cover pipeline building and tuning, backbone model training, multimodal search and retrieval-augmented generation setup. Each task splits interactive development on public validation data from isolated evaluation on private held-out queries.

Results across 14 agent configurations:

- Best score is **52.7%** (Claude Fable 5.2 with Claude Code).
- Every other configuration is below 50%.
- Every open-weight model is below 30%.

The stated failure modes are task adaptation, the quality-latency-resource trade-off, weak use of validation feedback, and poor generalization to unseen queries. `[TENTATIVE]` Author-reported.

### Judgement

This is information-retrieval engineering. It measures whether an agent can build a retrieval system. It says nothing about how pages rank, how crawlers see a site, how citations form in AI answers, or how a local business improves visibility. The word "search" is the only overlap.

There is one distant read for the GEO lane: agents that build retrieval stacks will shape what answer engines can retrieve. That is an inference, not a finding in the paper. Do not cite it as SEO evidence.

## Snippets

> "although coding agents can produce executable solutions on most runs, substantial limitations remain in adapting to task-specific requirements, balancing search quality against latency and resource constraints, effectively leveraging validation feedback, and generalizing to unseen queries" [Source: arxiv-2612.16984-can-coding-agents-build-search-engines.pdf p.1]

## Dead Ends

**No SEO link.** Benchmark for autonomous search-engine development. No SERP, crawl, ranking or citation surface. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.
