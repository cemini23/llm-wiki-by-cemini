---
title: Spelling preservation and word–line consistency in handwriting recognition
type: concept
maturity: draft
related:
  - sources/arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.md
  - concepts/htr-domain-adaptation.md
updated: 2026-12-30
---

## Raw Concept

Question this page answers: when a vision-language model transcribes a handwritten word alone and the whole line, does it give the same spelling — and does it preserve student mistakes?

From Zaleskiy and Naumkin, "Word and Line Consistency in Handwriting Recognition Across Two Model Families" (arXiv 2612.43198, 2026-12-22).

## Narrative

Line-context transcription can silently normalise a nonstandard spelling. In the paper's example, three recognizers return "pasenger" for a boxed word, while two return "passenger" for the same word inside the whole line. A spelling-sensitive test that scores only the boxed word would miss this change.

The design compares two requests on identical marked images: transcribe only the word in the box, or transcribe the entire line. It adapts DiploMat's digit-versus-equation control to words. Paraphrases of each request estimate how much disagreement comes from ordinary wording changes. The primary data are 100 new pairs of generated English lines (a standard and a misspelled target, with the same style embedding and seed).

Results. Qwen3-VL disagreed more on altered than on standard spellings, by 42.6 percentage points at 4B and 31.9 at 8B among 94 and 91 eligible pairs. On eligible altered images the cross-span gap over paraphrase disagreement is 34.9 and 39.0 points for Qwen and −0.3 for Gemini Helium. With an unknown target position, the mean excess is at least 28.3 and 29.7 points for Qwen. Changing span causes much more disagreement than changing phrasing. Replacing the line reading with the extracted word improves altered-line exact matches but loses correct standard readings. On students' notebook errors (46 error items, 81 controls), the span-versus-rephrase gap persists among eligible errors: 32.2 and 38.9 points with full boxes, 28.5 and 38.9 with tight boxes; controls stay at 2.2 to 7.0 points. Conservative position-free bounds with full-height boxes are mixed (−10.9 and −6.2 points).

Why it matters. Spelling-sensitive evaluation should report retention, substitutions and clean hits separately. A small loss on clean text can outweigh a large gain on rare mistakes. [TENTATIVE] Author-reported.

## Snippets

> "On 100 new pairs of generated English lines, Qwen3-VL disagreed more often on altered than standard spellings, by 42.6 percentage points at 4B and 31.9 at 8B among 94 and 91 eligible pairs." [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]

> "Replacing the line reading with the extracted word increased exact matches on altered lines but reduced them on standard lines." [Source: arxiv-2612.43198-word-and-line-consistency-in-handwriting-recogni.pdf p.1]
