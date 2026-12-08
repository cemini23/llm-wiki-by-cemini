---
title: Measurement-gated agent harness optimization (FlashRT pattern)
type: concept
tags: [concept, harness, optimization, measurement, coding-agent, k200]
keywords: [2607.18171, FlashRT, chain-of-program, IR, bench gate]
related:
  - concepts/requirement-centered-harness-evolution.md
  - sources/arxiv-flashrt-agent-harness-realtime-2607.18171.md
  - concepts/code-as-agent-harness.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
  - concepts/harness-evolution-vs-test-time-scaling-baseline.md
  - sources/brief-k197-k201-harness-solver-pruner-2026-07-21.md
  - concepts/harness-native-agent-rl-training.md
  - sources/arxiv-openforgerl-harness-native-training-2607.21557.md
  - concepts/counterfactual-advantage-harness-orchestration.md
  - sources/arxiv-chill-harness-counterfactual-learning-2607.25825.md
  - sources/arxiv-spatialdarwin-harness-evolution-spatial-reasoning-2612.04338.md
  - concepts/frozen-policy-harness-evolution.md
  - sources/arxiv-underpar-budget-capped-proof-harness-2612.07926.md
  - sources/arxiv-beyond-brute-force-automl-forecasting-2612.07372.md
maturity: draft
created: 2026-07-21
updated: 2026-12-08
---

## Relations

- `@sources/arxiv-flashrt-agent-harness-realtime-2607.18171.md` — provenance
- `@concepts/code-as-agent-harness.md` — harness peer
- `@concepts/bounded-self-refinement-vs-rsi-taxonomy.md` — measurement > self-score
- `@concepts/harness-evolution-vs-test-time-scaling-baseline.md` — eval discipline peer

## Raw Concept

K200 FlashRT: guide coding agents from a simple reference to optimized deploys via IR + validation + **measurement-gated** iterate. Repo 404 — pattern only.

## Narrative

### Steal (ADOPT)

1. Optimization tasks: require dependency IR before rewrite.
2. Sequential validate of IR before speculative transforms.
3. Accept a candidate only if **bench metrics** improve target (latency/throughput/cost).
4. Pair with K162 — no closed self-refine on pass criteria without human gate.
5. FlashRT code: **NO-GO** (GitHub 404 at Phase-0).

| Verdict | **ADOPT** measurement-gated harness checklist; **NO-GO** install |

### Two more instances, 2026-12-08

Both keep the gate outside the proposer. They differ in what the gate is.

**Lean proofs, US$3 per problem (UnderPar).** Three agents propose proof patches; a compile check on every listed toolchain plus the Arena score formula decides. Before any model call, eight families of deterministic text edits run and are kept only if Lean accepts them and the score rises: mean score on 47 problems goes 33.2 → 39.8 at zero model cost. The gate is exact, so the loop can run unattended. See `@sources/arxiv-underpar-budget-capped-proof-harness-2612.07926.md`.

**Forecasting, frozen holdout (M5).** One mutable `predict()` function, one frozen evaluation harness. The agent edits only the model; the scorer cannot be edited. WRMSSE 0.807 → 0.542. The gate here is empirical, not exact, so the authors state the gain needs more windows before it is trusted. See `@sources/arxiv-beyond-brute-force-automl-forecasting-2612.07372.md`.

The pair gives the useful boundary. An exact gate permits an unattended loop and a repeatable number. An empirical gate still works, but the number it produces is an optimisation target, not a measurement.

## Snippets

> "iteratively implements, verifies, and benchmarks each candidate under a measurement-gated optimization loop"
> — [Source: arxiv-2607.18171]
