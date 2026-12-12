---
title: "Step-level tool guardrails (CCC K312)"
type: concept
tags: [concept, guardrails, agent-safety, pre-execution, safety-utility, k312]
keywords: [StepGuard, StepGen, Balance-GRPO, pre-execution check, trajectory audit, ASR, over-defense]
related:
  - sources/arxiv-stepguard-step-level-guardrails-2608.24777.md
  - concepts/execution-fidelity-irreversible-agent-invariants.md
  - briefs/2026-08-28_ccc-k315-k324-sip-ready.md
  - concepts/intent-as-a-tool-misalignment-signal.md
  - concepts/tool-argument-privacy-minimization.md
  - entities/skills/step-gate.md
  - sources/arxiv-toolminimize-privacy-args-2608.24957.md
  - concepts/recognition-vs-enforcement-instruction-arbitration.md
  - entities/patterns/external-reference-monitor.md
  - sources/arxiv-recognition-without-enforcement-2608.28502.md
  - briefs/2026-08-31_ccc-pretooluse-scout-bm25-sip-ready.md
  - sources/arxiv-guardrailing-in-context-agentic-policy-design-2612.02844.md
  - sources/arxiv-agent-control-as-code-cross-plane-governance-2612.03493.md
  - concepts/context-specific-guardrail-policy.md
  - concepts/declarative-agent-control-plane.md
  - concepts/vendor-decision-model-tool-gates.md
  - sources/newsletter-rss-latent-space-2026-12-10-decision-models-for-security-gemini-leads-jev-is.md
maturity: draft
created: 2026-08-26
updated: 2026-12-12
---

## Relations

- `@sources/arxiv-stepguard-step-level-guardrails-2608.24777.md`
- `@concepts/execution-fidelity-irreversible-agent-invariants.md`

## Raw Concept

The question: where should an agent guardrail look? Answer from StepGuard [Source: wiki/sources/arxiv-stepguard-step-level-guardrails-2608.24777.md]: at **each candidate tool action before execution**, plus post-hoc trajectory audits — not only at the final answer.

## Narrative

Trajectory-level guards see damage after it happens; final-answer checks miss harmful intermediate steps entirely. StepGuard's contributions CCC adopts as policy:

1. **Gate the step, not only the run.** Check the exact tool call against its context before it executes; audit full trajectories afterwards.
2. **Context-matched supervision.** Safe and unsafe training variants share a prefix and diverge only at the risky step — so the guard learns decision boundaries, not surface patterns. Benign tool-look-alikes stop it from keying on tool identity.
3. **The safety–utility dial is explicit.** Balance-GRPO reweights advantages by the observed safe/unsafe accuracy gap; guards are *tuned* between over-defense and under-defense, and that tuning is a real cost (ASR −77.3% for ~2.8 utility points).

Pairs K239 preview-before-effect (`@concepts/execution-fidelity-irreversible-agent-invariants.md`): preview is the human-facing form of the same gate; StepGuard is the automated form.

**Shipped 2026-08-31** — real Claude Code PreToolUse hook for CCC: `scripts/claude_pretooluse_step_gate.py`, wired into `~/.claude/settings.local.json` (matcher `Bash|Write|Edit`, timeout 5s) by `scripts/install_pretooluse_step_gate.sh`. It runs the closed `step_gate.classify` on every Bash/Write/Edit call and **denies only HOLD** (`permissionDecision: deny` + "Operator OK required" message); PROCEED and ESCALATE always allow — deny-on-ESCALATE would freeze the session (the K312 safety–utility dial, over-defense cost). `STEP_GATE_HOOK=0` kill switch. The operator-invoked CLI `scripts/step_gate.py check` remains for pre-step classification. No trainer runtime (`wont_wire`). Cybersec steal brief written.

| Confidence | `[CONFIRMED]` — AgentDojo + AgentDyn evals vs no-guard baseline |
|------------|------------|

## Snippets

> "a step-level guard model that can audit completed agent trajectories and check tool actions before they are executed" [Source: arXiv 2608.24777 abstract]

> "reduces mean ASR by 77.3% … while mean utility drops by only 2.8 points" [Source: arXiv 2608.24777 abstract]
