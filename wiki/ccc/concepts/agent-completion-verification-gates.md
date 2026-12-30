---
title: Agent completion verification gates — stop babysitting agent runs
type: concept
tags: [concept, claude-code, verification, harness, k72]
keywords: [ericosiu, completion-proof, verification-gate, agent-babysitting, done-criteria]
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-11-16-software-engineering-after-code-becomes-cheap-wi.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-18-software-factories-and-code-reviews-with-harjot.md
  - sources/newsletter-rss-latent-space-2026-11-20-the-war-against-slop-and-an-emerging-weapon-to-f.md
  - sources/arxiv-scientific-coding-finite-element-analysis-2611.21176.md
  - concepts/harness-completion-gate-progress-effect.md
  - concepts/self-verification-failure-taxonomy.md
  - concepts/formal-verification-faithfulness-gap.md
  - concepts/claude-premortem-skill.md
  - entities/patterns/full-prompt-goal-template.md
  - entities/tools/openspec.md
  - concepts/subagent-orchestration.md
  - concepts/cross-wiki-tool-eval-inventory.md
  - concepts/continual-harness-online-self-improvement.md
  - concepts/enterprise-auto-mode-telemetry-rollout.md
  - concepts/claude-code-subagent-templates.md
  - concepts/nine-stage-agent-team-production.md
  - concepts/agentic-pm-review-artifacts.md
  - concepts/system-scaling-harness-agentic-ai.md
  - concepts/agent-rubrics-self-correction.md
  - concepts/agent-five-gate-org-chart.md
  - concepts/ship-subagent-writer-reviewer-tester.md
  - concepts/agent-harness-operational-definition.md
  - concepts/progressive-autonomy-incident-resolution.md
  - sources/arxiv-where-llm-agents-get-stuck-debugging-databases-2611.17304.md
  - concepts/execution-bound-evidence-certification.md
  - concepts/evidence-grounded-debate-stopping.md
  - concepts/program-scoped-dependency-verification.md
  - sources/arxiv-preflight-last-mile-verification-2611.31110.md
  - sources/arxiv-quasar-quantum-advantage-screening-2611.27778.md
  - sources/arxiv-canon-canonical-differential-equations-2611.33100.md
  - sources/arxiv-beyond-self-critique-epistemic-convergence-2611.27839.md
  - sources/arxiv-pieq-provenance-isolated-epistemic-quorums-2611.32032.md
  - sources/arxiv-lesionagent-training-free-tumor-tracking-2611.27876.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-24-the-pragmatic-engineer-essay-challenge-category.md
  - concepts/generation-verification-gap-agent-artifacts.md
  - concepts/production-state-access-bottleneck.md
  - sources/arxiv-agent-harness-operational-definition-2606.10106.md
  - sources/arxiv-autonomous-hyperscale-incident-resolution-2606.09122.md
  - concepts/self-harness-model-specific-improvement-loop.md
  - sources/arxiv-self-harness-improve-themselves-2606.09498.md
  - concepts/agent-verification-patterns.md
  - concepts/state-located-harness-edit-testing.md
  - sources/newsletter-rss-latent-space-2026-12-12-ainews-gpt-63-astra-openais-11th-birthday-gift-i.md
  - concepts/channel-fracture-cross-agent-memory-delivery.md
  - sources/arxiv-channel-fracture-cross-agent-memory-2606.04896.md
  - concepts/perspectivegap-orchestration-prompting.md
  - sources/arxiv-perspectivegap-multi-agent-orchestration-2606.08878.md
  - concepts/llm-as-orchestrator-failure-modes.md
  - concepts/orchestration-reward-modeling-orch-rm.md
  - concepts/seagym-self-evolving-harness-evaluation.md
  - sources/arxiv-seagym-self-evolving-harness-eval-2606.17546.md
  - concepts/specification-driven-scientific-workflow-management.md
  - sources/arxiv-specification-to-execution-scientific-workflow-2606.18425.md
  - concepts/handoff-validity-agent-harness.md
  - sources/arxiv-agentic-eda-handoff-2606.19795.md
  - concepts/gatekeeper-layered-agent-evaluation.md
  - sources/arxiv-gatekeepers-layered-eval-quantum-vqe-2606.18422.md
  - concepts/claim-drift-automated-research.md
  - sources/arxiv-xcientist-research-harness-claim-drift-2606.18874.md
  - concepts/externalized-research-synthesis-validation.md
  - entities/tools/xcientist.md
  - concepts/autonomous-coding-agents-enterprise-data.md
  - sources/arxiv-data-intelligence-agents-dia-2606.19319.md
  - concepts/scalable-cua-training-pipeline.md
  - sources/arxiv-fara-scalable-cua-environments-2606.20785.md
  - concepts/recoverable-tool-reliability-hazards.md
  - sources/arxiv-toolbench-x-tool-environment-unreliability-2606.25819.md
  - concepts/orchestration-option-quantitative-metrics.md
  - concepts/cognitive-heuristics-llm-vuln-detection.md
  - concepts/substrate-constraints-coding-agent-oversight.md
  - sources/arxiv-steerability-via-constraints-coding-agent-oversight-2607.02389.md
  - concepts/agentic-online-rl-self-evolving-systems.md
  - concepts/client-as-first-order-harness-factor.md
  - concepts/agent-data-injection-attacks.md
  - concepts/cage-1-enterprise-agent-governance-eval.md
  - sources/arxiv-cage-1-enterprise-agentic-governance-2607.03510.md
  - concepts/hierarchical-bounded-agent-memory.md
  - concepts/modular-instruction-memory-learnable-selection.md
  - concepts/trustx-agent-risk-classification.md
  - concepts/verifiable-search-agent-environment.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
  - concepts/hierarchical-skill-stack-lazy-orchestration.md
  - sources/arxiv-recursive-self-improvement-survey-2607.07663.md
  - concepts/agent-optimizer-compounding-and-regression-control.md
  - concepts/solver-grounded-agent-numerics.md
  - sources/arxiv-smart-grids-agentic-tutorial-2607.18147.md
  - concepts/langgraph-stateful-workflow-pathways.md
  - concepts/production-agent-deployment-checklist.md
  - concepts/verifiable-deterministic-agent-benchmarking.md
  - sources/arxiv-agents-in-the-wild-deployment-2607.19336.md
  - sources/arxiv-langgraph-stateful-business-workflows-2607.19297.md
  - concepts/offensive-agent-ethics-oversight-posture.md
  - concepts/execution-fidelity-irreversible-agent-invariants.md
  - sources/arxiv-safety-invariants-irreversible-transitions-2608.00783.md
  - concepts/telemetry-deterministic-agent-failure-repair.md
  - sources/arxiv-agent-trajectory-sentinel-2608.02464.md
  - entities/tools/agent-trajectory-sentinel.md
  - entities/tools/datumpont-execution-fidelity.md
  - sources/arxiv-argus-long-horizon-agentic-runtime-2608.05144.md
  - concepts/verification-gated-persist-pivot-runtime.md
  - entities/tools/argus-agentic-runtime.md
  - concepts/agent-pr-volume-exceeds-human.md
  - concepts/streaming-trajectory-monitor-pre-execution-gate.md
  - sources/arxiv-ontrack-streaming-monitor-2610.12375.md
  - concepts/code-enforces-decisions-multi-fidelity-eval.md
  - sources/arxiv-bt-agent-behavior-trees-onboard-2610.13862.md
  - concepts/causal-intervention-evaluation.md
  - concepts/foundational-work-verification.md
  - sources/arxiv-knowing-when-to-intervene-2611.09792.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-25-how-anthropic-builds-software-in-2026-with-katel.md
  - concepts/coordination-cost-invariant.md
  - sources/arxiv-coding-agents-over-edit-2611.34875.md
  - concepts/coding-agent-over-edit-necessity.md
  - concepts/harness-repair-skill-consolidation.md
  - sources/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md
  - sources/arxiv-2611.37679-chiparc-auditable-multi-agent-rtl-generation.md
  - sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md
  - concepts/agent-code-review-economics.md
  - concepts/verifier-gated-shared-agent-memory.md
  - entities/tools/ramp-ai-infra.md
  - sources/newsletter-rss-latent-space-2026-12-01-how-gemini-4-put-google-deepmind-back-at-the-fro.md
  - sources/newsletter-rss-latent-space-2026-12-01-how-google-deepmind-post-trains-gemini-4-melvin.md
  - sources/newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md
