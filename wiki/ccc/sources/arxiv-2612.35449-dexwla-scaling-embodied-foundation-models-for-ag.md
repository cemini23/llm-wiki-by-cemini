---
title: "DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation (arXiv 2612.35449)"
type: source
related:
  - concepts/agentic-robotics-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation |
| Authors | Sharpa Robotics & SJTU |
| Affiliation | Sharpa Robotics; Shanghai Jiao Tong University (SJTU) |
| Type | Preprint, arXiv:2612.35449v1 [cs.RO] |
| arXiv | 2612.35449, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.pdf` |
| URL | https://arxiv.org/abs/2612.35449 |
| Pages | 54 |
| Read status | read |

## Narrative

### What the paper is

DexWLA is a two-level architecture for agentic dexterous manipulation: a general-purpose VLM does semantic reasoning and an embodied foundation model, Dexterous World-Language-Action (DexWLA), does reactive physical control [Source: arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.pdf p.1]. An agentic harness connects the VLM and DexWLA through multimodal prompts and a critic for real-time interaction and closed-loop recovery [p.1].

### Method

- DexWLA pairs a Qwen3-VL-4B backbone with a flow-matching Action Expert and adds omni-world modeling with privileged supervision in language, vision, touch, and 3D dynamics [p.1-3].
- Training data: about 32,000 h of egocentric human video, 2,800 h of cross-embodiment robot trajectories, and 2,400 h of Sharpa visuotactile teleoperation [p.1].
- It supports multi-granularity language and visual prompts; the harness selects and sequences skills, checks subtask completion with the critic, and retries from the current state without weight updates [p.1-3].

### Key results

- Scaling egocentric video from 0 to 32k hours raises RoboCasa-GR1 Tabletop success from 58.2% to 70.2% (+12.0 pp), and the gain is 2.4× larger for dexterous GR-1 (+12.1 pp) than for Panda grippers (+5.1 pp) [p.16].
- Simulation: Bench2Dex 68.12% SR and 77.34 score, first among vision-only policies; RoboCasa-GR1 85.08%; DexJoCo 83.94%; MoMaInf Kitchen10 59.5% (595/1,000) versus SageVLA-A2 54.9% [p.18, p.19].
- Real world at 25 Hz: 65% zero-shot success on 10 tasks; after fine-tuning, 69.17% mean over six contact-rich tasks (83/120) versus π0.5 50.83%, GR00T N1.7 47.50%, T-Rex 37.50%, and FTP-1 35.00% [p.1, p.21].
- Agentic harness: voice interaction mean 146.6 ms; corrective response median 1.08 s with 82% of trials within 2 s, while no System 2 pipeline responds within 5 s; under tile disturbances it solves 92.1% of puzzle trials (116/126) versus 55.6% for Code as Policy [p.25, p.26, p.27].

### Why it matters and where it belongs

This is a ccc agentic-robotics-harness source for @concepts/agentic-robotics-harness.md. It gives a concrete two-level split: a slow VLM planner steers a fast embodied controller through prompts and a critic, and the controller handles reactive control and recovery.

### Limits

The paper is robotics- and hardware-specific and has no dedicated limitations section. Simulation baselines are mostly published leaderboard numbers. Author-only numbers are [TENTATIVE].

## Snippets

> "As we scale egocentric video pre-training to 32k hours, DexWLA exhibits a more favorable scaling law on dexterous hand tasks than on parallel-jaw gripper tasks, with success rates improving 2.4× as large under matched downstream supervision." [Source: arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.pdf p.1]

> "DexWLA achieves an overall six-task mean success rate of 69.17% (83 / 120 trials), ranking first or tied for first on every single task and outperforming π0.5 (50.83%) by +18.4%, GR00T N1.7 (47.50%) by +21.67%, T-Rex (37.50%) by +31.67%, and FTP-1 (35.00%) by +34.17%." [Source: arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.pdf p.21]

> "Agentic DexWLA solves 92.1% of trials, compared with 55.6% for CaP, a gain of 36.5 percentage points (Figure 18)." [Source: arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.pdf p.27]
