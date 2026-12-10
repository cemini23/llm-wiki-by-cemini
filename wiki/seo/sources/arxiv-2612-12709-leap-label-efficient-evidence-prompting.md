---
title: "LEAP — two-stage label recall for large label spaces (arXiv:2612.12709)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
read_status: skimmed
maturity: draft
created: 2026-12-10
updated: 2026-12-10
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | LEAP: Label-Efficient Evidence-Augmented Prompting for Annotation-Scarce Large-Label-Space In-Context Learning |
| Authors | Ruixuan Sun, Fausto Giunchiglia, Yingji Li, Rui Song, Hao Xu (Jilin University + University of Trento) |
| Type | arXiv:2612.12709v1 [cs.AI], 14 pages; AAAI 2027 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.12709-leap-label-efficient-evidence-augmented-promptin.pdf` |
| URL | https://arxiv.org/abs/2612.12709 |
| Retrieved | 2026-12-10 |
| Read status | skimmed (abstract, introduction) |

## Narrative

LEAP addresses classification when the label space is large (28 to 451 labels) and labeled examples are scarce. Its claim is that a single-stage decision over the full label space creates too much label competition. It splits the task in two:

1. **Query-Label Matching Retriever (QLMR)** scores query-label pairs and recalls a compact candidate label set with high gold-label coverage.
2. **In-context classification inside the reduced set**, with retrieved demonstrations and label cards as label-level evidence.

Across seven datasets and eight LLMs, the reported accuracy gain is 1.79 to 3.52 points over the strongest baselines `[TENTATIVE]`.

**Why it looks adjacent to SEO.** "Retrieve a shortlist first, then discriminate" resembles query fan-out, intent classification, and taxonomy mapping. The word "evidence" in the title also resembles evidence-augmented answer generation.

**Why the link does not hold.** This is a text classification method, not a search or citation method. The retriever scores the query against label names, not against documents or the web. The output is a label, not a page, a snippet or a citation. No claim is made about discovery, ranking, or generated content.

A content team could use the pattern to map a keyword to a taxonomy bucket. That is an internal operations use, not an SEO mechanism, and no shipped Cemini tool needs it now.

### Verdict

**Dead End for SEO.** It is an in-context-learning classification method. It has no honest search, retrieval, citation or content-audit application.

## Snippets

> "LEAP first localizes a compact candidate label set and then performs semantic boundary refinement within the reduced search space." [Source: arxiv-2612.12709 p.1]

## Dead Ends

- **No web retrieval.** QLMR scores query-label pairs, not query-document pairs.
- **No measurement surface.** Accuracy on seven classification datasets says nothing about crawl, rank or citation.
- **The transferable pattern is generic.** Recall-then-discriminate is a standard two-stage design.
