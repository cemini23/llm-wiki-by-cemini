---
title: "Frozen-policy harness evolution — learn the procedure, not the weights"
type: concept
related:
  - sources/arxiv-spatialdarwin-harness-evolution-spatial-reasoning-2612.04338.md
  - sources/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md
  - concepts/measurement-gated-agent-harness-optimization.md
  - concepts/harnessx-composable-evolution-foundry.md
  - concepts/geospatial-computation-vs-parametric-knowledge.md
  - concepts/model-vs-harness-performance-variance.md
  - sources/arxiv-harnessnet-neural-feedback-control-2612.12582.md
updated: 2026-12-10
maturity: draft
---

## Raw Concept

Question this page answers: if the model sees the right evidence but combines it wrongly, can an evolved harness fix that without changing the model?

Synthesised from `@sources/arxiv-spatialdarwin-harness-evolution-spatial-reasoning-2612.04338.md` (SpatialDarwin, Adobe).

## Narrative

SpatialDarwin keeps the policy VLM frozen and edits the harness. A coding-agent evolver can change prompts, tools, and executable workflows, and it can read all prior versions, traces, and outcomes.

Three settings, with held-out accuracy gain:

| Harness setting | Gain |
|-----------------|------|
| prompt alone | +7.7 pp |
| prompt + tools | +4.2 pp |
| prompt + tools + code | +5.9 pp |

The best evolved harness reaches 69.3% mean on MMSI-Bench over three runs, against 70.6% for the strongest hand-designed harness. It uses more than 12x fewer inference tokens per question (27k). The one-time evolution cost is separate and is not free.

**What it discovers.** The evolved harnesses converge on standard multi-view procedures: fix a frame, find correspondences, separate camera from scene motion, assess uncertainty. The evolved tools echo classical vision: SIFT matching, optical flow. The evolver did not invent new science; it rediscovered known procedure and encoded it.

**Transfer.** Without further evolution, the harnesses improve five unseen benchmarks and five unseen policies. One unseen benchmark gains 12 pp. The authors argue the harness captures problem structure, not benchmark quirks.

**Why it matters.** This is the cleanest recent demonstration that the harness is the editable layer and the model is the fixed one. It also gives a test for an evolved harness: does it transfer to a new policy? If not, it learned the benchmark.

**Cost caveat.** The token saving is measured against the baseline, not against a fixed budget. A cheaper harness that runs more attempts can still cost more per completed task. See `@concepts/model-vs-harness-performance-variance.md`.

**Related methods.** Compare with the measurement gate (`@concepts/measurement-gated-agent-harness-optimization.md`) and the composable foundry (`@concepts/harnessx-composable-evolution-foundry.md`).

**Second form: a neural controller.** HarnessNet (`@sources/arxiv-harnessnet-neural-feedback-control-2612.12582.md`) keeps the LLM frozen and learns a per-step control policy instead of editing harness text. It imitates an engineered harness, then applies two GRPO updates from 48 rollouts. AppWorld success rises from 82.5% to 91.2%, above the engineered harness at 86.0%. This is the strongest frozen-policy number in the 2026-12-10 batch. It also sharpens the claim: the gain comes from fewer invalid controls and fewer budget exhaustions, not from new model capability.
