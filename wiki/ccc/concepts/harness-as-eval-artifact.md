---
title: "Harness as eval artifact — Creation + Evolution stages (CCC K334)"
type: concept
tags: [concept, harness-evolution, evaluation, creation, evolution, integration-verify, policy, k334]
keywords: [2609.01437, HarnessDev, harness creation, harness evolution, eval artifact, held-out transfer, state never fires, integration verify]
related:
  - sources/arxiv-harness-leverage-across-model-size-2611.21407.md
  - sources/arxiv-stembench-postdoc-level-science-2611.24321.md
  - concepts/harness-completion-gate-progress-effect.md
  - concepts/specification-anchored-benchmark-anchors.md
  - concepts/application-level-optimization-eval.md
  - sources/arxiv-harnessdev-harness-creation-evolution-2609.01437.md
  - concepts/meta-harness-optimization-hitl-eval-contract.md
  - concepts/stratified-harness-evolution.md
  - concepts/vague-goal-self-evolution.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
  - concepts/phase1-adopt-wire.md
  - briefs/2026-09-02_ccc-k333-k336-sip-ready.md
  - concepts/harness-component-lifecycle-reasoning.md
  - concepts/meta-harness-continual-improvement.md
  - concepts/environment-evolution-terminal-agents.md
  - sources/arxiv-environment-evolution-terminal-agents-2609.04128.md
  - concepts/headless-claude-code-controlled-eval-lane.md
  - concepts/benchmark-maintenance-debt.md
  - concepts/task-efficient-eval-cached-traces.md
  - sources/arxiv-benchmarks-as-software-terminal-bench-2611.08417.md
  - concepts/recursive-harness-hot-reload.md
  - sources/arxiv-controlharbor-control-design-coding-agents-2611.16867.md
  - sources/arxiv-analoglayoutworld-agentic-analog-layout-2611.16991.md
  - concepts/generation-verification-gap-agent-artifacts.md
  - concepts/eval-integrity-minimum-standards.md
  - entities/tools/harbor.md
  - entities/tools/analoglayoutworld.md
  - sources/arxiv-generalist-terminal-use-agents-aviation-event-extraction-2612.04222.md
  - sources/arxiv-pqcmigrate-bench-post-quantum-migrations-2612.06106.md
  - sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md
  - concepts/terminal-agent-evidence-extraction.md
  - concepts/backward-compatible-migration-benchmark.md
  - concepts/private-test-set-leaderboard.md
  - sources/newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md
  - sources/arxiv-2612.39727-a-harness-for-evaluating-coding-agents-that-buil.md
maturity: draft
wire_status: policy_wired
wire_target: ".cursor/rules/cemini-phase1-policy-wires.mdc"
created: 2026-09-02
updated: 2026-12-30

---

## Relations

- `@sources/arxiv-harnessdev-harness-creation-evolution-2609.01437.md`
- `@concepts/meta-harness-optimization-hitl-eval-contract.md`
- `@concepts/stratified-harness-evolution.md`
- `@concepts/vague-goal-self-evolution.md`
- `@concepts/bounded-self-refinement-vs-rsi-taxonomy.md`
- `@concepts/phase1-adopt-wire.md`
- `@briefs/2026-09-02_ccc-k333-k336-sip-ready.md`
- `@concepts/headless-claude-code-controlled-eval-lane.md` — headless Claude Code controlled eval lane (K407/K410)

## Raw Concept

The question: when agents "improve themselves," should we score task answers or the harness that produces them? Answer from HarnessDev (K334) [Source: wiki/sources/arxiv-harnessdev-harness-creation-evolution-2609.01437.md]: score the **runnable harness** as the eval artifact — Creation and Evolution are distinct, unstable, and require integration verify.

## Narrative

**Shift the eval unit.** Traditional agent benchmarks grade terminal outputs. HarnessDev grades **harness infrastructure**: orchestration loops, tool interfaces, memory/state hooks, and whether the harness **actually runs** the intended control flow. A pretty harness on paper that never triggers its state machine is a failure mode, not a partial success.

**Two stages (distinct skills):**

| Stage | Agent task | Failure mode |
|-------|------------|--------------|
| **Creation** | Build a runnable harness from a task spec | Scaffolds exist but lag human references on code/search |
| **Evolution** | Iterate harness from behavioral feedback | Visible gains unstable; partial held-out transfer; model-dependent |

**Evidence lines:**

- **Visible feedback ≠ held-out transfer** — evolution loops show improvement on the feedback channel that does not fully survive held-out evaluation.
- **Executor swap negates gains** — harness evolution tied to one model may not transfer when the executor changes.
- **State defined ≠ state fired** — memory and state components appear in generated code but **never execute** at runtime; static review misses this; **integration verify required** (execution traces, required-hook coverage).

**Extension (2026-11-14).** Two benchmarks grade a single artifact against an external specification, and both show a wide generation-to-verification gap. AnalogLayoutWorld produces a GDS layout in 91.1% of attempts and acceptance in 21.3%. ControlHarbor reaches the reference return on parity tasks in a minority of sessions, and controllers tuned for return fail under perturbation. The eval unit is right; the acceptance test still needs held-out seeds and a second quality axis. See `@concepts/generation-verification-gap-agent-artifacts.md`.

**CCC policy lines (wire `policy_wired`):**

- **Evaluate harness infrastructure, not only answers** — pairs `@concepts/meta-harness-optimization-hitl-eval-contract.md` K281 (external eval contract), `@concepts/stratified-harness-evolution.md` K313 (hidden selection tasks), `@concepts/vague-goal-self-evolution.md` K332 (proxy self-eval failure).
- **Creation and Evolution are separate capabilities** — do not assume one-shot harness generation implies stable evolution.
- **Never auto-evolve `.cursor/skills`** — harness self-edit remains high-blast HITL (pairs K162 bounded self-refinement, K237 misevolution).
- Project page only — **no public SPDX** → no clone; runtime `wont_wire`.

| Confidence | `[CONFIRMED]` — benchmark results from the paper; policy is CCC synthesis |
|------------|------------|

## Snippets

> "Evaluate the runnable harness — not the terminal task output alone." [Source: wiki/sources/arxiv-harnessdev-harness-creation-evolution-2609.01437.md — K334 policy line]

> "State components defined in code often never fire at runtime — integration verify is mandatory." [Source: wiki/sources/arxiv-harnessdev-harness-creation-evolution-2609.01437.md — K334 policy line]
