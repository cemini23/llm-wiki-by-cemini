---
title: Domain adaptation for historical handwritten text recognition
type: concept
maturity: draft
related:
  - sources/arxiv-domain-adaptation-htr-2611.17952.md
  - sources/arxiv-dra-htr-2611.18143.md
  - sources/arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.md
  - concepts/htr-spelling-preservation-consistency.md
updated: 2026-12-30
---

## Raw Concept

Question this page answers: how do you make a handwriting recogniser work on a new archive when you have few labels for it?

From two 2026 preprints by the same Luleå group (2611.17952, 2611.18143).

## Narrative

The shared recipe has three steps. Pretrain on labelled source data. Adapt to unlabelled target data so the feature distributions align. Retrain task-specific layers on source data rendered in the target's style.

Why it fits archive work: historical registers come with large unlabelled scans and almost no transcriptions. The method uses the unlabelled scans directly.

Reported results. On character classification, 76.17% macro F1 on Safran-MNIST-DLS. On line recognition across seven datasets in four languages with one configuration, state of the art on four and competitive on three, with an average 13.52-point CER reduction over DRANet and run-to-run spread falling from 7.23 to 1.11 points.

A second stage is worth separating: post-OCR correction with a language model adds 2.16 CER points. That is a language fix applied after the visual model, and it is optional.

Cost note. The adaptation compute is a training cost, not an inference cost.

[TENTATIVE] Both figures come from the papers' own abstracts. The underlying experiments were not reproduced here.

**Cross-collection transfer on the Augsburger Zechzettel (2026-12-30).** `@sources/arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.md` gives 471 images and 3,259 aligned lines from 16th-century German slips. A TrOCR model trained on historical German manuscripts has corpus-level CER 0.0669 on its in-domain test set and 0.2711 on the Zechzettel (more than fourfold). The off-the-shelf Kraken baseline reaches CER 0.2827 with weaker confidence calibration: ECE 0.2387 vs 0.0342 for TrOCR. Confidence tracks visual difficulty (hard-to-read ΔCER +0.1483, ΔConf −0.0323), but drops for nonstandard linguistic forms and person or location names without a matching rise in error. [TENTATIVE] Author-reported on one target collection.

## Snippets

> "The unsupervised training increases the computation time only during training not in inference."