maturity: draft
created: 2026-05-27
updated: 2026-12-30
cross-wiki-source: "@osint-wiki/sources/trading-posts-compilation-25-2026-05-27.md"
---

## Relations

- `@concepts/claude-premortem-skill.md` — pre-ship review; this page is **runtime completion** proof
- `@entities/patterns/full-prompt-goal-template.md` — explicit done criteria in `/goal` envelopes
- `@entities/tools/openspec.md` — acceptance criteria before merge
- `@concepts/subagent-orchestration.md` — parent must verify subagent return, not assume success
- `@concepts/bounded-self-refinement-vs-rsi-taxonomy.md` — K162 verification hierarchy for self-improve loops
- `@concepts/hierarchical-skill-stack-lazy-orchestration.md` — K164 tree routing (orthogonal to stop gates)
- `@concepts/execution-fidelity-irreversible-agent-invariants.md` — K239 I1–I7: preview-before-write fidelity for irreversible binds (pairs human checkpoint row)
- `@concepts/telemetry-deterministic-agent-failure-repair.md` — K242 deterministic recompute from tool results (0 FP on 1825 healthy)
- `@entities/tools/agent-trajectory-sentinel.md` — K242 MIT REFERENCE entity
- `@entities/tools/datumpont-execution-fidelity.md` — K239 invariant checklist entity

