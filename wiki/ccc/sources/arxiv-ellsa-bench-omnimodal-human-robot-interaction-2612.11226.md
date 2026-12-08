---
title: "ELLSA-Bench — a closed-loop benchmark for omnimodal human-scene-robot interaction"
type: source
maturity: draft
read_status: skimmed
updated: 2026-12-08
related:
  - concepts/agentic-robotics-harness.md
  - concepts/sim-to-real-robot-use-agents.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ELLSA-Bench: Towards Omnimodal Benchmarking of Closed-Loop Human-Scene-Robot Interaction |
| Authors | Renrui Zhang, Siyin Wang et al. (CAS Institute of Automation; Tsinghua University; Wuhan University; Hithink) |
| arXiv | 2612.11226 [cs.AI] |
| File | `arxiv-2612.11226-ellsa-bench-towards-omnimodal-benchmarking-of-cl.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.11226-ellsa-bench-towards-omnimodal-benchmarking-of-cl.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 34 |
| URL | https://arxiv.org/abs/2612.11226 |
| Data | https://huggingface.co/datasets/ZhangRR227/ELLSA-Bench |
| Read status | skimmed (abstract, introduction, baseline description) |

## Narrative

The benchmark is for robots that must listen, look, speak and act at the same time, with a human in the loop. It runs in Habitat 3.0 simulation.

**Scale.** 160 tasks across 40 atomic scenarios in four families, at three interaction levels:

- audiovisual grounding
- human–robot collaboration
- concurrent communication and action
- interruption-aware interaction

Full-duplex tasks require the robot to keep listening and observing while it speaks or acts. Humans are modelled with speech, body motion, gestures and lip movement, synchronised. An LLM planner generates scene-grounded interaction plans and synthesises temporally coordinated dialogue and behaviour; that pipeline yields 4,521 training examples.

**Two baselines.** A fine-tuned streaming end-to-end audio-visual-action model, and **Robo-Harness**, a zero-shot asynchronous agent framework.

**The finding.** Current models can do visual perception, speech interaction and action execution. They fail to coordinate these modalities during an ongoing exchange, particularly when a new cue arrives mid-behaviour and the robot must adapt one action while preserving the rest of the plan and the task state.

### Bearing on ccc

This is a robotics benchmark, and it does not test agent tooling. Say that plainly.

Two things still transfer, at low strength:

1. **The agent baseline is a harness, and it is compared against a streaming end-to-end model.** That is the same model-versus-harness comparison shape used across this wiki: one arm is a single learned policy, the other is a planner plus tools. The paper reports the harness as competitive enough to be a baseline, not as the winner.
2. **Full duplex is a harness property, not only a model property.** Interruptibility, resumable state and selective adaptation of one action while others continue are design questions for any long-running agent, robot or not. This page records the terminology for later use; it makes no claim about coding agents.

The authors' own framing is honest: existing benchmarks cover perception or streaming separately, and none changes the scene as a result of robot action. Closed-loop evaluation is the contribution.

## Snippets

> "Experimental results show that current models can perform visual perception, speech interaction and action execution, yet struggle to coordinate these modalities during interaction." [Source: arxiv-2612.11226-ellsa-bench-towards-omnimodal-benchmarking-of-cl.pdf p.1]
