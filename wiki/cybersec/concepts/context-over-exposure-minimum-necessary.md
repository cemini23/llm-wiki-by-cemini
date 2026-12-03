---
title: "Context over-exposure — minimum-necessary release enforced outside the model"
type: concept
related:
  - sources/arxiv-askwearables-minimum-necessary-context-2611.36646.md
  - concepts/inadvertent-context-leakage.md
  - concepts/asleval-privacy-exposure-displacement.md
  - concepts/agent-runtime-identity-adr.md
  - concepts/agent-least-privilege-tool-selection.md
  - concepts/indirect-prompt-injection-boundary.md
maturity: draft
updated: 2026-12-03
---

## Raw Concept

The question this page answers: **is putting too much personal data into an agent's context a harm on its own, and can a broker limit it in code?** Primary source: @sources/arxiv-askwearables-minimum-necessary-context-2611.36646.md.

## Narrative

Privacy evaluations of LLM agents usually ask whether the model leaks. That measures the output, not the input. AskWearables argues the step before the leak is already a harm. It names the failure **context over-exposure**: the model's context receives personal data beyond what the task requires. A question about last night's sleep does not need six weeks of heart rate, workouts and body weight. A connector that puts the whole export in the prompt delivers all of it. A tool server makes all of it one call away.

The principle comes from the HIPAA "minimum necessary" standard, borrowed for consumer wearable data. The API-security analogue is Excessive Data Exposure, now Broken Object Property Level Authorization. An interface that returns more fields than its client needs, and relies on the client to filter them, is a vulnerability in its own right. An agent given a raw record is exactly such a client.

### Exposure is not leakage

| Term | What it describes | Why it matters |
|------|-------------------|----------------|
| Exposure | What enters the model's context | Data in the provider's context is outside the user's control, whatever the model does next |
| Leakage | What leaves the model's output | Models are unreliable filters; strong models leaked 25.68–38.69% even when told to protect privacy |

Contextual-integrity violations rise with the number of context entries and accumulate across runs. Anything in the context can also be extracted by injected instructions. So the minimization must happen before the model sees the data.

### The broker pattern

Three jobs leave the model: what to compute, what to release, and how to say it.

| Component | Job | Security property |
|-----------|-----|-------------------|
| Planner | An LLM sees only the question and a metric catalog | It never sees the stored record |
| Compute engine | Fixed, tested code over a metric layer | The model neither writes nor runs the code |
| Policy gate | Deterministic checks: token, grant, expiry, metrics, purpose, window, release level, daily limit | Deny by default; outside the model |
| Release levels | Flag, bucket, values, raw; the gate picks the coarsest that answers | A threshold question returns a flag, not nightly durations |
| Receipts | Append-only, hash-chained per user, anchored daily | Every release and every denial is auditable |

The gate coarsens rather than denies when a grant cannot answer at a finer level. The reason is behavioral. A denial pushes the agent to retry with other phrasings, which does not reduce exposure.

### Why this is a security page and not only a privacy page

Three parts of the design are reusable controls:

1. **Deterministic policy outside the model.** The same rule as authorization in the harness. A model may not be trusted to decide its own disclosure ceiling.
2. **Purpose-bound, per-agent grants.** This is least privilege applied to a data release, not only to a tool call.
3. **Hash-chained receipts for denials as well as releases.** ADR-style audit telemetry for data access.

### Limits to record

- The broker was less accurate on answerable PHIA questions (50% against 56%). Data minimization can cost utility.
- The study adds a planner model to the loop, so part of any accuracy gain may come from a larger model, not from computing in code.
- The daily release limit was not exercised. The authors name reconstruction-from-aggregates as a residual risk that the limit only partly addresses.
- `[NEEDS VERIFICATION 2026-12-03]` The paper states no public code. Check whether a repository exists before planning a reimplementation.

Related: @concepts/inadvertent-context-leakage.md (refusal is not the absence of leak), @concepts/asleval-privacy-exposure-displacement.md (session-level privacy eval), @concepts/agent-runtime-identity-adr.md (receipts as audit trail).

## Snippets

> "The principle at stake is data minimization." [Source: arxiv-2611.36646 p.2]

> "We keep exposure, a property of the model's input, distinct from leakage, a property of its output." [Source: arxiv-2611.36646 p.2]

> "AskWearables makes the release ceiling deterministic: the grant, the level and the window are enforced in code, while what is requested within that ceiling is still chosen by the planner and the agent." [Source: arxiv-2611.36646 p.4]
