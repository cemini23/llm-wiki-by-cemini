---
title: The agent harness as a learned program, not fixed scaffolding
type: concept
maturity: draft
related:
  - sources/arxiv-modharness-rl-2611.18533.md
  - sources/arxiv-harnessnet-neural-feedback-control-2612.12582.md
updated: 2026-12-10
---

## Raw Concept

Question this page answers: should the harness around an agent be hand-written and frozen, or learned alongside the model?

From ModHarness-RL (arXiv 2611.18533).

## Narrative

Most agentic RL fixes the harness while training the model. The paper's argument is that the right harness depends on the domain, the data and the model, and shifts as the model improves — so it should be a learned object.

The construction splits the harness into two programs over a structured record of the interaction:
- **Compression** decides what of the accumulated history enters the context.
- **Steering** supplies guidance when behaviour deviates.

During RL, candidate programs are proposed from recent trajectories, verified by execution, and replayed over past trajectories. The harness therefore tracks the model's changing behaviour rather than staying at its initial guess.

Reported result: held-out improvement over a fixed-harness baseline in most settings, on CodeSearch, ALFWorld and BIRD SQL, with 1.5B to 8B models.

Transferable idea, independent of RL: context assembly and deviation guidance are two distinct, separable levers. A harness that only tunes context (retrieval, summarisation) and never tunes guidance is leaving one lever fixed.

[TENTATIVE] One paper's abstract. The "most settings" qualification is load-bearing and the failure cases are not described there.

### Second mechanism: a neural controller (HarnessNet)

HarnessNet (`@sources/arxiv-harnessnet-neural-feedback-control-2612.12582.md`) learns a different object: a controller that emits one executable control per step.

| Step | What the controller chooses |
|---|---|
| request | Ask the frozen LLM |
| run | Execute a command the LLM proposed earlier |
| read | Read an environment output |
| finish | Stop the episode |

Two properties make it learnable:

- a control can **refer** to earlier text, and the runtime copies it exactly;
- a control factorises into an **operation** and its **arguments**.

Training is behavioral cloning of an engineered harness, then group-relative RL from task outcomes. The LLM and environment stay frozen. On AppWorld, cloning matches the engineered harness at 86.0%; two GRPO updates from 48 rollouts raise success to 91.2%. Six of the seven gains are cases where cloning had emitted an invalid control or run out of budget.

The contrast with ModHarness-RL is useful:

| Method | Learned object | Search form |
|---|---|---|
| ModHarness-RL | Compression and steering programs | Program proposal and replay |
| HarnessNet | Per-step control policy | Neural policy plus group-relative RL |

Both agree on the main claim: the harness is a learned layer, not fixed scaffolding. HarnessNet adds a measurement: operation choice explores far less than token choice, so operation temperature must be a separate dial.

## Snippets

> "a harness for agentic RL can be learned from the task's data and evolved with the model."
