---
title: "ORA: A Controlled Study of Scaffolding and Action Abstraction for Open Robot-Use Agents (arXiv 2612.45193)"
type: source
related:
  - concepts/agentic-robotics-harness.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.45193-ora-a-controlled-study-of-scaffolding-and-action.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ORA: A Controlled Study of Scaffolding and Action Abstraction for Open Robot-Use Agents |
| Authors | Yuanbo Yang, Yulun Wu, Shaoxiong Duan, Quanquan Peng, et al., Hao Zhang |
| Affiliation | UC San Diego; University of Michigan |
| Type | Preprint, arXiv:2612.45193v1 [cs.RO] |
| arXiv | 2612.45193, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.45193-ora-a-controlled-study-of-scaffolding-and-action.pdf` |
| URL | https://arxiv.org/abs/2612.45193 |
| Pages | 18 |
| Read status | read |

## Narrative

### What the paper is

ORA is an open, modular robot-use harness built on a ReAct-style coding loop [p.2]. It studies two questions: what an open-weight model needs from the harness, and at what abstraction the model should act [p.2].

### Method

- Every harness part can be exchanged while the others stay fixed [p.2].
- Default model: DeepSeek-V4.1-Flash at high reasoning effort [p.6].
- Abstraction interfaces: `tool` (one call per turn), `compose` (short programs over tools), and `build` (programs over primitives) [p.2].
- Benchmarks: RoboDojo, RoboLab, RoboTwin 2.0, LIBERO-Pro [p.6].
- Decision budget 80 decisions and 200 model calls [p.6].

### Key results

- With an open-weight model, ORA solves 40% of RoboDojo cases within budget, 80% on RoboTwin 2.0, and 88% on LIBERO-Pro [p.2].
- Perception ablation: full compose 74%; no segmentation 70%; no grasp proposals 70%; no collision map 66%; no depth 43%; no depth and no segmentation 43%; also no calibration 20% [p.2, p.12].
- Longer tasks favour programs: on RoboDojo, compose solves 49% vs 37% for tool, with about half as many decisions (14 vs 27 median) [p.11].
- Programs use substantially fewer tokens than an existing harness [p.2].
- Without additional training, ORA controls a physical two-arm robot, writes its own perception code, and recovers from failed grasps [p.2].

### Why it matters and where it belongs

This is the ccc source for @concepts/agentic-robotics-harness.md. The finding is a division of labour: the harness must supply calibrated 3D sensing, and the model should write short programs over tools. Success tracks agentic coding, not visual question answering [p.2].

### Limits

Open models still solve fewer cases than a frontier model; weak models fail without recovering. The physical robot has long idle time: both arms are stationary for more than half the task [p.14]. Author-only numbers are [TENTATIVE].

## Snippets

> "open models need calibrated 3D measurements, but can process them with their own code when perception tools are missing. They act best through short programs over tools, whereas a frontier model performs similarly with every interface." [Source: arxiv-2612.45193-ora-a-controlled-study-of-scaffolding-and-action.pdf p.2]

> "With ORA, an open-weight model solves 40% of the cases on RoboDojo within its decision budget, 80% on RoboTwin 2.0, and 88% on LIBERO-Pro." [Source: arxiv-2612.45193-ora-a-controlled-study-of-scaffolding-and-action.pdf p.2]

> "The ability to write such programs, and to repair them after a failure, separates strong from weak models more clearly than visual question answering does." [Source: arxiv-2612.45193-ora-a-controlled-study-of-scaffolding-and-action.pdf p.2]
