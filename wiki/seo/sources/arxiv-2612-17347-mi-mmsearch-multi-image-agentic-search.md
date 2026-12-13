---
title: "MI-MMSearch — multi-image benchmark for multimodal agentic search (arXiv 2612.17347)"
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
| **Title** | MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search |
| **Authors** | Kartik Narayan, Tian Cao, Zhen Yang, Peng Zhou, Vishal M. Patel, Lunbo Xu, Xiaohui Tao, Zhe Gan (Johns Hopkins; Apple) |
| **Type** | arXiv:2612.17347v1 [cs.CV], 10 Dec 2026 |
| **Location** | `research to be indexed/seo/arxiv-2612.17347-mi-mmsearch-multi-image-vision-centric-benchmark.pdf` |
| **URL** | https://arxiv.org/abs/2612.17347 |
| **Retrieved** | 2026-12-13 |
| **Read status** | read (abstract + introduction) |

## Narrative

MI-MMSearch is a benchmark for multimodal agents that answer questions by searching with several images.

- 339 questions in 1-image, 2-image and 3-image settings.
- Each image points to a different entity. The agent must resolve each entity, then combine the evidence across images and external sources.
- The tasks are built so neither a single-image shortcut nor a text-only shortcut works.
- State-of-the-art multimodal search agents degrade as the number of images rises. The stated failures are cross-image grounding, planning and multimodal tool use.

### Judgement

This is multimodal retrieval and agent evaluation. It measures how well an agent reasons over images and calls search tools. It does not study how a page ranks, how a site is crawled, how a business is cited, or how an AI answer selects sources. The overlap is the word "search".

One narrow read for the GEO lane: if answer engines move to multi-image reasoning, then image assets become distinct evidence inputs. The paper does not test that. Do not cite it as SEO evidence.

## Snippets

> "The evaluations of state-of-the-art multimodal search agents on our benchmark reveals significant performance degradation as image cardinality increases, exposing failures in cross-image grounding, planning, and multimodal tool use." [Source: arxiv-2612.17347-mi-mmsearch-multi-image-vision-centric-benchmark.pdf p.1]

## Dead Ends

**No SEO link.** Benchmark for multimodal agentic search over images. No SERP, crawl, ranking or citation surface. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.
