---
title: "AnchorOpt: Structured Runtime Optimization in Agent Harnesses (arXiv 2612.25069)"
type: source
related:
  - concepts/instance-adaptive-harness-optimization.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.25069-anchoropt-structured-runtime-optimization-in-age.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AnchorOpt: Structured Runtime Optimization in Agent Harnesses |
| Authors | Wei Sun, Tenzin Gyaltsen, Ruofeng Liu, Linh Tran |
| Affiliation | IBM Research; MIT |
| Type | Preprint, arXiv:2612.25069v1 [cs.AI] |
| arXiv | 2612.25069, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.25069-anchoropt-structured-runtime-optimization-in-age.pdf` |
| URL | https://arxiv.org/abs/2612.25069 |
| Pages | 28 |
| Read status | read |

## Narrative

### What the paper is

AnchorOpt is a framework for optimizing runtime decisions inside an agent harness: tool calls, persistent-state writes, retrieval, error recovery and termination [Source: arxiv-2612.25069-anchoropt-structured-runtime-optimization-in-age.pdf p.1]. It keeps the existing agent loop and optimizes conditional interventions at exposed runtime decision boundaries.

### Method

- **Backward localization** identifies consequential decisions from residual failures.
- The optimizer searches local policies under signals available at a boundary, then expands the signal representation when search stalls.
- Accepted controllers are installed sequentially; residual failures are re-mined and candidates are evaluated against the evolving incumbent by downstream task value.
- Each controller has explicit activation and execution semantics. Evaluated on BFCL Agent Memory and AppWorld.

### Key results

- On BFCL TRAIN+DEV, Gemma 4 12B improves from 25.4% to 45.7% (+20.3 pp), Granite 4.2-8B from 38.9% to 49.8% (+10.9 pp), and Opus -> Granite 4.1-8B from 30.0% to 37.6% (+7.6 pp) [p.7].
- At common token budgets, AnchorOpt achieves higher TRAIN+DEV success in five of six comparisons [p.11].
- Frozen composition with GEPA adds further test gains on two hosts. Neither result establishes uniform superiority [p.11].
- Cross-host transfer, repeated-execution reliability and constraint-mitigation trade-offs are evaluated.

### Why it matters and where it belongs

This is a ccc harness-optimization source for @concepts/instance-adaptive-harness-optimization.md. It gives a structured search space for harness edits: where to intervene, what to observe, what action is feasible, and how to add controllers sequentially.

### Limits

AnchorOpt optimizes runtime control within an existing harness, not its architecture. The controller space limits expressiveness, and sequential optimization may miss joint changes. Empirical acceptance does not guarantee safety or generalization [p.11]. Author-only numbers are [TENTATIVE].

## Snippets

> "First, backward localization identifies consequential decisions from residual failures, while runtime boundaries constrain observable signals and feasible interventions." [Source: arxiv-2612.25069-anchoropt-structured-runtime-optimization-in-age.pdf p.1]

> "At common token budgets, AnchorOpt achieves higher TRAIN+DEV success in five of six comparisons; frozen composition with GEPA shows further test gains on two hosts, though neither result establishes uniform superiority." [Source: ... p.11]

> "Gemma 4 12B TRAIN+DEV 25.4% 36.0% (+10.6 pp) ... 45.7% (+20.3 pp)" [Source: ... p.7]