Cross-wiki: K72 Post 0 (@ericosiu).

## Raw Concept

K72 — **agent completion proof**: operators should not babysit every tool call; harness must expose verifiable **done** signals (tests green, lint clean, artifact exists) before the session claims completion.

## Narrative

### Pattern [TENTATIVE]

| Gate | Example |
|------|---------|
| Objective test | `pytest`, `wiki_lint.py`, build |
| Artifact check | file path + hash in response |
| Human checkpoint | only for irreversible prod writes |

### CCC fit

Pair with `@concepts/claude-premortem-skill.md` (what could fail) and `@entities/patterns/full-prompt-goal-template.md` (what done looks like).

**K151 Prebind Assurance (CAGE-1):** complements completion gates — prove control **before each binding action** (prod write, trade, send), not only at session end. See `@concepts/cage-1-enterprise-agent-governance-eval.md`.

**K111 channel fracture:** cross-agent memory/cron delivery must use **receiver-side proof** (read-back at target store) — writer tool success is insufficient; see `@concepts/channel-fracture-cross-agent-memory-delivery.md` CADVP CC-0 veto.

**K122 claim drift:** completion gates must prove the **claimed mechanism** survived implementation — not only that tests/lint passed; see `@concepts/claim-drift-automated-research.md` (semantic / experimental / mechanistic subtypes).

**K138 substrate constraints:** objective gates (`wiki_lint.py`, pytest, build) prove **session done**; **substrate constraints** (linters, types, module-local `Invariants:` docstrings) make agent output **auditable** before those gates run — small reviewer recall 54.5% → 90.9% with substrate + docs CLI (`@concepts/substrate-constraints-coding-agent-oversight.md`).

**K162 verification hierarchy (RSI survey):** when the session *is* a self-improvement loop, place the stop signal on this ladder and refuse weaker-only gates:

| Strength | Signal | Session-done example |
|----------|--------|----------------------|
| Strongest | Formal | schema / type / OpenSpec AC |
| High | Execution | `wiki_lint.py`, pytest, deploy smoke |
| Mid | Judges / rubrics | `/super-audit`, LLM rubric — advisory |
| Weakest | Intrinsic | “looks good” — never sole stop |

**NO-GO:** closed self-reward that rewrites its own pass criteria without a human. See `@concepts/bounded-self-refinement-vs-rsi-taxonomy.md`.

