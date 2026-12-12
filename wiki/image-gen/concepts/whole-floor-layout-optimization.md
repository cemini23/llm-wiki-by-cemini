---
title: Whole-Floor Layout Optimization and Its Diffusion Baseline
type: concept
related:
  - sources/arxiv-flooropt-whole-floor-optimization-2612.15330.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

Question this page answers: when a design task has hard constraints, how does a small optimizer compare with a generative image model?

This is a peripheral shelf. The method is not image generation. It exists to hold one measured comparison, from @sources/arxiv-flooropt-whole-floor-optimization-2612.15330.md (2026-12-12).

## Narrative

### The task

Plan a whole building floor. Given an outline, cores, structure and a unit program, produce a partition into apartment or hotel units with exact counts, area ranges, access, openings and service capacity.

The constraints are exact. A count is right or wrong. An area interval is met or not. A required lift is present or absent.

### Two design objects

| Object | Method | What it guarantees |
|---|---|---|
| Raster plan image | Fine-tuned image diffusion | Plausible look; no hard guarantee |
| Vector partition | MILP / DP search | Exact count and coverage by construction |

The image model sees a raster of the outline and a text prompt. The optimizer sees a typed program and searches a finite candidate set.

### What the comparison showed

On 31 supplied outlines, the optimizer held the exact apartment count in 31 of 31 cases. The image baseline held it in 3 of 31. The optimizer left no uncovered area; the baseline left 1.25–1.83% median.

On 40 complete floors against a tool-using language agent, both held the room program. The optimizer returned a valid partition 40/40, the agent 39/40. Required hotel lifts appeared in 12/12 optimizer floors and 0/12 agent floors.

### How to use this page

- Do not read this as "diffusion cannot design". The baseline is one FLUX-associated system, and the authors say so.
- Read it as a boundary case. A generative model with no constraint layer will not hold an exact discrete requirement. Add a validator, or move the constraint into a search.
- The reverse is also true. The optimizer cannot invent a building from a short prompt. It needs the outline and the program.

### Open questions

[OPEN QUESTION 2026-12-12] Does a diffusion model with a constraint solver on top close the gap? Not tested here. The baseline is image-only.

[OPEN QUESTION 2026-12-12] Does the comparison hold on a second diffusion family? One baseline only.

## Snippets

> "FloorOpt preserves every apartment count and covers the domain; the image baseline preserves three counts and leaves larger residuals. This supports explicit program/coverage constraints." [Source: arxiv-2612.15330-flooropt-interpretable-optimization-for-whole-fl.pdf p.8]
