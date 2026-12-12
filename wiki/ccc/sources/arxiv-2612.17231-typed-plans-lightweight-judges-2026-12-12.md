---
title: Typed plans, lightweight judges — verification for tool-calling agents (2026-12-12)
type: source
tags: [source, arxiv, tool-calling, verification, agent-harness, ccc-primary]
keywords: [typed-ir, jev, plan-verification, help-harm-ratio, bfcl]
related:
  - "@game-dev-wiki/concepts/agent-harness-castle-project.md"
  - "@game-dev-wiki/concepts/runtime-nl-criteria-verification.md"
read_status: read
source_type: arxiv-paper
source_url: https://arxiv.org/abs/2612.17231
maturity: draft
updated: 2026-12-12
---

## Raw Concept

**arXiv:2612.17231** — A typed intermediate representation plus a lightweight decision-only verifier for tool-calling agents. Akshat Pandey, Aryan Jain, Sarwari Mallela and Kotiya Mohith Goud, IIIT Hyderabad. Submitted 10 December 2026. Category cs.AI.

Location: `research to be indexed/game-dev/arxiv-2612.17231-typed-plans-lightweight-judges-rethinking-repres.pdf`.

**Home wiki: CCC.** The paper is agent tool-calling architecture and verification. It has no game-development content. This page inventories the source and records the harness lesson.

## Narrative

### The proposal [CONFIRMED]

The architecture has three parts:

1. A Qwen3-4B planner writes a typed IR. The IR states data references, return types and a safe/danger tag.
2. JEV, a decision-only verifier, returns label probabilities under a fixed threshold. It screens the plan before execution and each step after it.
3. A 27B editor and judge run only when JEV flags a problem.

The contrast is a large reviewer model on every call, or a graph plus search.

### Results [TENTATIVE]

| Metric (BFCL Non-Live) | Typed plans | Reinforced Agent baseline |
|------------------------|-------------|---------------------------|
| Relevance | 91.2 | 91.8 |
| Reviewer calls | 1× | 9.5× more |
| Harm rate | 0.6% | 11.7% |
| Help : harm | 9.1:1 | 3.1:1 |

LoRA tuning raises relevance to 94.9. Typed IR keeps a better help : harm ratio than a graph plan (9.1:1 against 3.7:1). The paper reports similar behaviour on TaskBench and τ2-bench. Authors released a 19K-plan LoRA dataset.

### Why game-dev keeps a copy [TENTATIVE]

The castle and Godot harnesses call tools: edit a scene, run a headless test, inspect a log. An LLM reviewer on every call is slow and non-deterministic. This paper supports the design this wiki already prefers:

- **A cheap deterministic gate before and after each tool call.** A threshold on a small verifier is predictable. A generative reviewer is not.
- **A typed plan instead of free prose.** Explicit data references and return types make an inconsistency visible to a rule, not only to a judge.
- **The heavy model only on a flag.** Cost drops when the reviewer is selective.

This overlaps @concepts/runtime-nl-criteria-verification.md, which checks an agent trace against many plain-text rules with cheap branches and a three-way label. The two agree on the shape: a cheap shared-prefix or decision-only check, and a heavy call only when needed.

### Cross-wiki

- Primary: @ccc-wiki, for tool-calling agent architecture.
- Related: @concepts/runtime-nl-criteria-verification.md, @concepts/agent-harness-castle-project.md.

## Snippets

```
"Typed plans with selective, probabilistic verification thus match a large reviewer at a fraction of the cost."
"an LLM reviewer can hallucinate, so it may approve a wrong plan or break a correct one, and the outcome cannot be predicted in advance"
```

## Dead Ends

- No game, engine or asset content. Benchmarks are BFCL, TaskBench and τ2-bench.
- Not distributed from this wiki. Route to CCC.
