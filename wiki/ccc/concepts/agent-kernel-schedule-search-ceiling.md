---
title: "Agent kernel schedule search — safe tuning has a measured ceiling"
type: concept
related:
  - sources/arxiv-blaze-portable-ml-compilation-2612.13627.md
updated: 2026-12-10
maturity: draft
---

## Raw Concept

Question this page answers: when an agent tunes low-level compute code, what contract keeps it safe, and where does its advantage end?

From Blaze (`@sources/arxiv-blaze-portable-ml-compilation-2612.13627.md`).

## Narrative

### The contract

Blaze separates two files:

- `.blz` holds the operator math;
- `.lum` holds the schedule: tiling, staging, thread mapping, pipeline depth.

An agent may edit `.lum` without touching `.blz`. By construction, it cannot change the operator's semantics. The compiler then checks bounds, barriers, and IR with Z3, and compares a float64 shadow run.

This is a general pattern for agent-editable performance work: give the agent a narrow, typed surface with a verifier, and keep the semantic core out of reach.

### The result

Across six backends, agents wrote **1.6x to 4.9x less code** in Blaze than in raw CUDA, HIP, Triton, or Mojo. They reached strong first-iteration speed with zero register spills.

The ceiling is equally clear. On irregular gather and scan kernels, raw HIP and Triton agents overtook Blaze by **Iteration 3**. The schedule language exposes outer tiles and pipeline depth, not intra-tile lane layout or irregular prefetch.

### The lesson

A verified agent surface optimises the common case and caps the tail. That is a good trade for safety and code volume, and a bad trade when the kernel class needs hardware detail that the surface hides.

Use this as a test for any agent-editable compute contract: does the task class need detail below the contract boundary? If yes, the agent will hit a ceiling.

Single paper, single author. `[TENTATIVE]`

## Snippets

> "a tuning agent can modify .lum freely without any risk of altering the operator's math" [Source: arxiv-2612.13627-blaze-portable-ml-compilation-from-plain-loops-f.pdf p.3]

> "raw HIP and Triton agents overtake Blaze by Iteration 3 on irregular gather and scan kernels" [Source: same, p.3]
