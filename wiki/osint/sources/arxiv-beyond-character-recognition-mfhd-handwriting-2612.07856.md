---
title: "Beyond Character Recognition: A Multi-Featured Handwriting Dataset for Demographic Attribute Analysis (2612.07856)"
type: source
related:
  - concepts/k280-atto-htr-wave.md
  - concepts/computational-genealogy-archival-automation.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Beyond Character Recognition: A Multi-Featured Handwriting Dataset for Demographic Attribute Analysis |
| Authors | Mehmet Tutar (Ministry of National Education, Ankara), Serdar Çiftçi (Harran University) |
| Type | arXiv preprint, cs.CV |
| arXiv | 2612.07856v1, 4 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.07856-beyond-character-recognition-a-multi-featured-ha.pdf` |
| Pages | 19 |
| Dataset | https://github.com/mtutar/MFHD |
| Read status | read |

## Narrative

This paper releases a dataset, not a transcription system. It is a character-classification and demographic-inference study on isolated handwritten glyphs. It does not process documents, lines or layouts.

### What the dataset contains

The Multi-Featured Handwritten Dataset (MFHD) comes from 20,000 filled "TTT" forms, collected from 29,500 volunteers and filtered to a balanced set. The forms were scanned at 300 dpi, aligned, denoised, and cut into 68 character fields per form. Each glyph is 128x128 pixels, then normalized to 28x28.

| Subset | Content | Size |
|---|---|---|
| MFHD-D | Digits 0-9 | 200,000 samples |
| MFHD-TRL | 29 lowercase Turkish letters | part of 1,160,000 |
| MFHD-TRU | 29 uppercase Turkish letters | part of 1,160,000 |

The set is balanced: 10,000 male and 10,000 female writers, and 5,000 writers in each of four education levels (elementary, middle school, high school, postsecondary).

### The two results

**Recognition works.** Digit recognition reaches 98.97% accuracy, which is competitive with MNIST, DIDA and USPS figures reported in the paper.

**Demographic inference works weakly.** The paper trains ResNet, EfficientNet, InceptionNet, ViT, DeiT and BEiT on single glyphs and tries to predict the writer's gender and education.

| Task | Subset | Best average accuracy | Chance |
|---|---|---|---|
| Gender | MFHD-TRU | 61.26% (DeiT) | 50% |
| Gender | MFHD-D | 61.26% (DeiT) | 50% |
| Education (4 classes) | MFHD-TRU | 47.42% (BEiT) | 25% |
| Education (4 classes) | MFHD-D | 45.65% (DeiT) | 25% |

Gender gains about 11 points over chance. Education gains about 20 points over chance. The education result is the stronger signal, and it is still wrong for more than half the samples. The authors report these numbers plainly.

### What it does not do

- No line segmentation, no reading order, no word or document model.
- Turkish alphabet only. No Italian, no Latin historical bookscript, no 19th-century cursive.
- No language model and no contextual decoding.
- Nothing on the cold-start or domain-transfer problem.

### Relation to the Atto HTR question

The Atto workstream needs document transcription of Italian civil registers. This paper answers a different question. It gives no method that transfers to that task, and no accuracy number on any comparable benchmark.

The paper also does **not** bear on the Atto LLM-NAS hard ban. That ban blocks LLM-driven neural-architecture search loops for HTR. This paper trains fixed off-the-shelf CNNs and transformers. It runs no architecture search. So it is neither a violation nor a counter-example.

The one idea worth noting, and it stays at `[TENTATIVE]`: writer demographics are weakly recoverable from a single glyph. For genealogy that would suggest a possible attribute signal from a signature or a short annotation. The paper gives no evidence at the level Atto would need, and the inference is statistical, not personal. Treat it as a research curiosity only.

## Snippets

> "even isolated handwritten digits contain discriminative demographic cues" — [Source: arxiv-2612.07856-beyond-character-recognition-a-multi-featured-ha.pdf p.1]

> "MFHD-D achieving up to 98.97% recognition accuracy" — [Source: same, p.1]

> "In the final version of the MFHD dataset, we processed, labeled and organized the selected 20,000 TTT forms" — [Source: same, p.5]
