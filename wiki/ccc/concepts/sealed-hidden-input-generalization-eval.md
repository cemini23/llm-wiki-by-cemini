---
title: "Sealed hidden-input eval — score the artifact on data the agent never saw"
type: concept
related:
  - sources/arxiv-rsi-exam-hidden-input-generalization-2612.12838.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
  - concepts/eval-integrity-minimum-standards.md
  - concepts/verifiable-deterministic-agent-benchmarking.md
updated: 2026-12-10
maturity: draft
---

## Raw Concept

Question this page answers: when an agent improves a method in a loop, how do you measure the improvement and not the loop?

From RSI-Exam 1.0 (`@sources/arxiv-rsi-exam-hidden-input-generalization-2612.12838.md`).

## Narrative

### The failure it catches

An agent that revises a method against visible data can raise the visible score while the hidden score stays flat or falls. This is overfitting by iteration. A benchmark that returns the score during the run rewards it.

### The gate

1. Give the agent visible inputs and a self-check.
2. Let it save and choose versions.
3. Run the final artifact **once** on hidden inputs in a fresh container.
4. Never return the hidden score to the agent.

The score then measures the method, not the agent's search history. Any precomputed answer fails, because the artifact must produce outputs at verification time.

### What the design needs

| Requirement | Reason |
|---|---|
| Disjoint hidden inputs | Otherwise the visible run leaks the test set |
| Separate container | The agent cannot read hidden data or edit the verifier |
| Validity check before scoring | An invalid artifact scores zero, not a partial score |
| Fixed scale | Starter, reference, and ceiling make tasks comparable |
| Version log | Each score traces to a change |

### Evidence from RSI-Exam

- All 19 systems scored lower on hidden inputs. Mean loss 14.2%; range 8.1% to 20.4%.
- The ranking changed. GPT-6 Astra was second on visible and fourth on hidden.
- The five strongest systems built their own held-out check in 35 of 40 rollouts and rejected visible-only gains in 35. The five weakest did so in 9 and 11.

The association is not causal. The authors say so. But the direction is clear: verification discipline tracks score.

### Use in this workspace

Any Cemini eval that lets an agent iterate needs this shape. A smoke test that the agent can see is a self-check, not a grade. Keep a disjoint held-out slice, and do not return its score during the run.

## Snippets

> "The verifier runs the submitted method itself and never returns the score to the agent." [Source: arxiv-2612.12838-rsi-exam-1-0-benchmarking-recursive-self-improve.pdf p.3]

> "when an agent repeatedly revises a method against visible data, its score on these data keeps increasing, while its score on unseen data may not improve." [Source: same, p.3]