| Verdict | **REFERENCE (adopt in rules/skills)** |

### K253 Argus — verification-gated admission (2026-08-06)

K253 Argus: admit memories/skills/procedures only after **role-owned review + task-native verification**; persist when evidence supports; pivot on measured failure. Extends completion gates to **durable state evolution** over long horizons. See `@concepts/verification-gated-persist-pivot-runtime.md`.

### K444 OnTrack — the gate can fire *before* the action (2026-10-09)

`@concepts/streaming-trajectory-monitor-pre-execution-gate.md` (arXiv 2610.12375, OnTrack) adds what
these completion gates lack: a **synchronous L3 pre-execution gate** that checks an **irreversible**
tool call's declared prerequisites *before the tool runs* and can block it — the `PreToolUse` shape,
not the post-hoc `Stop` shape. Two rules transfer to any gate CCC writes: build the decision from
**per-step signals with a short grace window**, never from an aggregate score (*a score means
different things at different trajectory lengths*); and keep it a **policy gate, not a soundness
guarantee** — bounded by the schemas and harness metadata available. 2,294 SWE-agent traces: ~18%
compute saved, 83% of aborts correct.

### K447 BT-Agent — the same split, in the skill layer (2026-10-12)

`@concepts/code-enforces-decisions-multi-fidelity-eval.md` (arXiv 2610.13862) applies the same
"code enforces, model decides" split **inside each skill**: a model Actor selects a skill, but the
skill's **local guards recheck conditions every tick and interrupt execution without another model
call** (19 ms vs 3.2–3.9 s for the next decision), and the Actor **cannot modify the guards**. Its
second lesson is a gate-quality warning: a **fast text proxy does not prove deployable behavior**
(only 57.3% of text successes transfer to simulation) — a gate validated only on the cheap channel
can pass behavior the real channel fails.

### Anthropic API migration — shadow traffic as the gate (2026-11-25)

`@sources/newsletter-rss-pragmatic-engineer-2026-11-25-how-anthropic-builds-software-in-2026-with-katel.md`
gives a production case. A small team rewrote the Claude Messages API from Python to Rust in about
five months, with no Rust experts on the team and no strict code review. The old Python service
became the test harness: the Rust service shadowed it until responses matched. Engineers read
closely about 20% of the generated code.

The pattern is the same one this page already states, at migration scale. **Make the thing
verifiable, then stop reading it line by line.** The gate was a differential comparison against a
running oracle, not a human review.

### K458 Merge-readiness gate — passing is not mergeable (2026-12-03)

A passing gate and a merge gate measure different things. An agent-eval-loop plugin found **57% of
passing agent fixes were not merge-ready**; tuning raised Claude Code's merge-ready rate on Vue from
23% to 49%. `@sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md`

So a completion gate needs a merge step: clean merge onto the target branch, the full suite still
green after merge, no unrelated file churn. Behaviour alone is not enough.

### K459 Ramp — the gate stack and the human click (2026-12-03)

`@sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md` gives a
working stack: static analysis, unit tests, 3,500 end-to-end tests in about five minutes at ~0.1%
flakiness, then a nondeterministic AI testing agent whose tests are **thrown away** after each PR.
Feature flags guard every production change.

The accountability rule is the part worth copying. Stamp Buddy can approve a PR with no human
review, but **a human clicks deploy**, and the postmortem asks which guardrail was missing.
Autonomy moves into the gate; the irreversible action keeps a named owner.

### K460 Verifier-gated admission, not verifier-gated output (2026-12-03)

ChipArc goes one step past completion. A deterministic controller promotes a candidate only when the
verifier-measured result strictly improves, and records every decision for offline replay without
the model. See `@concepts/verifier-gated-shared-agent-memory.md`.

The caution it adds: the gate is only as good as the verifier. A passing test suite and a 24-test
regression both missed a protocol bug that a bounded formal check found. Choose the gate by the
question asked, not by convenience.

## Snippets

> "Agent completion proof / stop babysitting."
> — [Source: briefs/2026-05-27_k72-ccc-workflows-from-osint.md, Post 0]
