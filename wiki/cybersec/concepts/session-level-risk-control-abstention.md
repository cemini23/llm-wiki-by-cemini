---
title: "Session-level risk control — refusal makes the next answer riskier"
type: concept
related:
  - sources/arxiv-serc-session-level-risk-control-2612.03821.md
  - concepts/certified-selective-prediction-guardrails.md
  - concepts/chain-of-self-questioning-selective-abstention.md
  - concepts/contextual-authorization-agent-benchmark.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

The question this page answers: **what happens to an abstention certificate when the user can reword the question after a refusal?** Primary source: @sources/arxiv-serc-session-level-risk-control-2612.03821.md.

## Narrative

Selective answering has a clean story. Pick a threshold, abstain below it, and a conformal certificate bounds the mass of accepted wrong answers per query. The certificate treats each query as one draw from a fixed distribution.

A refused user rewords the question. The refusal is therefore not passive: it selects which intents come back. Intents the system answers confidently stop; intents it refuses return under new wording. The attempts at one intent are correlated, and the first accepted answer is a stopped selection, not a single query. No per-query quantity controls it.

The inflation is large and universal in the tested set. A per-query certificate at α = 0.10 delivered 0.20 to 0.24 accepted-wrong mass at five attempts with the maximum token probability, on every model and benchmark. Three weaker and stronger scores inflated as well. Risk is non-decreasing in attempts, and the paper gives the closed form.

### Session-level rule

Session-level risk control (SeRC) certifies the first accepted answer of a session over a fixed horizon. A retry passes only when a calibrated posterior of correctness clears a second threshold. Because the session loss only grows with the horizon, one certificate covers every stopping time of the user. On human-written rewordings SeRC answered 1.9 to 4.4 percentage points more sessions than memoryless rules at the same first-attempt rate.

### Why this matters for guardrails

Three practical consequences:

1. **A refusal is an intervention with side effects.** It changes the distribution of what the system sees next. Any metric computed per turn will understate session risk.
2. **Tightening the per-query threshold is the wrong fix.** Bonferroni restored validity and cut answered sessions from 0.508 to 0.198. The certificate stayed true and the product became much less useful.
3. **Session linkage is required.** The rule needs the attempt index and the refused history of the same intent. A stateless API that treats each request as independent cannot apply it.

### Relation to authorization, not just correctness

The same asymmetry appears in authorization. SudoBench found that a runtime check can block an unauthorized call but cannot complete a missing one, and that the joint pass rate stayed low even with full context (@concepts/contextual-authorization-agent-benchmark.md). SeRC adds the complementary fact: a block produces a retry, and the retry is not the same event as the first attempt. Both results argue against scoring a single turn and calling it safety.

### Limits

Calibration must match the deployment rewording process. Users whose paraphrases depend on knowledge correlated with correctness are covered only if calibration sessions come from the same population. The evaluation is factual question answering on open models. Production harness effects are outside the study.
