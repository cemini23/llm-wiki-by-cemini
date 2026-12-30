---
title: "Word and Line Consistency in Handwriting Recognition Across Two Model Families (arXiv 2612.43198)"
type: source
related:
  - concepts/htr-spelling-preservation-consistency.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Word and Line Consistency in Handwriting Recognition Across Two Model Families |
| Authors | Maxim Zaleskiy, Gleb Naumkin (equal contribution), Independent Researchers |
| Affiliation | Independent Researchers |
| Type | Preprint, arXiv 2612.43198v1 [cs.CV] |
| arXiv | 2612.43198, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf` |
| URL | https://arxiv.org/abs/2612.43198 |
| Pages | 21 |
| Read status | read |

## Narrative

The paper asks whether a recognizer spells a handwritten word the same way when it transcribes the word alone and when it transcribes the whole line. It compares these two requests on identical marked images, adapting DiploMat's digit-versus-equation control to words. A disagreement needs no reference spelling: it measures how often the two readings differ without assuming either is correct. Paraphrases of each request estimate how much disagreement comes from ordinary wording effects. [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]

**Data and models.** The primary test uses 100 new pairs of generated English lines (a standard and a misspelled target, same style embedding and random seed), built with the Pencora 2.0 handwriting generator. Of the edits, 32 are omissions and 31 are doubled-consonant edits; the target word is always third from the end. Qwen3-VL-Instruct is tested at 2B, 4B and 8B, alongside Gemini Helium (hosted, undisclosed size), TrOCR, Xiaomi-OCR-0 and Qwen3.5-0.8B. The student-writing sample has 46 reviewed error items and 81 clean controls from 16 pages in eight notebooks. [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf pp.1-2]

**Generated-line results.** Qwen3-VL disagreed more often on altered than on standard spellings, by 42.6 percentage points at 4B and 31.9 at 8B among 94 and 91 eligible pairs. On eligible altered images, the gap between disagreement across spans and disagreement among paraphrases is 34.9 and 39.0 points for Qwen, and −0.3 for Gemini Helium. With the target position unknown, the mean excess on all altered images is at least 28.3 and 29.7 points for Qwen when identical transcripts receive identical token selections. Helium disagreed on three altered and three standard images. [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf pp.1,4-5]

**Span versus wording.** Changing the requested span produced more disagreement than changing the phrasing within a span: on altered images the gap is 34.9 and 39.0 points (4B and 8B), against 7.3 and 15.7 points on standard images (Table 4). Replacing the line reading with the extracted word improves exact matches on altered lines but reduces them on standard lines for both Qwen checkpoints. A word-level test alone therefore misses the reversal in line accuracy. [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf pp.4-6]

**Student writing.** On the notebook errors, the span-versus-rephrase gap persists among eligible errors: full-box 32.2 points (4B) and 38.9 points (8B), tight-box 28.5 and 38.9 points, against 2.2 to 7.0 points on controls (Table 10). Conservative position-free bounds with full-height boxes are −10.9 and −6.2 points, so the sign is unresolved; with tight boxes the bounds rise to 25.7 and 29.3 points. [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf pp.7-8]

**Limits.** There are no independent human transcriptions of the 200 new line images, and the student error items lack matched twins. The study uses one generator, 20 style slots, short contexts and eight notebooks. Gemini Helium is a hosted service with no fixed weights; architecture and inference settings differ from Qwen. The authors report no estimate of how often models correct clearly legible student mistakes. [TENTATIVE] Author-reported numbers on generated and public student data. [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf pp.8-9]

**Fit.** New concept `@concepts/htr-spelling-preservation-consistency.md`. Also relates to `@concepts/htr-domain-adaptation.md`.

## Snippets

> "Does a recognizer spell a handwritten word the same way when transcribing the word alone and the entire line?" [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]

> "On 100 new pairs of generated English lines, Qwen3-VL disagreed more often on altered than standard spellings, by 42.6 percentage points at 4B and 31.9 at 8B among 94 and 91 eligible pairs." [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]

> "On eligible altered images, the difference between disagreement across requests and disagreement among paraphrases was 34.9 and 39.0 points for Qwen and -0.3 for Gemini Helium." [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]

> "On student writing the aligned gap persisted among eligible errors, while conservative bounds with full-height boxes gave mixed results." [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]
