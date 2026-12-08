---
title: "Refining noisy textual modifiers for cultural heritage composed image retrieval (arXiv 2612.11049)"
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
| **Title** | Refining Noisy Textual Modifiers for Cultural Heritage Composed Image Retrieval with Multimodal Large Language Models |
| **Authors** | Fan Xu, Luis A. Leiva (University of Luxembourg) |
| **arXiv** | 2612.11049 |
| **Filename** | `arxiv-2612.11049-refining-noisy-textual-modifiers-for-cultural-he.pdf` |
| **Location** | `research to be indexed/seo/arxiv-2612.11049-refining-noisy-textual-modifiers-for-cultural-he.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 20 |
| **Read status** | skimmed (abstract, introduction) |

## Narrative

Composed Image Retrieval (CIR) takes a reference image plus a text modifier and returns target images. EUFCC-CIR is the only cultural-heritage CIR dataset, and its modifiers come from a fixed template. Many modifiers therefore describe changes that the images do not show. The authors use a multimodal LLM to rewrite each modifier: compare the reference image with up to three true targets, write the smallest clear shared change, then review outliers.

**Findings.** The rewritten modifiers alone give the strongest retrieval on both in-distribution and out-of-distribution splits, across three runs. Simulated typing corruptions have only a small effect on performance. Code and the refined dataset are at `https://github.com/StevenXuf/RefinedGLAM4CIR`. [TENTATIVE — single source]

### Why this is adjacent to SEO, and where it stops

The transferable claim is narrow and useful: **the text attached to an image governs image retrieval, and weak text is a ground-truth defect, not only a model defect.** That is the same failure class as thin or templated alt text on product and collection pages.

Two limits keep this out of the tactics layer. The retrieval is gallery search inside a dataset, not web image search. The evaluation has no SERP, no click data and no crawl. Use the result as a diagnostic habit: before you blame the model, check whether the description is true of the image. Do not cite it as a ranking finding.

## Snippets

> "We find that generated modifiers alone achieve the strongest performance on both in-distribution and out-of-distribution test splits across three runs, indicating better alignment with the reference and target images." [Source: arxiv-2612.11049-refining-noisy-textual-modifiers-for-cultural-he.pdf p.1]

> "We further find that typing corruptions usually have a small impact on performance." [Source: arxiv-2612.11049-refining-noisy-textual-modifiers-for-cultural-he.pdf p.1]

> "Such inconsistencies can obscure whether a retrieval failure arises from an ineffective model or a defective ground-truth." [Source: arxiv-2612.11049-refining-noisy-textual-modifiers-for-cultural-he.pdf p.2]
