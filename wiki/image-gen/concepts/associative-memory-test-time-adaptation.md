---
title: Associative memory for prolonged test-time adaptation (ENGRAM)
type: concept
related:
  - sources/arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: when a deployment condition disappears and later returns, can one adapted model recall the earlier adaptation without storing a separate expert per condition? The evidence base is ENGRAM, arXiv:2612.24945 — @sources/arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.md.

## Narrative

**Peripheral fit.** This page is peripheral to the image-generation wiki. ENGRAM is a test-time adaptation (TTA) method for image classifiers and segmenters under recurring corruption and style shifts. It does not generate images and has no generative-model experiment.

**The problem.** In a prolonged test stream, conditions return: fog, night, fog again. A single TTA host overwrites useful adaptations when the condition changes. Mixtures of experts store separate parameter states and need routing.

**The construction.** ENGRAM is a plug-in associative memory around a host TTA method. A visual style descriptor of each test batch queries a linear map of shared parameter-adjustment directions learned online. The read plus a compensating residual initialise the host's working model and preserve the adapted parameters exactly. An error-correcting write then stores part of the completed adjustment; the residual holds the remainder. A basis grows append-only up to a fixed rank budget. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]

**Results.** Across recurring corruption streams it improves over the matched ReservoirTTA expert baseline in 26 of 30 comparisons and attains the lowest final error in all six settings, including 27.2% on CIFAR-100-C. With LoRA on Cityscapes->ACDC it adds 2.7 mIoU over the matched baseline, and holds recall over 100 recurrences. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1] [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.5]

**Limits and read.** Similar descriptors can interfere; limited capacity misses some adjustments; memory can retain host errors. Use it as a reference for the adapter-memory idea in a deployed perception pipeline, not for a generator.

## Snippets

> "ENGRAM improves over matched expert-based baselines in 26 of 30 comparisons and attains the lowest final error in all six settings, including 27.2% on CIFAR-100-C." [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]
