---
title: "FloorOpt: Interpretable Optimization for Whole-Floor Design (arXiv:2612.15330)"
type: source
tags: [paper, optimization, architectural-design, floorplan, baseline, non-generative]
keywords: [FloorOpt, MILP, dynamic programming, whole-floor, FLUX baseline, constraint satisfaction]
related:
  - concepts/whole-floor-layout-optimization.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

- Title: FloorOpt: Interpretable Optimization for Whole-Floor Architectural Design
- Authors: Ewsey Obzherin, Mikhail Kuznetsov, Denis Bobkov, Anastasia Antsiferova, Valentin Khrulkov, Art Prosvetov, Andrey Kuznetsov (FusionBrain; MIRAI; HSE)
- Type: arXiv preprint, math.OC, 2612.15330v1, 9 Dec 2026
- Location: `research to be indexed/image-gen/arxiv-2612.15330-flooropt-interpretable-optimization-for-whole-fl.pdf`
- Retrieved: 2026-12-12
- Read-status: read

## Narrative

This is not an image-generation paper. It is a mixed-integer and dynamic-programming optimizer for building floors. It belongs in this wiki for one reason: it benchmarks against an image-diffusion system and wins on hard constraints. That result is a useful datapoint about what diffusion is bad at.

### What it produces

Input is a metric polygon outline plus fixed elements: cores, protected structure, occupied regions, prescribed circulation. A language model compiles a typed brief. Output comes in two modes:

- Typed unit polygons: apartment or hotel unit shells that tile the floorable area exactly, with the requested count per type and area intervals.
- Complete room layouts: each unit is split into rooms with doors, windows and wet-area routing, under capacity limits.

The pipeline is a finite search: access hypotheses, DP or MILP shell selection, room refinement, then resource assignment. A failed room build feeds back into the shell stage.

### The comparison

Shell output, against a fine-tuned FLUX.1-Kontext-dev with rank-16 LoRA on 3,158 floor plans:

| Set | Method | Exact count | Residual area | Rectangularity |
|---|---|---|---|---|
| 21 authored requests | FloorOpt | 21/21 | 0.00% | 0.988 |
| 21 authored requests | Image diffusion | 2/21 | 1.25% | 0.901 |
| 10 real contours | FloorOpt | 10/10 | 0.00% | 0.927 |
| 10 real contours | Image diffusion | 1/10 | 1.83% | 0.817 |

Complete floors against a tool-using GPT-5.6 SOL agent on 20 hotel and 20 residential requests:

- Exact room program: 40/40 for both.
- Valid partition: 40/40 for FloorOpt, 39/40 for the agent.
- Requested hotel lifts represented: 12/12 for FloorOpt, 0/12 for the agent.

Human preference: five raters, 40 pairs, 190 explicit votes, Krippendorff's α = 0.35. The paper reports preferences in favour of FloorOpt but runs no blinding, and α = 0.35 is weak agreement.

### What this says about image diffusion

The baseline is one FLUX-associated system, not diffusion as a class. The authors say this directly. So the claim is narrow: a raster image model with a text prompt does not reliably hold an exact apartment count, an exact area budget, or a required lift.

That is the expected failure. A pixel model optimises plausibility. It has no hard constraint layer. FloorOpt puts the constraint in the search space, so it cannot return an invalid count.

The reverse gap is also visible. FloorOpt needs a supplied outline, cores and program. It does not invent a building. Diffusion handles open-ended appearance; FloorOpt handles a closed specification.

### Judgement

Honest fit for this wiki: **peripheral, but keep**. It is not a method to copy for image generation. It is the clearest published measurement in this batch of where a generative image model loses to a small constrained optimizer. [TENTATIVE — one source, one diffusion baseline, human study unblinded]

## Snippets

> "FloorOpt preserves every apartment count and covers the domain; the image baseline preserves three counts and leaves larger residuals." [Source: arxiv-2612.15330-flooropt-interpretable-optimization-for-whole-fl.pdf p.8]

> "Our archived raster baseline is a particular FLUX-associated system [1], not an evaluation of these specialized methods or of diffusion as a class." [Source: arxiv-2612.15330-flooropt-interpretable-optimization-for-whole-fl.pdf p.2]

## Dead Ends

- No image-generation method to port. The optimizer runs on polygons and MILP, not latents. There is no sampler, no denoiser and no prompt path. Do not add this to a diffusion pipeline.
