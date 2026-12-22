---
title: "Behavior gradient fields — the geometry of inducing datasets and data steering"
type: concept
related:
  - sources/arxiv-2612.29203-behavior-gradient-fields-the-geometry-and-steeri.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: if many training datasets can produce a target behaviour, what is the shape of that set, and how can a practitioner navigate it? Primary source: @sources/arxiv-2612.29203-behavior-gradient-fields-the-geometry-and-steeri.md.

## Narrative

Training data attribution usually asks which examples in one fixed dataset matter. Behavior gradient fields ask the opposite question: which datasets, across the whole space of data mixtures, would induce a target behaviour? The authors define a scalar behaviour objective such as refusal rate or out-of-distribution accuracy. They differentiate it through the training map to model weights and to data. The result is a vector field whose level set is the set of inducing datasets. Data steering maps are algorithms that follow the field and return diverse datasets that induce the behaviour.

Four empirical findings follow. First, dormant spurious correlations appear as disjoint regions of the field, and steering paths exist that avoid them. Second, steering paths can be highly concentrated: in Gemma-2, non-safety sources such as scientific instruction carry a larger refusal steering signal than explicit safety data. Third, behaviour fields interact. Steering sycophancy upward with the metagradient map raises refusal by 9.9 points, while steering refusal reduces sycophancy by only 2.5 points. Fourth, metagradient data steering reduces sycophancy by 12.4 points in Gemma where activation-based steering reduces it by 0.7 points.

For safety work the lesson is distributional. A model evaluated on one data mixture is a point on a level set, not the behaviour itself. Small, plausible changes to non-safety instruction data can shift refusal. A red-team of a post-training pipeline should therefore test nearby mixtures, not only the released checkpoint. The method costs attribution GPU time and is demonstrated on small open models, so treat the numbers as directional.
