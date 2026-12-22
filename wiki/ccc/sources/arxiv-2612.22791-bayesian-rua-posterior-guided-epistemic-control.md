---
title: "Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents (arXiv 2612.22791)"
type: source
related:
  - concepts/sim-to-real-robot-use-agents.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.22791-bayesian-rua-posterior-guided-epistemic-control.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents |
| Authors | Xiaojun Wu, Cehao Yang, Chengjin Xu, Jia Li, Jian Guo |
| Affiliation | IDEA Research; HKUST (Guangzhou); DataArcTech Ltd. |
| Type | Preprint, arXiv:2612.22791v1 [cs.RO] |
| arXiv | 2612.22791, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.22791-bayesian-rua-posterior-guided-epistemic-control.pdf` |
| URL | https://arxiv.org/abs/2612.22791 |
| Pages | 23 |
| Read status | read |

## Narrative

### What the paper is

Bayesian-RUA adds a posterior-guided, model-agnostic epistemic control layer to Robot-Use Agents (RUAs): VLM planners that use 3D perception APIs and executable code [Source: arxiv-2612.22791-bayesian-rua-posterior-guided-epistemic-control.pdf p.1]. The motivation is that existing RUAs treat depth back-projections and execution outcomes as exact point estimates. Depth drift, noise and mask dropout then cause repetitive empty-grasp loops.

### Method

- **Phase 1 (zero training)** runs four primitives through a thin harness adapter: Step-0 1D mixture depth calibration, five-mode discrete failure tracking, failure-gated Bayesian experimental design for wrist verification, and local GP-UCB grasp search with M-open escalation.
- **Phase 2 (optional)** exposes compact `[BayesState]` telemetry and adapts open-weight backbones with KL-anchored Bayesian Advantage-Weighted Regression (B-AWR).
- Evaluated on 1,992 paired simulation episodes: Fast-RUA (4B, 9B, 27B-RL) on LIBERO-PRO and RoboCasa 365, plus zero-training transfer to PyRUA-Lean.

### Key results

- Under +6.0 cm depth drift, Fast-RUA-27B-RL drops from 70.8% to 45.8% clean success [p.8].
- Phase 1 restores Hard-Drift success to 70.8% (+25.0 pp) [p.8].
- Phase 2 reaches **79.2% Hard-Drift success (+33.3 pp, 9W/1L, p=0.0215)** and cuts turns by 36.6% (16.4 -> 10.4) with zero clean regression [p.8].
- A 4B Phase 2 model matches the 6.75x larger 27B-RL on clean tasks (70.8%) and beats it by +11.1 pp on degraded RGB-D [p.1].
- PyRUA-Lean 3D pick-and-place gains +20.4 pp (p=0.0347); Step-0 calibration converges 108/108 with 0.13 cm MAE [p.2, p.21].

### Why it matters and where it belongs

This is a ccc robotics/harness-interface source for @concepts/sim-to-real-robot-use-agents.md. It shows a thin harness adapter that supplies uncertainty and calibration around a frozen perception-action interface. Author-only numbers are [TENTATIVE].

### Limits

All episodes run in MuJoCo simulation with injected depth bias, Gaussian noise and mask dropouts. Physical dual-arm hardware and dexterous hands remain future work. The approach does not replace high-frequency force or tactile loops [p.11].

## Snippets

> "Under +6.0 cm optical-axis drift, flagship online-RL Fast-RUA-27B-RL drops by 25.0 pp (70.8% →45.8%)" [Source: arxiv-2612.22791-bayesian-rua-posterior-guided-epistemic-control.pdf p.8]

> "Hard-Drift reaches 79.2% (+33.3 pp, 9W/1L, p = 0.0215) while cutting turns by −36.6% (16.4 →10.4)" [Source: ... p.8]

> "a zero-training Phase 1 kernel boosts SR in every regime and reaches +20.4 pp on 3D pick-and-place suites (∗p = 0.0347)" [Source: ... p.21]
