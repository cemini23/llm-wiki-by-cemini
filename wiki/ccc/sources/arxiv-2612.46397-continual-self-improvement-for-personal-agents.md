---
title: "Continual Self-Improvement for Personal Agents (arXiv 2612.46397)"
type: source
related:
  - concepts/continual-harness-online-self-improvement.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46397-continual-self-improvement-for-personal-agents.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Continual Self-Improvement for Personal Agents |
| Authors | ModelScope (Junming Liu, Zhicheng Zhang, Gongsheng Li, Yuze Zhao, Yingda Chen) |
| Affiliation | ModelScope |
| Type | Preprint, arXiv:2612.46397v1 [cs.AI] |
| arXiv | 2612.46397, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46397-continual-self-improvement-for-personal-agents.pdf` |
| URL | https://arxiv.org/abs/2612.46397 |
| Pages | 20 |
| Read status | read |

## Narrative

### What the paper is

An open-source framework for data-free agentic recursive self-improvement (RSI) for personal agents [p.1]. One shared policy acts as both task proposer and solver inside isolated, tool-equipped executable environments [p.1].

### Method

- **Curriculum.** Coverage-oriented initialization via knowledge trees, local embedding-space seed sampling, and user-supplied context [p.1].
- **Task construction.** Artifact-first do–check–describe: the policy builds an artifact, an API model drafts a Python verifier against the workspace, and the task statement is written after mutation testing [p.1].
- **Rewards.** Empirical pass rates drive a shifted-Gaussian difficulty reward peaking near 25% success, paired with within-group novelty scoring [p.1].
- **Optimization.** Proposer and solver trajectories are trained jointly with GRPO [p.1].
- **Memory.** An experimental parametric module, Memory Pendant, couples through a learned token-level router [p.1].

### Key results

- Self-evolved Qwen3 instruct models at 4B, 8B, and 14B gain on ten reasoning, knowledge, and coding benchmarks: mean +1.73, +0.94, and +0.75 pp [p.1, p.9].
- The 4B model improves on all ten; 8B and 14B improve on seven [p.1, p.9].
- 4B: HumanEval +5.49 points (nine problems), HumanEval+ 73.17 to 75.61, AIME'25 +2.81, SuperGPQA +0.86, MMLU-Pro +0.68 [p.9].
- Personalization: on a four-choice prediction task derived from PersonalWAB, fine-tuning on each user's own history yields a mean paired gain of 3.33 pp across 100 users [p.1].
- A shared adapter trained on other users can also improve accuracy with the same user context [p.1].

### Why it matters and where it belongs

This is the ccc source for @concepts/continual-harness-online-self-improvement.md. It is an open recipe for bootstrapping tasks and verifiers without a curated dataset.

### Limits

Generated verifiers can miss parts of a task, and a rising pass rate can reflect easier tasks. One main run per scale; personalization covers one shopping domain [p.15]. Author-only numbers are [TENTATIVE].

## Snippets

> "Without a curated training set of problems and solutions, self-evolved Qwen3 instruct models at all three scales achieve higher mean scores across ten reasoning, knowledge, and coding benchmarks." [Source: arxiv-2612.46397-continual-self-improvement-for-personal-agents.pdf p.1]

> "The 4B model improves on all ten, gaining 1.73 percentage points on average." [Source: arxiv-2612.46397-continual-self-improvement-for-personal-agents.pdf p.1]

> "In a separate experiment, fine-tuning on each user's own history yields a mean paired gain of 3.33 percentage points across 100 users." [Source: arxiv-2612.46397-continual-self-improvement-for-personal-agents.pdf p.1]
