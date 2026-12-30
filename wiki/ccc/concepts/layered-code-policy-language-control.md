---
title: Layered code → policy → language control — the model writes the reactive layer
type: concept
related:
  - sources/arxiv-2612.39739-the-harness-one-agent-harness-for-anything-that.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: when every action waits for a model call, where should the fast loop go instead?

From The Harness (arXiv 2612.39739), an open platform for robots, desktops, and games.

## Narrative

Classical control systems split into layers that run at different rates: a deliberative layer decides what to do, a sequencing layer runs skills, and a reactive layer closes fast feedback loops. A foundation model that selects every action collapses all three into the deliberative layer. A trained action model has no deliberative layer.

The Harness restores the hierarchy by making the foundation model a **coding agent**. Its decision order is:

1. **Code.** The model writes programs that perceive, act, and check their own results.
2. **Learned policy.** Programs call trained action models as bounded skills where code falls short.
3. **Language model.** The model is consulted on events, not on every action.

Agent-written guards react at every step without a model call, and a fixed shield checks every command. Models, skills, tools, embodiments, and benchmarks enter through configuration.

The measured effect is large where latency matters. In Minecraft the reflex tree responds in 0.001 s median against 2.25 s for a model reply. On OSWorld, the harness succeeds on 59.4% of 361 tasks vs 46.4% for a GUI policy alone, and 99.5% of its successes come from programs over skills rather than GUI-model calls. The "code first, then learned policy, then LM" ordering is the reusable design rule.
