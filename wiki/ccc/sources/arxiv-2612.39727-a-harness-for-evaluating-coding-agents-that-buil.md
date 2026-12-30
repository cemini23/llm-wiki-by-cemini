---
title: "A Harness for Evaluating Coding Agents That Build Surrogate Models (arXiv 2612.39727)"
type: source
related:
  - concepts/harness-as-eval-artifact.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39727-a-harness-for-evaluating-coding-agents-that-buil.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | A Harness for Evaluating Coding Agents That Build Surrogate Models |
| Authors | Maxwell Bolt, Maurice Reimer, Ilias Bilionis |
| Affiliation | School of Mechanical Engineering, Purdue University |
| Type | Preprint, arXiv:2612.39727v1 [cs.CE] |
| arXiv | 2612.39727, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39727-a-harness-for-evaluating-coding-agents-that-buil.pdf` |
| URL | https://arxiv.org/abs/2612.39727 |
| Pages | 32 |
| Read status | read |

## Narrative

### What the paper is

The paper defines a harness for evaluating coding agents that build surrogate models for expensive simulators [p.1]. The formal contribution is **Harn**, a category-theoretic definition of the fixed harness around an agent: what is frozen for a fair evaluation and what may change [p.1].

### Method

- **Fixed:** the task, time limit, session isolation (a capsule), and grading on a golden test set the agent never sees. **Changeable:** only the tooling placed in the agent's socket [p.1].
- Ten surrogate problems from tabular data to PDE solves. Three arms: bare agent, guided agent with surrogate-modeling skills, and a planning agent with planning tools [p.1].
- Each problem run ten times per arm: 300 sessions total [p.1].
- Model: Claude Opus 5.5 at high effort through Claude Code [p.16].
- All 300 transcripts audited: no access to the golden test set, no downloads, no cross-session reads [p.13].

### Key results

- **283 of 300 sessions delivered a passing surrogate model** (94.3%) [p.1, p.13].
- By arm: bare 94/100, guided 92/100, planning 97/100 [p.13].
- 19 of 30 cells passed 10/10; Pr(θ ≥ 0.75 | S, R) = 0.958 with L0.95 = 0.762 [p.13].
- Tooling changed time use more than accuracy: 22 guided and 5 bare sessions ran to the time limit; no planning session did. Of 27 sessions at the limit, 26 never read the deadline file [p.13–14].
- Six sessions built a model that integrates the equations itself and pass; the task did not forbid this [p.13].

### Why it matters and where it belongs

This is the ccc source for @concepts/harness-as-eval-artifact.md. It gives a formal, testable statement of the frozen-vs-editable boundary for agent evaluation.

### Limits

Public problems, one model, one coding agent, ten runs per arm; the study states reliability per cell and does not rank arms except on the Autoinjector [p.16]. Author-only numbers are [TENTATIVE].

## Snippets

> "The task, the time limit, the isolation of each session and grading on a test set the agent never sees are frozen, and only the tooling given to the agent may change." [Source: arxiv-2612.39727-a-harness-for-evaluating-coding-agents-that-buil.pdf p.1]

> "The agents deliver a passing surrogate model in 283 of the 300 sessions." [Source: arxiv-2612.39727-a-harness-for-evaluating-coding-agents-that-buil.pdf p.1]

> "Changing the tooling changed how the agent spent its session more than it changed the accuracy of the surrogate model that was delivered." [Source: arxiv-2612.39727-a-harness-for-evaluating-coding-agents-that-buil.pdf p.16]
