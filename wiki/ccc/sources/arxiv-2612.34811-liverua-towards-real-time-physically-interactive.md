---
title: "LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents (arXiv 2612.34811)"
type: source
related:
  - concepts/agentic-robotics-harness.md
  - concepts/sim-to-real-robot-use-agents.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.34811-liverua-towards-real-time-physically-interactive.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents |
| Authors | Yixiang Zhu, Chenxi Xu, Jiangtao Xu, Yusong Hu, Xinyu Chen |
| Affiliation | The Hong Kong University of Science and Technology (Guangzhou); OneRobotics |
| Type | Preprint, arXiv:2612.34811v1 [cs.RO] |
| arXiv | 2612.34811, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.34811-liverua-towards-real-time-physically-interactive.pdf` |
| URL | https://arxiv.org/abs/2612.34811 |
| Pages | 14 |
| Read status | read |

## Narrative

### What the paper is

LiveRUA is an asynchronous three-loop framework that adds real-time perception, full-duplex speech, and mid-motion preemption to frozen robot-use agents (RUAs) without retraining the planner [Source: arxiv-2612.34811-liverua-towards-real-time-physically-interactive.pdf p.1]. The problem is that code-writing RUAs run open-loop once motion starts, so the robot misses disturbances and speech [p.1].

### Method

- A 2 Hz streaming monitor uses JoyAI-VL-8B with a 0.99% frozen-ViT LoRA telemetry head for three-way decisions: silence, speak, or preempt with guidance [p.1].
- A 20-30 Hz harness starts 0.2 s gripper-locked soft-settle braking on the first preemption token and unwinds stale calls while preserving program variables [p.1].
- Three components: Three-Loop Formulation, Execution-Grounded Adaptation (telemetry, multi-phase negatives, multi-rate polling), and First-Trigger Soft-Settle Harness [p.1-2].
- The frozen planner is Fast-RUA 9B or 27B; no planner retraining is used [p.1, p.7].

### Key results

- On 40 LIBERO-Live tasks across 3 seeds: 0.0% FPR over 7,911 steps; zero-retraining 9B to 27B scaling reaches 54.2% shift and 55.8% 3D goal-switch success, +17.5 pp over transcript-forwarding binary stopping [p.1].
- Table 3, Fast-RUA-27B-RL: open-loop 35.0% shift and 2.5% goal-switch; LiveRUA 54.2±6.2% shift and 55.8±3.1% goal-switch; static 88.3±2.4% [p.7]. Binary-Stop+Fwd reaches 37.5±5.4% shift and 38.3±3.1% goal-switch [p.7].
- Zero-shot on 42 RoboDojo tasks: 0.70% FPR (24/3,427 ticks), 100% stop recall, 161.4 ms [p.8].
- Real 6-DoF arm, 90 zero-shot runs: 90/90 interrupt success, 60/60 soft-settle safety, 0/90 false stops; preemption triggers in 156.8-229 ms before 0.2 s soft-settle [p.1, p.8].
- Offline 16 kHz audio branch: 98.11% accuracy, 0.9512 F1, 77.7% stop recall, 145.9 ms [p.1, p.2].

### Why it matters and where it belongs

This is a ccc robot-use harness source for @concepts/agentic-robotics-harness.md and @concepts/sim-to-real-robot-use-agents.md. It shows a design where a slow code planner stays frozen and a small monitor plus a fast interrupt harness supply live perception, dialogue, and safe preemption.

### Limits

Slow drift at 0.045-0.08 m/s stays at 12.5% and 0.0% recall [p.8]. Unified 7B-9B checkpoints hold 0.00% FPR but 0.0% goal-switch success without replanning data [p.8]. RoboDojo base success is 9.5-11.9%, and the 90-trial real-arm result measures preemption and braking, not full replanning [p.8]. The 27B planner uses two GPUs. Author-only numbers are [TENTATIVE].

## Snippets

> "On 40 LIBERO-Live tasks across 3 seeds, LIVERUA holds 0.0% false-positive rate (FPR) and scales zero-retraining from 9B to 27B to 54.2% shift and 55.8% 3D goal-switch success, +17.5 pp over transcript-forwarding binary stopping." [Source: arxiv-2612.34811-liverua-towards-real-time-physically-interactive.pdf p.1]

> "Across 90 zero-shot runs in Table 5, LIVERUA hit 90/90 interrupt success, 60/60 zero-drop/zero-spill safety, and 0/90 false stops." [Source: arxiv-2612.34811-liverua-towards-real-time-physically-interactive.pdf p.8]

> "Four boundaries remain. First, slow drift at 0.045–0.08 m/s stays at 12.5% and 0.0% recall, and 2× oversampling hurts RoboDojo FPR in Appendix A." [Source: arxiv-2612.34811-liverua-towards-real-time-physically-interactive.pdf p.8]
