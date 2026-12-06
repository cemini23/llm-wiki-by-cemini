---
title: "Morphological Control in a Robophysical Analog of Aneuronal Animals (Casterbot)"
type: source
related:
  - concepts/printed-morphology-robots.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Morphological control in a robophysical analog of aneuronal animals |
| Authors | Alexander Leffell, Manu Prakash |
| Affiliation | Department of Bioengineering, Biology and Oceans, Stanford University |
| Type | arXiv preprint, physics.app-ph |
| arXiv | 2612.06164v1 (3 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.06164-morphological-control-in-a-robophysical-analog-o.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 50 |
| Read status | read |

## Narrative

The paper asks how a body can coordinate itself without neurons. Early animals such as placozoans move by coordinating millions of cilia through elastic force response, with no neurons or muscles. The authors build a robot that copies this idea.

Casterbot is a modular, untethered robot. It has 3D-printed motorised caster nodes, each with a passive rotational degree of freedom. Passive elastic springs connect the nodes. The robot runs open-loop with no on-board sensing and no computation. Yet it shows coherent collective modes: flocking, rigid rotation, and travelling shear waves.

Two node-level geometry parameters control the behaviour:

| Parameter | Meaning | Effect |
|---|---|---|
| Caster trail `l` | Offset of the caster axis | Sets the reorientation length, linearly |
| Lateral offset `d` | Side offset of the caster | Selects orbit handedness in an elastic trap |

In a tetherless six-node ring, `l` and `d` act as independent controls. They tune the balance of flocking, rotation, shear waves, and mixed mobility. Shear waves need a non-zero lateral offset; its sign sets the travel direction, and coherence peaks at an intermediate trail. The robot also escapes a simple cage, and node chirality gives side-selective escape.

**Relevance to a desktop FDM reader: weak.** The 3D-printed nodes are a fabrication convenience, not the object of study. The paper reports no filament, printer, layer height, or process setting. The contribution is embodied control: unit geometry does the work that electronics would normally do. There is one transferable design idea for anyone who prints robot bodies — treat part geometry as a control parameter and test the body before adding sensors. It is not an FDM process paper.

## Snippets

> "Casterbot comprises 3D-printed motorized caster nodes with a passive rotational degree of freedom, coupled by passive elastic springs and driven open-loop with no on-board sensing or computation."
[Source: arxiv-2612.06164-morphological-control-in-a-robophysical-analog-o.pdf p.1]
