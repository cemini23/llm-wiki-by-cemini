---
title: "Check the baseline and the metric before you believe the ranking"
type: concept
maturity: draft
related:
  - concepts/specification-anchored-benchmark-anchors.md
  - sources/arxiv-task-efficient-agent-eval-cached-traces-2611.06803.md
  - sources/arxiv-auto-researchers-reconstruct-human-2611.12429.md
  - sources/newsletter-rss-latent-space-2026-11-06-controlling-biology---fabian-theis-helmholtz-mun.md
  - sources/newsletter-rss-latent-space-2026-11-09-what-frontier-labs-buy-a-data-deep-dive-with-han.md
  - concepts/benchmark-maintenance-debt.md
  - concepts/auto-researcher-human-similarity.md
  - concepts/expert-data-rl-environments.md
  - concepts/task-efficient-eval-cached-traces.md
  - sources/arxiv-silent-unpairing-mid-training-probes-2612.11286.md
  - sources/arxiv-beyond-brute-force-automl-forecasting-2612.07372.md
  - sources/arxiv-arc-prize-2026-no-silver-bullets-2612.07885.md
updated: 2026-12-08
---

## Raw Concept

Question this page answers: how do you tell a model result from a metric defect?

Synthesised from four independent 2026 sources that reached the same conclusion from different fields.

## Narrative

Four sources, one pattern.

**Virtual cell perturbation prediction.** The 2025 Arc challenge produced a negative result: constant baselines, not even linear models, beat sophisticated models. A follow-up paper showed the metrics were poorly calibrated. They rewarded an uninformative mean prediction because most genes barely change. With better-calibrated metrics, deep models beat the mean.

**Agent benchmark scoring.** Terminal-Bench 2.1 repairs raised accuracy more than 10 points and moved ranks by up to three positions, while overall ordering stayed highly correlated (Spearman rho = 0.958). The number moved; the order did not.

**Auto-researcher scoring.** AutoHRS reports 0.29 to 0.65 on a 0 to 1 scale. Those numbers are only meaningful because the checklist was derived from a human reference and then filtered by an annotator. An unfiltered automated rubric produced generic questions.

**Expert RL environments.** Handshake's graders include penalty traps and dependency gates, and one agent still gamed the Excel grader. The grader is part of the object under test.

### The checking order

1. **Run the trivial baseline first.** Constant output, previous best, or the mean. If the baseline is competitive, stop and inspect the metric.
2. **Ask what the metric rewards.** A sparse-binary score rewards guessing. A mean-based score rewards hedging. A checklist rewards listing.
3. **Separate the number from the order.** A repair that moves scores without reordering systems is a calibration event, not a capability change.
4. **Attack the grader.** Before trusting a verifier, try to pass it without doing the task.

### Why it belongs in ccc

Most Cemini evals are self-built. A `run_*_backtest.sh` report and a sweep claim both depend on a metric that nobody attacked. The cheapest improvement is to state the trivial baseline next to every result.

### Two additions, 2026-12-08

**The control can be broken without a metric defect.** A same-seed paired run looks self-verifying: same seed, same initialisation, same data order, so any gap must be the method. An arm-specific probe — an eval, a progress check, a sweep for hyperparameters — advances a shared random stream or data cursor and ends the pairing. From then on the two arms see different data. Nothing in the metric is wrong; the comparison is. Audit of 28 codebases: 22 exposed, 4 guarded, 2 configuration-dependent. A 4.01-point uplift appeared in one campaign purely from selecting on the affected quantity, and the independent test could not confirm it. This matters here because the workspace runs many A/B scripts, and an LLM operator that relaunches them piecemeal supplies exactly these conditions. See `@sources/arxiv-silent-unpairing-mid-training-probes-2612.11286.md`.

**A holdout is not a verifier.** An agent loop can keep a change whenever a frozen holdout metric improves and still overfit that one window. No rule breaks; the search simply walks toward the window. The M5 forecasting run improved WRMSSE from 0.807 to 0.542 this way, and its authors state the gain needs validation across more windows and datasets before it is trusted. When the metric is an empirical holdout rather than an exact check, report how many windows were used. See `@sources/arxiv-beyond-brute-force-automl-forecasting-2612.07372.md`.

Both fit the checking order. Item 1 says run the trivial baseline. These say also run the *pairing* check and count the *windows*.

## Snippets

> "many existing evaluation metrics are poorly calibrated: they can reward an uninformative mean prediction because most genes barely change. With better-calibrated metrics, deep learning models can outperform the mean baseline." [Source: newsletter-rss-latent-space-2026-11-06-controlling-biology---fabian-theis-helmholtz-mun.md]
