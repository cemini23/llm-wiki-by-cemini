---
title: "Archaeo-NER-Greek — a dataset and benchmark for entity extraction in Greek archaeological texts (arXiv 2612.07830)"
type: source
related:
  - concepts/glam-collection-metadata-and-search.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Archaeo-NER-Greek: A Dataset and Benchmark for Entity Extraction in Archaeological Texts |
| **Authors** | Stavroula Alexandropoulou (National and Kapodistrian University of Athens), Prokopis Prokopidis (Athena Research Center) |
| **arXiv** | 2612.07830 |
| **Filename** | `arxiv-2612.07830-archaeo-ner-greek-a-dataset-and-benchmark-for-en.pdf` |
| **Location** | `research to be indexed/seo/arxiv-2612.07830-archaeo-ner-greek-a-dataset-and-benchmark-for-en.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 17 |
| **Read status** | skimmed (abstract, introduction, related work) |

## Narrative

The paper releases the first manually annotated Named Entity Recognition (NER) dataset for **Modern Greek archaeological texts**. The corpus has 1,464 sentences and 5,126 entities from 99 publications, reports and catalogue descriptions. It uses eight domain categories, including ARTEFACT, CONTEXT and PERIOD. Double annotation of 195 sentences gives 0.89 micro-F1 agreement.

**Result.** Four supervised models reach 0.75 to 0.78 micro-F1 on mention-level exact match. SpanMarker is best at 0.78; GLiNER2 is 0.77. Eight open-weight LLMs under zero-shot and few-shot prompting stay at or below 0.66. [TENTATIVE — single source]

The paper's own motivating problem is the one that matters here: **terminological variation breaks keyword search**. One term can name several concepts, and one concept can carry several names. The Greek example is `Geometric`, which names a shape and also a period. The authors propose entity extraction as the first step to structure a large text collection.

### Why this is adjacent to SEO, and where it stops

| Shared mechanism | Not shared |
|---|---|
| Entity extraction from prose into typed fields | No crawler, no index, no ranking |
| Term variation defeats literal string match | No SERP, no click data, no query log |
| Record quality drives findability | No web corpus; the corpus is 99 documents |

The honest use is as **precedent**: on a narrow domain vocabulary, a small supervised span model beats a prompted LLM. If a client collection has a controlled vocabulary, test a supervised tagger before a prompt chain.

## Snippets

> "Different expressions may refer to the same archaeological concept, while a single term may have multiple meanings." [Source: arxiv-2612.07830-archaeo-ner-greek-a-dataset-and-benchmark-for-en.pdf p.1]

> "The supervised models reach 0.75–0.78 micro-F1 (SpanMarker 0.78, GLiNER2 0.77), outperforming all evaluated LLMs (≤0.66)." [Source: arxiv-2612.07830-archaeo-ner-greek-a-dataset-and-benchmark-for-en.pdf p.1]
