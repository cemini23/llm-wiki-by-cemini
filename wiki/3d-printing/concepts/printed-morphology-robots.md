---
title: Printed Morphology Robots — Geometry as the Controller
type: concept
related:
  - sources/arxiv-casterbot-robophysical-aneuronal-2612.06164.md
  - sources/arxiv-rigid-panel-animatronic-mouth-2612.13795.md
maturity: draft
created: 2026-12-06
updated: 2026-12-12
---

## Raw Concept

A stub hub for 3D-printed robots where the shape of the body does the control work, not electronics or software. Opened by one source: @sources/arxiv-casterbot-robophysical-aneuronal-2612.06164.md.

## Narrative

Most printed robots use the printed part as a frame, then add a controller, sensors, and code. A second line of work asks how much behaviour the body can produce on its own. If the geometry sets the motion, a robot can coordinate with no on-board sensing and no computation.

The first source here makes the case. Casterbot is a six-node ring of 3D-printed motorised caster nodes. Passive springs connect the nodes. It runs open-loop. Two node-level geometry parameters — caster trail and lateral offset — tune the balance of flocking, rigid rotation, and travelling shear waves. The authors call unit geometry a design principle for sensor-free robot collectives.

For a desktop FDM reader the value is a design habit, not a process result. Treat a printed part's geometry as a control parameter. Test the body before you add sensors. The source reports no filament, printer, or print setting, so it yields no FDM process data. [TENTATIVE — one source]

A second entry sits at the edge of the rule. @sources/arxiv-rigid-panel-animatronic-mouth-2612.13795.md uses servos, so the body does not run itself. But the expression comes from the shape and travel of rigid panels, not from material bending. The panel geometry is the mechanism under study. The paper reports no printer, material or settings, so again it gives no FDM process data. [TENTATIVE — one source]

This page is a shelf. Add sources here only when the printed geometry is the mechanism under study, not a frame.

## Snippets

(none — synthesis page)
