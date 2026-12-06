---
title: "SpatialDarwin: Harness Evolution for Spatial Reasoning"
type: source
related:
  - concepts/frozen-policy-harness-evolution.md
  - concepts/measurement-gated-agent-harness-optimization.md
  - concepts/harnessx-composable-evolution-foundry.md
  - concepts/geospatial-computation-vs-parametric-knowledge.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SpatialDarwin: Harness Evolution for Spatial Reasoning |
| Authors | Shwetha Ram, Fabian Caba Heilbron, Pankaj Nathani (Adobe) |
| arXiv | 2612.04338 |
| Type | arXiv preprint |
| File | `arxiv-2612.04338-spatialdarwin-harness-evolution-for-spatial-reas.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.04338-spatialdarwin-harness-evolution-for-spatial-reas.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 36 |
| URL | https://arxiv.org/abs/2612.04338 |
| Read status | skimmed (abstract, introduction, headline results) |

## Narrative

Frontier vision-language models fail spatial questions such as "which is taller?". The paper argues the gap is procedural, not perceptual. The model sees the right evidence but combines it wrongly. The evidence is a clean example: the seed harness measures raw pixel heights across two views, but the views share no scale, so the comparison is invalid.

**SpatialDarwin** lets a coding agent evolve the harness around a frozen policy model. The evolver can edit prompts, tools, and executable workflows, and it can read every prior version, trace, and outcome. Three nested settings control what it may touch:

| Setting | Accuracy gain | Note |
|---------|---------------|------|
| prompt alone | +7.7 pp | |
| prompt + tools | +4.2 pp | |
| prompt + tools + code | +5.9 pp | highest accuracy, 69.3% |

Results on MMSI-Bench: the evolved harness reaches 69.3% mean over three runs, against 70.6% for the best hand-designed harness. It uses more than 12x fewer inference tokens per question (27k against a much larger baseline). The one-time evolution cost is separate.

The evolved harnesses converge on known multi-view procedures: find a shared reference, establish correspondences, separate camera motion from scene motion, assess uncertainty. Evolved tools echo classical vision: SIFT matching and optical flow.

Transfer is the strongest claim. Without further evolution or selection, the harnesses improve five unseen benchmarks and five unseen policies, including a 12 pp gain on one. The authors argue this shows the harness captures the structure of the problem, not the quirks of a benchmark.

**Why it matters.** The harness is the editable layer, and the model is frozen. This is the same separation this workspace uses: `/route` changes the lane, not the weights. It also supports the harness-evolution queue: an evolved harness can beat a hand-built one on cost while matching its accuracy.

**Limit.** The results come from one lab and one benchmark family. Token savings depend on the seed harness choice. [TENTATIVE]

## Snippets

> "the harnesses converge on well-known multi-view procedures and evolved tools echo classical vision, including SIFT matching and optical flow" [Source: arxiv-2612.04338-spatialdarwin-harness-evolution-for-spatial-reas.pdf p.1]

> "our evolved harnesses approach the strongest expert-designed harness on MMSI-Bench (69.3% mean over three runs vs 70.6%) while using more than 12× fewer inference tokens per question" [Source: arxiv-2612.04338-spatialdarwin-harness-evolution-for-spatial-reas.pdf p.1]
