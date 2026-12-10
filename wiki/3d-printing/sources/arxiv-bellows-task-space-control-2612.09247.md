---
title: "Printed TPU bellows arm — airtight on a Bambu A1 with no sealing (2612.09247)"
type: source
related:
  - concepts/soft-robotics-fdm-diw.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Efficient Task-Space Control of Bellows-Actuated Soft Robotic Arms via Configuration-Aware Prediction |
| Authors | Yu Mei, Shangyuan Yuan, Xiaobo Tan (Michigan State University) |
| Type | IEEE journal article preprint, with three supplementary videos |
| arXiv | 2612.09247v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.09247-efficient-task-space-control-of-bellows-actuated.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 17 |

## Narrative

This is a soft-robotics control paper whose hardware is a **consumer desktop FDM print**. That makes it a genuine datapoint for this wiki, not a background citation.

**Fabrication, in the paper's own words.** Each bellows is printed from **thermoplastic polyurethane, TPU 82A (Filaflex, Recreus)**, by fused deposition modelling on a desktop printer, the **Bambu Lab A1**. The printed bellows are **airtight under both positive and negative pressure without additional sealing**. Rigid end plates are printed in PLA. Each segment holds three identical bellows at 120° intervals, at a radial offset of 20 mm. [Source: arxiv-2612.09247 §III]

That single sentence is the important one for this wiki. Airtight TPU pneumatics on consumer hardware has been an open problem: the earlier process evaluation on this wiki found sealing depended on wall-line architecture, and a later self-sensing paper found fan speed and layer height pulling in opposite directions. This paper reports an off-the-shelf 82A TPU bellows that holds vacuum and pressure with no coating, no heat-shrink and no silicone. [TENTATIVE — one print, one filament brand; print settings not stated in the main text]

**Measured capability per segment (50 g).**

| Quantity | Value | Condition |
|---|---|---|
| Length, neutral / max / min | 87 / 110 / 34 mm | 0 / 200 / −90 kPa |
| Length ratio | 3.2 | max over min |
| Maximum bending angle | 92.9° | P = (−90, −90, 200) kPa |
| Axial payload | 49.8 N, ratio 101 | P = (−90, −90, −90) kPa |
| Transverse tip load | 13.7 N | P = (−90, −90, 200) kPa |
| Bending moment | 1.19 N·m, 23.8 per kg | 87 mm lever |

[Source: arxiv-2612.09247 Table I]

**The control problem.** The arm is nonlinear and redundant. Shape sensors occlude or spoil compliance. Tip-only sensing leaves the internal shape unknown. The authors build an extended piecewise-constant-curvature model from Euler–Lagrange dynamics that includes axial extensibility, direction- and pressure-dependent stiffness, and pneumatic dynamics. The model propagates a configuration estimate that tip measurements correct; there is no internal shape sensor. Motion capture runs at 120 Hz and pressure feedback at 60 Hz. [Source: arxiv-2612.09247 §III–V]

**Results.** With one to three segments, the linear time-varying MPCs cut open-loop tracking error by up to 29%. With more segments the nonlinear MPC exceeds the 20 ms control period. The single-anchor LTV-MPC stays real-time, up to 47 times faster and with up to 53% lower error.

**What does not transfer to a printer.** Nothing about print settings is reported: no layer height, no wall count, no nozzle, no print speed, no leak test method beyond the statement. The value here is the feasibility result and the actuator geometry, not a recipe. The material, the 82A shore and the filament brand are stated, which is the minimum needed to repeat it. [OPEN QUESTION 2026-12-10 — layer height, wall count and the leak-test procedure are not in the main text]

**Honest verdict.** Partly relevant. The printed part is a functional, pressure-tight FDM component, which is exactly the class this wiki tracks. The paper itself is about MPC for a continuum arm, so a reader who wants the control law gains little. A reader who wants to print an airtight TPU bellows gains a confirmed hardware datapoint.

## Snippets

> "Each bellows is printed from thermoplastic polyurethane (TPU 82A, Filaflex, Recreus) by fused deposition modeling on a desktop 3D printer (A1, Bambu Lab). The printed bellows are airtight under both positive and negative pressures without additional sealing."
[Source: arxiv-2612.09247 §III]

> "the single-anchor LTV-MPC remains real-time, up to 47 times faster with up to 53% lower error."
[Source: arxiv-2612.09247 abstract]

## Dead Ends

- Copying the control stack to a hobby arm. It needs motion capture at 120 Hz and bipolar pressure regulation over −90 to 200 kPa.
- Assuming the airtightness claim carries to any TPU. One brand and one shore hardness were tested.
