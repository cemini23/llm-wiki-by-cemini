---
title: "Agentic robotics harness — generalist model, direct control, benchmark criteria"
type: concept
maturity: draft
related:
  - sources/arxiv-mind2act-world-embodied-diagnostic-benchmark-2611.26444.md
  - concepts/mind-act-composition-diagnosis.md
  - sources/arxiv-vabar-variational-automation-benchmark-2611.06881.md
  - sources/arxiv-agentic-manipulation-policies-amp1-2611.09892.md
  - sources/arxiv-video-coder-agentic-coding-2611.09894.md
  - concepts/model-harness-six-responsibilities.md
  - concepts/benchmark-maintenance-debt.md
  - concepts/harness-learning-test-time-adaptation.md
  - sources/arxiv-2610.35832-profiling-a-frontier-agent-with-ebench-from-dire-2026-10-27.md
  - sources/arxiv-ruibench-robot-use-interface-2611.31115.md
  - sources/arxiv-self-upgrading-embodied-agents-2611.31117.md
  - sources/arxiv-ruacc-3d-chip-and-harness-co-design-2612.11103.md
  - sources/arxiv-ellsa-bench-omnimodal-human-robot-interaction-2612.11226.md
  - sources/newsletter-rss-latent-space-2026-12-07-robotics-for-personal-cell-therapy-with-batch-si.md
  - sources/arxiv-guava-modality-onboarding-2612.10961.md
  - concepts/modality-onboarding-harness.md
  - sources/arxiv-2612.17071-driveverse-agentic-driving-world-model.md
  - sources/arxiv-2612.18668-thinker-rsi-a-self-improving-agentic-harness-for.md
  - sources/arxiv-2612.22959-atomharness-atomic-level-harnessing-for-efficien.md
  - sources/arxiv-2612.34811-liverua-towards-real-time-physically-interactive.md
  - sources/arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.md
  - sources/arxiv-2612.45193-ora-a-controlled-study-of-scaffolding-and-action.md
updated: 2026-12-30
---

## Raw Concept

Question this page answers: what do three 2026 robotics papers say about harness design that transfers to non-robot agents?

Synthesised from VABAR (benchmark criteria), AMP1 (policy architecture), and Video-Coder (harness-native training).

## Narrative

### Three designs

**VABAR** defines Variational Automation: one operational objective across a controlled distribution of object shapes, poses, and conditions. It argues that a good agentic-robotics benchmark needs relevance, accessibility, controlled diversity, repeatability, saturation resistance, and computational efficiency. It ships six task classes, 33 skills, and reference solutions.

**AMP1** lets a generalist model command a manipulator directly, with no specialist policy. The base harness supplies no grasping or placing skills. The agent invents search, tool use, and camera calibration itself. Zero-shot it reaches 85.6% on RoboLab-120 against 49.2% for the best vision-language-action model. [TENTATIVE: single source, vendor paper]

**Video-Coder** trains an agent to write code that builds a 3D scene. The rendered draft video then conditions a video generator. The harness is the training environment: execution reward and video reward, with the execution reward annealed down over training.

### Four transferable claims

1. **The model dominates the harness.** AMP1 success on RoboLab-120 was 82.8% with Opus 5.5, 51.6% with Haiku 5.5, and 35.2% with Opus 4.5.
2. **Assistive harness routines help weak models and hurt strong ones.** Grabbing and placing helpers are a crutch, not a baseline.
3. **Strong models absorb missing sensors; weak models collapse.** Opus 5.5 fell from 82.8% to 75.8% without depth or calibration. Haiku 5.5 fell from 51.6% to 10.7%.
4. **Replace perception with description and you lose.** Opus 5.5 fell from 82.8% to 36.8% when images became text. This contradicts earlier guidance.

Claims 1 to 4 map onto `@concepts/model-harness-six-responsibilities.md`: the harness supplies observation, action, and state, but it cannot supply reasoning quality.

### Why it sits in ccc

Cemini has no robot. The value is the control experiment design. Hold the executor fixed, vary the harness, then report both. WorkflowArena uses the same trick with a fixed executor. See `@concepts/workflow-orchestration-as-capability.md`.

### Three more, 2026-12-08

**A stateless tool layer that refuses early (RUAcc-3D).** The tool layer computes geometry from public observations only, rejects unsafe or unreachable actions before execution, and stabilises motion inside the executor. Result on RoboDojo: success 11.1% → 29.4%, decode tokens per success −65%. The wider claim is the important one: profiling showed the robot waits on the model for over 90% of each episode, and single-stream decode is about 80% of total time. Harness work alone cannot buy speed past that floor. See `@sources/arxiv-ruacc-3d-chip-and-harness-co-design-2612.11103.md`.

**Coordination failure in full duplex (ELLSA-Bench).** Closed-loop simulated benchmark, 160 tasks across four families, with humans modelled on speech, gesture and lip movement. Two baselines: a streaming end-to-end model and Robo-Harness, an asynchronous agent frame. Current models perceive, speak and act, but fail to coordinate the three when a new cue arrives mid-behaviour. See `@sources/arxiv-ellsa-bench-omnimodal-human-robot-interaction-2612.11226.md`.

**Demonstration data (Multiply Labs, industrial).** Not an agent harness. It is the clearest statement of the data trade-off in this batch: instrument the expert with a joystick and you change the behaviour you meant to learn; use a camera and capture less. Their answer is to hand-code most of the cell and learn the last 5–10% from 5–10 demonstrations. Recorded here because the same trade appears when collecting agent traces. No claim that it transfers. See `@sources/newsletter-rss-latent-space-2026-12-07-robotics-for-personal-cell-therapy-with-batch-si.md`.

### Two more, 2026-12-22

**Three-loop live robot-use harness (LiveRUA).** A frozen planner is paired with a 2 Hz LoRA monitor and a 20–30 Hz preemption harness. It holds 0.0% FPR, reaches 54.2% shift and 55.8% goal-switch success with a 27B planner, and transfers zero-shot to 90 real-arm trials with 90/90 interrupts and 0/90 false stops. See `@sources/arxiv-2612.34811-liverua-towards-real-time-physically-interactive.md`.

**Two-level dexterous harness (DexWLA).** A general VLM plans and steers a 25 Hz embodied controller through prompts and a critic. It reaches 65% zero-shot real-world success, 69.17% on six contact-rich tasks, and 92.1% versus 55.6% on disturbed puzzle trials. See `@sources/arxiv-2612.35449-dexwla-scaling-embodied-foundation-models-for-ag.md`.

## Snippets

> "The basic harness supplies no grasping, pushing, or placing skills; the agent develops its own strategies" [Source: arxiv-2611.09892-on-agentic-manipulation-policies.pdf p.1]
