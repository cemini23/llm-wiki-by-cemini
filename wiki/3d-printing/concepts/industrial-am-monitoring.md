---
title: Industrial AM — Monitoring, Smart Factories, and Metal Processes
type: concept
tags: [industrial, LPBF, SLS, smart-factory, ML, background]
keywords: [SFE, noise-aware optimization, SLS control, CFRC-AM, cementitious extrusion]
related:
  - concepts/print-farm-operations.md
  - concepts/print-job-scheduling.md
  - concepts/fault-detection.md
  - concepts/extrusion-control.md
  - concepts/fdm-printing.md
  - sources/2025-leet-ts-aces-smart-factory.md
  - sources/2025-schenka-noise-aware-parallel-optimization.md
  - sources/2025-toshani-sls-laser-power-noise.md
  - sources/2025-liang-microscale-sls-cu-uv.md
  - sources/2025-parvaresh-cfrc-am-se-wdnn.md
  - sources/2026-mohammadi-rce-lqr-extrusion.md
  - sources/2025-khod-xray-ct-am-protocol-ai.md
  - sources/2025-banerjee-neuromorphic-lpbf.md
  - sources/2026-pelaez-stgt-lpbf-quality-prediction.md
  - concepts/volumetric-additive-manufacturing.md
  - sources/arxiv-track-height-control-am-2611.07704.md
  - sources/arxiv-monolithic-optomechanical-chassis-2611.06898.md
  - concepts/precision-optomechanics-am.md
  - sources/arxiv-bulk-cmsx-4-single-crystal-lded-2611.16535.md
  - sources/arxiv-ded-agent-agentic-thermal-simulation-2611.32822.md
  - sources/arxiv-predictive-reactive-digital-twin-waam-2612.04040.md
  - sources/arxiv-macrosegregation-dissimilar-metal-welding-2612.06976.md
  - sources/arxiv-openwaam-open-source-framework-waam-2612.12145.md
maturity: draft
created: 2026-06-01
updated: 2026-12-10
---

## Relations

@concepts/print-farm-operations.md @concepts/print-job-scheduling.md @concepts/fault-detection.md @concepts/extrusion-control.md @concepts/fdm-printing.md @sources/2025-leet-ts-aces-smart-factory.md @sources/2025-schenka-noise-aware-parallel-optimization.md @sources/2025-toshani-sls-laser-power-noise.md @sources/2025-liang-microscale-sls-cu-uv.md @sources/2025-parvaresh-cfrc-am-se-wdnn.md @sources/2026-mohammadi-rce-lqr-extrusion.md @sources/2025-khod-xray-ct-am-protocol-ai.md @sources/2025-banerjee-neuromorphic-lpbf.md @sources/2026-pelaez-stgt-lpbf-quality-prediction.md

## Raw Concept

Ingest pass 13 — smart-factory formal methods, farm-scale noise modeling, SLS/LPBF/metal/composite AM beyond hobby FFF. Updated 2026-06-12 with graph-transformer LPBF quality prediction (@sources/2026-pelaez-stgt-lpbf-quality-prediction.md).

## Narrative

Bridges @concepts/print-farm-operations.md (heuristic fleet ops) with **formal** (@sources/2025-leet-ts-aces-smart-factory.md) and **statistical** (@sources/2025-schenka-noise-aware-parallel-optimization.md) factory-scale methods. Metal/SLS/LPBF papers are **background** — reader with one FDM machine can ignore until scaling.

### LPBF in-situ monitoring — two 2025–2026 angles

| Paper | Sensing | Model | Key metric |
|-------|---------|-------|------------|
| @sources/2025-banerjee-neuromorphic-lpbf.md | Photodiode (plasma + IR) | Spiking NN on Intel Loihi | Anomaly on laser energy drop |
| @sources/2026-pelaez-stgt-lpbf-quality-prediction.md | Coaxial melt-pool camera | STGT (dual-attention graph transformer) | R² 0.719 with cross-layer 3D neighborhood |

Pelaez et al. (arXiv 2606.10227) argues image/sequence models underperform because they ignore **cross-layer thermal history**. Their weighted k-NN graph connects fusing points in 3D; STGT's neighborhood attention peaks on the immediately preceding layer (layer offset +1), matching physical reheating intuition. Evaluated on NIST AMS 100-69 overhang benchmark (88k fusing locations, micro-XCT ground truth). [TENTATIVE] Single benchmark geometry — transfer to other parts unproven.

Contrast with consumer FDM (@concepts/fault-detection.md): Bambu's stack is gross-failure classification on enclosure camera + lidar; this LPBF work targets **spatially resolved ex-situ quality regression** from melt-pool dynamics — factory QA tier, not spaghetti detection.

### DED — closed loop held on a microstructure, not a geometry

@sources/arxiv-bulk-cmsx-4-single-crystal-lded-2611.16535.md is the clearest case in this wiki where the control target is a material property. The team prints a single-crystal nickel superalloy (CMSX-4) rod by L-DED. An infrared camera reads the melt pool; its signal drives laser power down as the build rises. A simulation, not the camera, sizes an external cooling setup.

