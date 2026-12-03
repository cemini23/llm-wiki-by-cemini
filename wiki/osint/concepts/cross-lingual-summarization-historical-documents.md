---
title: Cross-lingual summarization of historical documents with LLMs
type: concept
maturity: draft
related:
  - sources/arxiv-histxls-cross-lingual-historical-summarization-2611.37746.md
updated: 2026-12-03
---

## Raw Concept

Question this page answers: can an LLM turn medieval Latin charters into standardized one-sentence German summaries, and which method wins?

Source: `@sources/arxiv-histxls-cross-lingual-historical-summarization-2611.37746.md`.

## Narrative

### The task

The Bavarian Academy of Sciences is editing about 2,600 medieval Latin charters of Emperor Frederick II. Each needs a Kopfregest: a single-sentence German summary with an issuer-verb-recipient structure that follows diplomatic rules. Only about 1,700 are published; the work needs scarce Latin scholarship.

### What makes it hard

- Small training set: about 1,700 charter-summary pairs.
- Orthographic variation across scribes, regions and periods; modern tokenizers fragment medieval Latin.
- A fixed output form that ROUGE and BLEU cannot score.
- Low-resource, cross-lingual, abstractive and constrained at once.

### What wins

A finetuned Qwen2.5-72B scores best overall. A finetuned 8B model beats the strongest 70B few-shot result. Guideline-explicit few-shot prompting stays competitive for large models but fails for small ones. Finetuned 3B-8B models run on consumer hardware as draft generators under expert review.

### What loses

Modular translate-then-summarize pipelines do much worse, because a first-stage translation error propagates and the second stage never sees the source. This is a clean data point for using one end-to-end pass on lossy cross-lingual tasks.

### Evaluation design

The authors build a composite score in [0,1] from 14 metrics across five equally weighted categories, plus an LLM-as-a-Judge to check the diplomatic rules that surface metrics miss. That design is reusable wherever the target output has a fixed form.

### Limit

This is one corpus in one language pair. The finding that modular pipelines lose may not hold where a strong bilingual translation stage exists. `[TENTATIVE]` for generalisation.
