---
title: "RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents (arXiv 2612.41437)"
type: source
related:
  - concepts/sim-to-real-robot-use-agents.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.41437-rua-r1-scaling-reinforcement-learning-across-het.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents |
| Authors | Zhexuan Xu, Yuchen Yan, Zuojun Li, Ke Cheng, et al., Chao Yu, Yu Wang |
| Affiliation | Tsinghua University; Striding AI; Infinigence-AI; Sichuan University; Xi'an Jiaotong University; Nanjing University; and others |
| Type | Preprint, arXiv:2612.41437v1 [cs.RO] |
| arXiv | 2612.41437, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.41437-rua-r1-scaling-reinforcement-learning-across-het.pdf` |
| URL | https://arxiv.org/abs/2612.41437 |
| Pages | 53 |
| Read status | read |

## Narrative

### What the paper is

RUA-R1 is a generalist robot-use agent trained by online RL alone from Qwen3.8-27B across 13,890 interactive scenarios, 7 simulators, 5 physics engines, and 10 robot embodiments [p.1]. Three components: RUA-Harness (3D geometric perception, action chunking, shared coordinate frame), RUA-Infra (asynchronous rollouts across a 20× spread in episode duration), and DAGPO (decoupled asynchronous group policy optimization with a two-stage curriculum) [p.1].

### Method

- Two-stage curriculum: Stage 1 (steps 1–65) on 5 simulators; Stage 2 (steps 66–200) on all 7 simulators [p.1, p.21].
- Controlled scaling regimes: 1-Sim (LIBERO only, 1,500 scenes), 2-Sim (+2 RoboDojo tasks), 5-Sim (218 tasks, 7,650 scenes), 7-Sim (332 tasks, 13,890 scenes). LIBERO batch share falls 100% → 63.8% → 36.9% → 32.3% [p.15].
- No trajectory demonstrations; SFT-free initialization [p.14].

### Key results

- **80.0% average** across LIBERO, LIBERO-PRO, RoboLab-120, and RoboTwin 2.0, 60.1 pp above Qwen3.8-27B under the same protocol. 89.0% on LIBERO; 88.3% on zero-shot LIBERO-PRO [p.1, p.14].
- RUA-Harness alone lifts zero-shot average from 4.1% to 19.9%. Stage 1 reaches 70.8%; Stage 2 reaches 80.0% [p.14].
- Simulator diversity: 1-Sim has a −6.4 pp OOD drop (88.3% vs 94.7% in-domain); 2-Sim cuts it to −1.2 pp; 5-Sim to −0.7 pp [p.15].
- Four-suite average rises monotonically: 19.9% → 67.3% → 68.6% → 71.4% [p.15].
- Single- and two-simulator RL remain 11.4–12.7 pp below RUA-R1 (67.3% and 68.6% vs 80.0%) [p.14].
- Token compression: 442 tokens/turn and 10.1k tokens/episode on LIBERO-PRO, 6.5× lower tokens/turn than PEAR-27B (2,879) [p.17].
- Zero-shot transfer to four physical robot platforms with comparable success to GPT-6 Astra and up to 3.1× speedup [p.1].

### Why it matters and where it belongs

This is the ccc source for @concepts/sim-to-real-robot-use-agents.md. It isolates simulator heterogeneity as the lever that removes the OOD drop and sustains scaling past the plateau.

### Limits

Canonicalization covers rigid-arm end-effectors only; humanoids and dexterous hands are future work. Inference latency remains above specialist VLAs [p.27]. Author-only numbers are [TENTATIVE].

## Snippets

> "Across LIBERO, LIBERO-PRO, RoboLab-120, and RoboTwin 2.0, RUA-R1 achieves 80.0% average success, 60.1 percentage points above Qwen3.8-27B under the same evaluation protocol." [Source: arxiv-2612.41437-rua-r1-scaling-reinforcement-learning-across-het.pdf p.1]

> "Single-simulator 1-Sim suffers a −6.4 pp OOD drop ... 2-Sim ... eliminates 81% of the OOD drop (−6.4 pp → −1.2 pp)." [Source: arxiv-2612.41437-rua-r1-scaling-reinforcement-learning-across-het.pdf p.15]

> "simulator diversity improves transfer and recovery from failed actions." [Source: arxiv-2612.41437-rua-r1-scaling-reinforcement-learning-across-het.pdf p.27]
