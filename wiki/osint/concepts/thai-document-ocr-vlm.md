---
title: Thai document OCR with small vision-language models
type: concept
maturity: draft
related:
  - sources/arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.md
updated: 2026-12-30
---

## Raw Concept

Question this page answers: how far can a sub-1B-parameter vision-language parser go on Thai documents, Thai handwriting and marked regions?

From Polasa et al. (Mahasamut Lab, SCB DataX), "Inthanon OCR: Thai Document and Handwriting Recognition with a 0.85B-Parameter Model" (arXiv 2612.39360, 2026-12-23).

## Narrative

Small open document parsers (about 1B parameters or fewer) now convert a page to Markdown with tables and formulas. ThaiOCRBench is a 13-task Thai benchmark. Among small open models, Typhoon OCR 2 2B held the highest published score (59.91 on original images, 62.9 on enlarged ones). Much larger models score higher: Qwen2.5-VL 72B at 61.5 and Gemini 2.5 Pro at 77.7.

Inthanon OCR is an 853M-parameter model fine-tuned from OvisOCR3 (Qwen3.5-0.8B). Its data are public, synthetic and private school pages, including synthetic handwriting from 18 fonts and self-labelled school pages. Training has a two-stage supervised pass with weight averaging and three small reinforcement-learning rounds.

Results. On ThaiOCRBench with enlarged images it scores 69.02, against 49.85 for OvisOCR3 and 63.00 for Typhoon OCR 2 2B. The lead over Typhoon is 6.03 points (95% CI 4.74 to 7.29), or 4.84 with the same table line layout. The handwriting task rises from 21.96 to 56.61 (Typhoon 52.35). On 1,309 iApp handwritten lines the median CER is 2.1% vs 15.2% for Typhoon; on 600 marked-region pages, 8.0% vs 41.9%. Page parsing does not clearly beat the base model: MDPBench Thai 86.5 vs 85.9, SEA-DocBench Thai error 0.086 vs 0.083, OmniDocBench 95.54 vs 96.04, olmOCR-bench 83.2 vs 83.8. The weights take 1.63 GiB, against 4.18 GiB for Typhoon 2B; median time is 1.73 s per page, one at a time.

Caveats. ThaiOCRBench guided development, so the scores are development results, not an unseen test. About half the lead comes from two key-information tasks whose training questions copied the benchmark style. Table line layout alone moved one task by 28 points. The model is not tested on full pages of student handwriting. Weights are CC BY-NC-SA 4.0; part of the training data is private. [TENTATIVE] Author-reported.

## Snippets

> "On ThaiOCRBench, with small images enlarged for all systems, it scores 69.02, against 49.85 for OvisOCR3 and 63.00 for Typhoon OCR 2 2B, which has 2.6 times as many parameters." [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf p.1]

> "ThaiOCRBench guided the whole development, so its scores are development results and not results on an unseen test." [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf p.1]
