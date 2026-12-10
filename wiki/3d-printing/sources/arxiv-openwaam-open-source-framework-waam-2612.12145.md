---
title: "OpenWAAM — one open-source framework for melt pool, part thermal history and robot motion (2612.12145)"
type: source
related:
  - concepts/industrial-am-monitoring.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | OpenWAAM: an Open-Source Framework Linking Melt-Pool Physics, Part-Scale Thermal History and Robot Motion for Wire Arc Additive Manufacturing |
| Authors | Achuth Chandrasekhar, Amir Barati Farimani (Carnegie Mellon University) |
| Type | arXiv preprint, cs.CE |
| arXiv | 2612.12145v1 (7 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.12145-openwaam-an-open-source-framework-linking-melt-p.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 38 |
| Code | MIT licence, about 8,600 lines of Python, `github.com/BaratiLab/openwaam` |

## Narrative

Wire arc additive manufacturing (WAAM) joins three problems that are normally simulated in three separate tools. One bead has a melt pool. The whole part accumulates heat over hours. A six-axis arm carries the torch and has reach, joint-limit and joint-speed constraints. OpenWAAM puts all three in one code base with one description of process, material, toolpath and time.

**What is actually coupled.** A free-surface melt-pool solver solves bead shape, fluid flow and heat transfer with a THINC/WLIC interface. A part-scale thermal and inherent-strain model activates elements as material arrives. A robot planner carries flexible-joint arm dynamics. The thermal model reads the timed robot trajectory, not a nominal path. The arm and the pool can advance together in a two-way co-simulation. [Source: arxiv-2612.12145 §1–2]

**Validation method.** The numerical methods are checked against analytic solutions first. The models are then compared with measurements from eight published studies. The inputs were fixed **before** the data were examined, which makes this a pre-registered comparison rather than a fit. [Source: arxiv-2612.12145 abstract]

**The headline numbers are an error budget, not a capability claim.**

| Test | Result |
|---|---|
| First-layer peak plate temperature, four-layer steel wall, four thermocouples | within 14 K |
| Mean arc current on a held-out torch-height ramp | MAE 5.9 A |
| Response to fast torch-height change | under-predicted by an order of magnitude |
| Mean plate-temperature error, 32-layer walls, fixture heat loss changed | 57 K |
| Same error, recorded robot timing replayed | 2 K or less |
| Walls rejected for porosity on radiographs | not identified by the defect indicators |
| Distortion | magnitude matched only, after per-geometry calibration |

**Read the error budget as the contribution.** The fixture heat-loss term moves the answer by 57 K. The robot timing term moves it by 2 K or less. That tells an engineer where to spend effort: measure the fixture, do not chase arm timing. Both figures rest on one thermocouple of uncertain position, so they are ranked evidence, not absolute accuracy. [TENTATIVE — one thermocouple]

**Deposition geometry.** On the test solids the beads reach at least 98% of the area of every slice, and the wire volume is within 10% of the solid's volume. The planner works on any voxel solid with no part-specific rules. [Source: arxiv-2612.12145 §4, Tables S13–S14]

**Where it fails.** The defect indicators did not catch the two walls that radiography rejected. Distortion matched in magnitude only, and only after calibration on each geometry. An impeller simulated in three alloys shows that one toolpath produces different interpass waits per alloy, which is a useful process-timing result and not a prediction result. The authors state the scope plainly: comparative studies of process timing and thermal history in steel are supported; defect and distortion prediction in complex parts needs more validation. [Source: arxiv-2612.12145 abstract, §5]

**FDM relevance: none.** This is GMAW wire arc on a robot. No filament, no extruder, no bed, no slicer, no layer fan. A Bambu user gains nothing operational from it.

**What transfers anyway.** Three methodological items apply to any thermal model on any machine. First, publish an error budget that ranks the terms; do not publish a single error number. Second, fix inputs before looking at data. Third, check each solver against an analytic case before trusting a coupled run. The MIT licence and public tests are the reason the framework is auditable at all.

## Snippets

> "OpenWAAM is suited to comparative studies of process timing and thermal history in steel; predicting defects and distortion in complex parts needs further validation."
[Source: arxiv-2612.12145 abstract]

> "heat loss to the fixture changed the mean plate-temperature error by 57 K, while replaying recorded robot timing changed it by 2 K or less; both figures rest on one thermocouple of uncertain position."
[Source: arxiv-2612.12145 abstract]

> "OpenWAAM is available under the MIT license at https://github.com/BaratiLab/openwaam"
[Source: arxiv-2612.12145 §32]

## Dead Ends

- Treating the 14 K and 5.9 A figures as general accuracy. They are one wall geometry and one torch-height ramp on steel.
- Reading "open source" as "ready for a hobby farm". The solver stack targets a robot cell with a wire feeder.
