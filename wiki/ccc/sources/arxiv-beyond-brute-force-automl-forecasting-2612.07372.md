---
title: "Beyond Brute-Force AutoML — an agent loop over a forecasting holdout"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - concepts/measurement-gated-agent-harness-optimization.md
  - concepts/time-series-native-agent-harness.md
  - concepts/baseline-and-metric-calibration.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Beyond Brute-Force AutoML: An AI-Driven Autonomous Method for Time-Series Model Discovery |
| Authors | Kumar Saurabh, Debapriya Das, Rahul Kumar Singh, Shanti Swarup Nayak, Kumarjit Pathak (Sigmoid Analytics) |
| arXiv | 2612.07372 [cs.AI] |
| File | `arxiv-2612.07372-beyond-brute-force-automl-an-ai-driven-autonomou.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.07372-beyond-brute-force-automl-an-ai-driven-autonomou.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 10 |
| URL | https://arxiv.org/abs/2612.07372 |
| Read status | read (abstract and introduction) |

## Narrative

The harness is three artefacts, following Karpathy's autoresearch: a frozen data-and-evaluation pipeline, one mutable `predict()` function, and a file of research directives. The agent reads the directives, edits `predict()`, runs an experiment, reads the metric, and repeats. A change is kept only when it improves the frozen held-out harness.

### Result on M5

Seasonal-naive WRMSSE falls from 0.807 to 0.542 under the official 12-level dollar-weighted metric. Over the run the agent selected:

- a global gradient-boosted model
- short autoregressive lags
- Tweedie loss
- zero-masking for inactive items

The largest single improvement was not a model change. It came from **reconstructing the deterministic SNAP calendar signal from information available at the forecast origin**, without reading the prohibited calendar table. The agent derived a feature it was allowed to use.

The experiment journal also records rejected ideas: item-level categorical features, yearly-seasonality lags, Poisson loss.

### The real contribution: a caution about the verifier

The paper states the precondition most agent-research papers skip. FunSearch, AlphaEvolve and theorem proving each have an exact evaluator; the number the search optimises cannot be corrupted by the search itself. A forecast has no such oracle. Its score is empirical error on one held-out window, and a patient search can overfit that window.

So the claim is narrow and correct: measurement-gated iteration is useful for forecasting model discovery, and it needs validation across more windows and datasets before anyone trusts the size of the gain.

### Bearing on ccc

Two transferable items:

1. **A frozen harness plus one mutable file is the smallest useful research loop.** The agent cannot edit the scorer. It can only edit the model. That separation is what makes the loop safe to run unattended.
2. **Record the rejected experiments, not only the wins.** The journal of dead ideas is what lets a later reader judge whether the search explored or just wandered.

It sits beside `@concepts/measurement-gated-agent-harness-optimization.md` as a domain instance: the gate is a benchmark number, not a compile or a test suite.

## Snippets

> "The agent modifies a single dataset-agnostic predict() function and retains a change only when it improves a frozen, held-out evaluation harness." [Source: arxiv-2612.07372-beyond-brute-force-automl-an-ai-driven-autonomou.pdf p.1]

> "Time-series forecasting has no such verifier." [Source: same file, p.2]
