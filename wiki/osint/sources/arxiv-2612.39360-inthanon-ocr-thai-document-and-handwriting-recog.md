---
title: "Inthanon OCR: Thai Document and Handwriting Recognition with a 0.85B-Parameter Model (arXiv 2612.39360)"
type: source
related:
  - concepts/thai-document-ocr-vlm.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Inthanon OCR: Thai Document and Handwriting Recognition with a 0.85B-Parameter Model |
| Authors | Phurinat Polasa, Thanapon Thanadunpremdet, Pattarapol Vanitchayakitpaiboon, Phatthanasak Kraiduang, Kritpawit Soongswang, Narabodee Rodjananant, Phasin Petluechai (Mahasamut Lab), Saksorn Ruangtanusak (SCB DataX) |
| Affiliation | Mahasamut Lab, Thailand; SCB DataX, Thailand |
| Type | Preprint, arXiv 2612.39360v1 [cs.CL] |
| arXiv | 2612.39360, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf` |
| URL | https://arxiv.org/abs/2612.39360 |
| Pages | 37 |
| Read status | read |

## Narrative

Inthanon OCR is an 853M-parameter (0.85B) vision-language document model for Thai documents, Thai handwriting and marked regions of a page. It is the open parser OvisOCR3 (built on Qwen3.5-0.8B) fine-tuned on public, synthetic and private school data, then trained with three small rounds of reinforcement learning. It keeps the base architecture, tokeniser and image processor; the text prompt selects the task. [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf pp.1,3]

**Main results.** On ThaiOCRBench with images enlarged for all systems, Inthanon OCR scores 69.02 against 49.85 for OvisOCR3 and 63.00 for Typhoon OCR 2 2B (2,213M parameters). The lead over Typhoon is 6.03 points (95% CI 4.74 to 7.29), or 4.84 (3.62 to 6.05) when both use the same table line layout. With original images it scores 65.29 vs 60.16. On the handwriting task it scores 56.61, against 21.96 for the base model and 52.35 for Typhoon 2B (lead 4.3 points, CI 0.2 to 8.2). [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf pp.1,10-11]

**Handwriting and marked regions.** On 1,309 iApp handwritten lines, median CER is 2.1% vs 15.2% for Typhoon 2B (pooled 6.2% vs 21.7%). On 600 composed marked-region pages, median CER is 8.0% vs 41.9% (pooled 13.7% vs 70.3%). The authors note the line test favours their model because the training data is the same corpus. [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf pp.15,20]

**Page parsing.** There is no clear gain over the base model. On Thai pages of MDPBench, Inthanon OCR scores 86.5 vs OvisOCR3 85.9 (difference 1.0, CI −3.6 to 5.2); on Thai pages of SEA-DocBench the errors are 0.086 vs 0.083 (not significant). On OmniDocBench it scores 95.54 vs OvisOCR3 96.04, and on olmOCR-bench 83.2 vs 83.8 (Typhoon 84.8). [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf pp.1,11]

**Cost and training.** The weights need 1.63 GiB vs 4.18 GiB for Typhoon 2B (39%). Median time is 1.73 s vs 2.23 s per page one-at-a-time; 282 vs 248 pages per minute in parallel. Training cost is about 63 GPU-hours. [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf pp.16,22]

**Limits.** ThaiOCRBench guided development (twelve runs, data made for weak tasks), so scores are development results, not an unseen test. About half the 6.03-point lead comes from two key-information tasks with training questions written in the style of the benchmark. The final model missed one self-set limit, kept as a pre-decided exception. Full pages of student handwriting were not tested; Thai notes and academic pages are missing from training. Table line layout alone can move one ThaiOCRBench task by 28 points. Weights are CC BY-NC-SA 4.0; part of the training data is private. [TENTATIVE] Author-reported numbers from the authors' own runs. [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf pp.1,10,21-22]

**Fit.** New concept `@concepts/thai-document-ocr-vlm.md`.

## Snippets

> "We describe Inthanon OCR, a vision-language model with 853M parameters that reads Thai documents, Thai handwriting and marked regions of a page." [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf p.1]

> "On ThaiOCRBench, with small images enlarged for all systems, it scores 69.02, against 49.85 for OvisOCR3 and 63.00 for Typhoon OCR 2 2B, which has 2.6 times as many parameters." [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf p.1]

> "In page parsing we find no clear gain over the base model. On the Thai pages of MDPBench Inthanon OCR scores 86.5 and OvisOCR3 85.9, and on the Thai pages of SEA-DocBench the errors are 0.086 and 0.083; neither difference is significant." [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf p.1]

> "ThaiOCRBench guided the whole development, so its scores are development results and not results on an unseen test." [Source: arxiv-2612.39360-inthanon-ocr-thai-document-and-handwriting-recog.pdf p.1]
