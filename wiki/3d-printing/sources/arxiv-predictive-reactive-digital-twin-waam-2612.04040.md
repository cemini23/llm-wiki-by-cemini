---
title: "Predictive-Reactive Digital Twin for Thermal-Aware Scheduling in Multi-Part Wire Arc Additive Manufacturing"
type: source
related:
  - concepts/industrial-am-monitoring.md
  - concepts/print-job-scheduling.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Predictive-reactive digital twin for thermal-aware scheduling in multi-part wire arc additive manufacturing |
| Authors | Xiaohan Li, Thomas Denoréaz, Markus Bambach, Mohamadreza Afrasiabi |
| Affiliation | Advanced Manufacturing Lab, ETH Zürich |
| Type | arXiv preprint, eess.SY |
| arXiv | 2612.04040v1 (2 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.04040-predictive-reactive-digital-twin-for-thermal-awa.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 31 |
| Read status | read |

## Narrative

The problem is idle time, not printing. Wire arc additive manufacturing (WAAM) must wait between passes so the part cools to the interpass temperature limit. The machine sits idle during each wait. One fix is to interleave deposition across several parts, so a cooling wait on one part becomes working time on another. This needs a thermal model that covers many parts, and it needs a plan that reacts to real heat readings.

The paper builds a digital twin with two halves.

- **Offline, predictive.** A multi-part finite element thermal model includes a lumped build-platform coupling. Balanced truncation cuts simulation time by 65% but keeps job-duration error within 10%. A set-partitioning optimisation groups parts into batches to minimise order completion time. The model also counts robot travel and nozzle cleaning.
- **Online, reactive.** A queue-based scheduler reads in-situ thermal measurements. It picks the next eligible track across parts, and it keeps each part's toolpath order.

The test is one high-mix order: 12 parts across three geometries.

| Measure | Value |
|---|---|
| Predicted optimal plan | 881 min |
| Experimental result | 897 min |
| Shortening versus individual fabrication | 55% |
| Extra saving from offline optimisation versus type-wise duration | 8% |
| Extra saving versus full-capacity average | 14% |
| Simulation-time reduction from model order reduction | 65% |
| Job-duration prediction error | within 10% |

Batching gives most of the gain. Offline optimisation adds the rest. In one job run the closed-loop scheduler changed track decisions but stayed close to the simulated plan.

**Relevance to a desktop FDM print farm: the process does not transfer; the scheduling idea does.** WAAM is wire-fed metal deposition with an arc source, so a Bambu farm runs none of the hardware. The transferable pattern is thermal-aware batching: use the cooling wait on one part to print another part. That is the same reasoning as a print farm that runs a tall part beside a short one to fill idle machine time. The paper also shows the two-layer shape — an offline model sets the plan, and an online rule reacts to sensor data — which maps to a farm scheduler.

The paper states no licence, no hardware cost, and no code release. [OPEN QUESTION 2026-12-06 — code and licence not stated]

## Snippets

> "The optimal plan is predicted as 881 min, close to the experimental 897 min and 55% shorter than predicted individual fabrication."
[Source: arxiv-2612.04040-predictive-reactive-digital-twin-for-thermal-awa.pdf p.1]