| Loop element | What the paper uses |
|---|---|
| Sensor | Optris PI05M IR camera, 10 Hz, 382 × 288 pixels |
| Actuator | Laser power, reduced from 1200 W to 1000 W over the first 15 mm |
| Model | Process simulation of heat input against heat extraction |
| Target | Continuous epitaxial growth, checked by EBSD |

The result is single-crystal growth to nearly twice the height that power control alone reaches, and a 47% shorter solutionizing heat treatment. [TENTATIVE — one alloy, one machine, rod geometry]

The counterpart paper, @sources/arxiv-track-height-control-am-2611.07704.md, controls a geometry (track height) on the same class of machine. Read the two together: same process family, two different controlled variables.

### DED — the model itself built by agents

@sources/arxiv-ded-agent-agentic-thermal-simulation-2611.32822.md automates the step before any control loop: it writes the FE thermal model and calibrates it. A supervisor agent runs three specialists. One turns a plain-language build request into a JSON specification. One builds and checks a FEniCSx thermal model with a Goldak heat source and element activation along the toolpath. One fits the heat-source parameters to thermocouple data through a HOPGD surrogate in a trust-region loop.

On five published L-DED builds, error fell to 0.89–2.48% in three rounds for four builds. The fifth, a multi-track band on a tube, stopped at 8.26%, and the authors blame model form rather than the heat source.

The transferable point for a farm is not the metal process. It is the failure mode: an under-specified request raised error from 9.13% to 13.12%. The agent flags every assumed parameter. A model built from guessed inputs looks as confident as one built from measured inputs.

### WAAM — thermal-aware scheduling of many parts (2026-12-06)

@sources/arxiv-predictive-reactive-digital-twin-waam-2612.04040.md turns the cooling wait into a scheduling problem. Wire arc AM must stop between passes until the part cools. Instead of idling, the scheduler interleaves deposition across several parts. An offline multi-part finite element model with balanced truncation predicts job durations within 10% and cuts simulation time by 65%. A set-partitioning optimisation batches the parts. An online queue-based scheduler then reacts to in-situ thermal readings.

On a 12-part, three-geometry order the predicted plan was 881 min against 897 min measured, 55% shorter than fabricating every part alone. Batching gave most of the gain; offline optimisation added 8% and 14% over two baselines.

The hardware is metal WAAM, outside a Bambu farm. The pattern that transfers to a print farm is the two-layer loop: an offline model sets the batch plan, and an online rule reacts to sensor data. That is the same shape as the control loops above, moved up one level from the melt pool to the job queue. [TENTATIVE — one order, one machine]

### Multi-metal interfaces — segregation as a composition problem (2026-12-08)

@sources/arxiv-macrosegregation-dissimilar-metal-welding-2612.06976.md models what happens when copper and steel melt together. Incomplete mixing in the pool sets the interface composition, and that composition is a material property, not a geometry. A quasi-2D thermal-fluid model with CALPHAD liquid fractions reproduces the iron-rich peninsula and copper-rich beach seen in one earlier weld. The controlling variable is the Marangoni flow strength: at 10% stress a peninsula forms; at 1% the steel mixes where it melted; at 100% the flow mixes it before it freezes.

For this page the value is the **failure mode**, not the process. Multi-metal AM parts fail at the interface through segregation and cracks. A composition model is the QA analog of the geometry and microstructure loops above.

The second value is methodological. The authors benchmark nine advection schemes before they trust a run, and find that upwind smears sharp fronts while sharpening schemes overshoot. Any thermal model on any machine should do the same check. [TENTATIVE — one simulation, checked against one earlier experiment]

### WAAM — one framework for pool, part and robot (2026-12-10)

@sources/arxiv-openwaam-open-source-framework-waam-2612.12145.md answers the question the papers above leave open: how much of the observed error comes from the melt pool, how much from the part, and how much from the machine. OpenWAAM couples a free-surface melt-pool solver, a part-scale thermal and inherent-strain model, and a robot planner with flexible-joint dynamics in one MIT-licensed Python package with one description of process, material, toolpath and time.

The contribution is the **error budget**, not a headline accuracy figure. On the same 32-layer walls, changing the fixture heat-loss term moved the mean plate-temperature error by 57 K, while replaying the recorded robot timing moved it by 2 K or less. Both figures rest on one thermocouple of uncertain position, so they rank the terms rather than bound the total.

The scope statement is equally useful. The framework is suited to comparative studies of process timing and thermal history in steel. It did **not** identify the two walls that radiography rejected for porosity, and it matched distortion magnitude only after per-geometry calibration. An impeller simulated in three alloys shows one toolpath producing different interpass waits per alloy.

**Method, not process, transfers.** Three habits apply to any thermal model on any printer: fix inputs before looking at data; publish a ranked error budget instead of one number; check the solver against an analytic case before a coupled run. [TENTATIVE — one steel geometry, eight comparison studies]

## Snippets

(none — synthesis page)
