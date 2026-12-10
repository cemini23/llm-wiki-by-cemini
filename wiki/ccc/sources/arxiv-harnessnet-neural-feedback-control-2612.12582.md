---
title: "HarnessNet — a learned neural controller runs a frozen LLM agent"
type: source
related:
  - concepts/learnable-agent-harness.md
  - concepts/frozen-policy-harness-evolution.md
  - concepts/agent-harness-operational-definition.md
updated: 2026-12-10
read_status: deep-read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | HarnessNet: From Engineered Harnesses to Unified Neural Feedback Control |
| Authors | ZiYi Dong, Hao Li, Weijian Deng, Yunhe Su, Liang Lin, Pengxu Wei |
| Type | arXiv preprint 2612.12582v1 [cs.LG] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.12582-harnessnet-from-engineered-harnesses-to-unified.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 17 |
| Read status | deep-read |

## Narrative

The paper treats the harness as the thing to learn and keeps the LLM frozen. This is the strongest frozen-policy result in the batch.

### What the controller does

At each step, the controller reads the interaction history. It emits one executable control:

- request the LLM;
- run a command that the LLM proposed earlier;
- read an environment output;
- finish the task.

A control has an **operation** (what to do) and **arguments** (how to do it). A control can refer to earlier text. The runtime copies the referred text exactly. It does not request the LLM again. This makes long outputs and tool results reusable without retyping.

### Two parameterizations

| Controller | Form | Training target |
|---|---|---|
| Direct-text | LoRA adapter on Qwen3.5-4B (rank 64); emits structured text under a grammar mask | Task-level experiments |
| Hidden-state | 128 control positions; frozen encoder and compiler; zero-initialized residual (330,304 parameters, rank 64, amplitude 0.05) | Reward learning |

The zero-initialized residual gives an exact start: at step zero the reward-trained policy equals the imitation policy.

### Training

1. **Behavioral cloning** imitates an engineered harness. It learns request assembly, command dispatch, observation reuse, and stopping.
2. **Outcome learning** samples four trajectories per task. A binary evaluator scores them. RLOO or GRPO computes a group-relative advantage. Only the controller updates. No gradient passes through the LLM or the environment.

A small imitation term (weight 0.05) holds the direct-text controller near its initialization. An update is accepted only if the KL and clipping diagnostics stay inside fixed trust bounds.

### Results on AppWorld

| Round | Controller | Success |
|---|---|---|
| I | Engineered Meta-Harness | 49/57 (86.0%) |
| I | HarnessNet, BC | 49/57 (86.0%) |
| II | HarnessNet, BC | 47/57 (82.5%) |
| II | HarnessNet + RLOO, 6 updates | 49/57 (86.0%) |
| II | HarnessNet + GRPO, 2 updates | 52/57 (91.2%) |

Training used 12 tasks from families outside the development set, with four rollouts each: 48 attempts. GRPO gained seven tasks and lost two. Six of the seven gains were tasks where imitation had produced an invalid control or exhausted the interaction budget. The improvement is in how the agent is run, not in the model.

The frozen LLM is `deepseek-v4-flash` at temperature 0, with an 8,000-token response limit. Each task allows 40 LLM requests, 80 environment executions, 256 controls, and 1,800 seconds.

### Exploration is a separate dial

After imitation, token sampling changes how a control is written far more than which operation is chosen. In one batch, only 2 of 1,187 controls chose a different operation from the BC greedy choice. An operation temperature raises the number of states with two or more legal operations from 0/24 at 0.3 to 9/24 at 3 and 15/24 at 5. The legal-control rate stays stable (97–102% of the low-temperature rate).

This is a useful design rule: operation choice and argument generation need separate exploration controls.

### Limitations

- One environment (AppWorld) and one frozen LLM. Transfer is untested.
- The hidden-state controller is not the task-level result. The 91.2% comes from the direct-text controller.
- The BC student matches the engine but solves a different subset. Three tasks are won and three lost against Meta-Harness.

All numbers are from one paper. `[TENTATIVE]`

## Snippets

> "The newly solved tasks mainly come from cases where imitation previously produced invalid controls or exhausted its interaction budget, showing that learning improves how the agent is run rather than the frozen LLM itself." [Source: arxiv-2612.12582-harnessnet-from-engineered-harnesses-to-unified.pdf p.1]

> "Only the controller is updated; no gradient through the LLM or environment is required." [Source: same, p.2]

> "After imitation, ordinary sampling rarely changes the selected operation, while a separate operation temperature expands operation-level exploration from zero to 15 of 24 probe states." [Source: same, p.3]
