---
title: "DriveVerse — agentic driving world model (2612.17071)"
type: source
related:
  - concepts/agentic-robotics-harness.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation |
| Authors | Tianyi Yang, Chenjin Wang, Zexuan Wen, Tiangang Luo, Tianle Chen, Zihan Zhou, Jun Gao, Wenzheng Chen |
| Organisations | Peking University, BUPT, Sichuan University, University of Michigan, NVIDIA |
| arXiv | 2612.17071v1 [cs.RO] |
| Version date | 2026-12-10 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.17071-driveverse-agentic-driving-world-modeling-for-ge.pdf` |
| Retrieved | 2026-12-12 |
| URL | https://arxiv.org/abs/2612.17071 |
| Read status | skimmed (abstract, intro) |

## Narrative

### What it is

A driving simulator built from a video world model. A shared harness holds VLM subagents, a
traffic execution layer, and a controllable multi-view video generator.

- **Inner loop:** compose an event, control actors online, update the state, synthesise
  multi-view video. A driving policy acts in the loop.
- **Outer loop:** refine the scenario, using a reference-policy solvability check and an
  experience memory.

The benchmark has 90 Waymo-grounded scenarios with compound traffic conflicts, each with a
successful reference rollout. Across 720 closed-loop rollouts, eight driving-policy
configurations score 20-50% success. The authors read that as a large capability gap.
`[TENTATIVE]`

### Judgement: no agent-tooling bearing

This paper belongs to embodied simulation. The word "harness" appears, but it means the
simulator's coordination layer for driving agents, not the prompt/tool/control layer around
a coding model.

None of the following transfers to the workstation harness:

- The video generator is the environment, not a tool the agent calls.
- The subagent roles are scenario construction and actor control, fixed to the driving
  domain.
- The benchmark measures driving policies, not harness quality.

Recorded for completeness because it arrived in the CCC inbox. No concept page was created.
The only weak parallel is the reference-rollout solvability check, which resembles a
golden-path verifier. That idea is already covered by
`concepts/agent-completion-verification-gates.md`.

## Snippets

> "DriveVerse integrates VLM-based subagents, a traffic execution layer, and a controllable
> multi-view video generator." [Source: `arxiv-2612.17071-driveverse-agentic-driving-world-modeling-for-ge.pdf` p.1, retrieved 2026-12-12]
