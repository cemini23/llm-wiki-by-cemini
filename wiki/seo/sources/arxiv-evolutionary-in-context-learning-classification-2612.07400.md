---
title: "Evolutionary in-context learning for tabular classification with LLMs (arXiv 2612.07400)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Evolutionary In-Context Learning for Classification with Large Language Models |
| **Authors** | María Peñasco, Fernando Jiménez (University of Murcia) |
| **arXiv** | 2612.07400 |
| **Filename** | `arxiv-2612.07400-evolutionary-in-context-learning-for-classificat.pdf` |
| **Location** | `research to be indexed/seo/arxiv-2612.07400-evolutionary-in-context-learning-for-classificat.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 27 |
| **Read status** | skimmed (abstract, introduction) |

## Narrative

The paper evolves two things at once for LLM classification: the natural-language task instruction, and the set of few-shot demonstrations. A hybrid genome holds a text instruction plus a binary mask over labelled examples. LLM-driven operators mutate the text; binary operators mutate the example subset. Fitness caching and batch classification keep the cost down.

**Result.** On tabular classification under nested cross-validation, the method is competitive with seven conventional classifiers in some settings and worse in others. The authors call it a first step, not a win. [TENTATIVE — single source]

**SEO bearing: none.** This is a machine-learning method for tabular prediction. Tabular classification has no relation to crawl, index, rank, citation or content quality. The only loose analogy is that prompt wording changes model output, which every sourced GEO paper in this wiki already establishes with web-specific evidence.

## Snippets

> "LLM-driven semantic variation operators evolve the classification instructions, while conventional binary variation operators evolve the subset of labeled examples." [Source: arxiv-2612.07400-evolutionary-in-context-learning-for-classificat.pdf p.1]

> "The experimental results reveal both the potential and the current limitations of the approach, achieving competitive predictive performance in some experimental settings while remaining inferior to conventional classifiers in others." [Source: arxiv-2612.07400-evolutionary-in-context-learning-for-classificat.pdf p.1]

## Dead Ends

- **No SEO transfer.** No web corpus, no retrieval, no ranking, no publisher surface. The paper is a classification-method study. Record only.
