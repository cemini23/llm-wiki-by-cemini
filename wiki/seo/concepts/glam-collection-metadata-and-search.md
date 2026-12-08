---
title: GLAM Collection Metadata and Search — Entity Extraction and Query Text
type: concept
related:
  - sources/arxiv-archaeo-ner-greek-2612.07830.md
  - sources/arxiv-refining-noisy-textual-modifiers-cir-2612.11049.md
updated: 2026-12-08
maturity: draft
---

## Raw Concept

Opened on the 2026-12-08 ingest, from two papers on cultural heritage collections: one extracts entities from Greek archaeological texts, one repairs the text that drives image retrieval. The page exists so that catalogue and collection work has a home, and so that it does not get confused with web SEO tactics.

## Narrative

Galleries, libraries, archives and museums (GLAM) hold records that users must find. Two text layers decide whether they do.

| Layer | Job | Failure mode | 2026-12-08 source |
|---|---|---|---|
| **Extraction** | Turn prose into typed fields (artefact, period, context, material) | Term variation: one name for many concepts, many names for one concept | @sources/arxiv-archaeo-ner-greek-2612.07830.md |
| **Query text** | State the change the user wants, next to a reference image | Template text that is not true of the image; retrieval failure blamed on the model | @sources/arxiv-refining-noisy-textual-modifiers-cir-2612.11049.md |

### What both papers say in common

1. **The text is part of the system.** A weak record produces a weak result even with a strong model. The CIR paper names the defect "a defective ground-truth", not a model error.
2. **A small supervised model can beat a prompted LLM on a narrow vocabulary.** SpanMarker and GLiNER2 score 0.75 to 0.78 micro-F1; eight prompted LLMs stay at or below 0.66 on the same Greek corpus. Test a trained tagger before a prompt chain.
3. **Typing noise is not the main problem.** Simulated character and spacing corruptions change retrieval scores little. Wrong meaning costs more than a misspelling.

### Relation to SEO — adjacent, not the same

The shared mechanism is that **clear, typed, true attributes make a record findable**. That mechanism is the same one that underlies structured data and entity clarity on the open web.

The differences are large and they bound the claim:

- The corpora are closed (99 documents; one image dataset). There is no crawler, no index, no SERP and no click data.
- Neither paper measures ranking, citation or traffic. Neither is a GEO or AEO study.
- Do not cite either paper as evidence that a change will move a web ranking. Cite them as evidence about record quality and extraction method.

### Practical use

- **Collection or catalogue clients.** Audit the vocabulary first. Where a controlled list exists, try a supervised span model and measure exact-match F1 before you try a prompt.
- **Image-led pages.** Check that each caption or modifier is true of the image. Fix the description before you blame the search model.
- **Image alt text.** The CIR result supports the general habit. It does not set a length, a keyword rule or a ranking expectation.

## Snippets

> "These linguistic phenomena reduce the effectiveness of simple keyword-based search and create a need for methods capable of identifying and classifying archaeological concepts in context." [Source: arxiv-2612.07830-archaeo-ner-greek-a-dataset-and-benchmark-for-en.pdf p.1]

> "Such inconsistencies can obscure whether a retrieval failure arises from an ineffective model or a defective ground-truth." [Source: arxiv-2612.11049-refining-noisy-textual-modifiers-for-cultural-he.pdf p.2]
