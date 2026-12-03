---
title: "HistXLS: cross-lingual text summarization of historical documents (arXiv 2611.37746)"
type: source
related:
  - concepts/cross-lingual-summarization-historical-documents.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | HistXLS: Cross-Lingual Text Summarization of Historical Documents |
| Author | Matthias Schöffel, Marco Zeulner, Matthias Aßenmacher, Esteban Garcés Arias |
| Type | arXiv preprint, cs.CL |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2611.37746-histxls-cross-lingual-text-summarization-of-hist.pdf` |
| Retrieved | 2026-12-03 |
| Pages | 21 |
| Read status | read (abstract, intro, research questions) |
| arXiv | 2611.37746v1, 27 Nov 2026 |

## Narrative

### Task

The Bavarian Academy of Sciences is editing about 2,600 medieval Latin charters issued by Emperor Frederick II (1194-1250). Each charter needs a Kopfregest: a standardized single-sentence German summary that follows strict diplomatic rules. Writing them needs senior Latin scholars and is a bottleneck. Only about 1,700 of the 2,600 charters are published, with 14 years of the reign still unprocessed. [Source: arXiv 2611.37746 p.1-2]

### What is hard

Three problems stack. Training data is small: about 1,700 charter-summary pairs. Medieval Latin has strong orthographic variation across scribes, regions and periods, and modern tokenizers fragment its vocabulary into character-level units. The output form is constrained: one sentence, issuer-verb-recipient structure, plus diplomatic conventions. Standard ROUGE and BLEU cannot measure adherence to those conventions. [Source: arXiv 2611.37746 p.2]

### Method compared

The paper compares few-shot prompting, modular translate-then-summarize pipelines, and parameter-efficient end-to-end finetuning across encoder-decoder and decoder-only models from 0.3B to 72B parameters. It builds an evaluation framework that aggregates 14 metrics across five equally weighted categories into a composite score in [0,1], and uses an LLM-as-a-Judge to check diplomatic rules that surface metrics miss. [Source: arXiv 2611.37746 p.1]

### Findings

- A finetuned Qwen2.5-72B gives the best overall score.
- A finetuned 8B model beats the strongest 70B few-shot result.
- Guideline-explicit few-shot prompting stays competitive for large models but fails for small ones.
- Modular pipelines do much worse: a first-stage error propagates irreversibly, because the second stage never sees the source.
- Finetuned 3B to 8B models run on consumer hardware and work as draft generators under expert review. [Source: arXiv 2611.37746 p.1]

### Read for the workspace

The result is a clean data point against modular pipelines for lossy cross-lingual tasks: pay the cost of one end-to-end pass rather than chain a translator to a summarizer. The composite-metric plus judge design is also reusable wherever the target output has a fixed form that n-gram overlap cannot score.
