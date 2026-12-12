---
title: Agentic Real2Sim harness — tools compute, the agent judges
type: concept
tags: [concept, 3d, blender, asset-pipeline, harness, real2sim]
keywords: [x-ray-overlay, priority-queue, numerical-solver, blockout, scene-program]
related:
  - sources/arxiv-2612.15487-aha-3d-real2sim-blender-harness-2026-12-12.md
  - concepts/vibeworlding-3d-agent-stub.md
  - concepts/art-pipeline-v0-requirements.md
  - concepts/ai-assisted-game-dev-workflows.md
  - concepts/agent-harness-castle-project.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

Opened on the 2026-12-12 ingest of @sources/arxiv-2612.15487-aha-3d-real2sim-blender-harness-2026-12-12.md. The question: how should an agent build and repair a 3D scene through tools, and what should it decide itself?

## Narrative

The AHa-3D paper studies a simple loop: an agent writes a Blender scene program, renders it, compares the render with a reference image, and edits the program. The paper finds that the agent is bad at two jobs inside that loop. It cannot find small errors in a side-by-side image. It cannot predict pose and light numbers by trial and error.

The fix is a division of labour. 3D vision tools measure and fit. The agent judges.

| Job | Tool | Agent |
|-----|------|-------|
| Find the worst error | Priority queue over physical error, frame proposals | Decide what is wrong |
| Show a small offset | X-Ray overlay of depth difference and object edges | Read the marked image |
| Fit a pose or a light power | Numerical solver | Accept or reject the fit |

### Transfer to a game asset pipeline

The method generalises past room reconstruction. Any agent-driven blockout or asset pass has the same shape: a target image or blockout, a scene program, a render, and a diff. Three rules carry over.

1. **Mark the error in the image.** Do not hand the agent two pictures and hope it spots a small gap.
2. **Rank the errors.** A single queue stops the agent from fixing objects in an arbitrary order.
3. **Solve numbers, judge fits.** Poses, scales and light values are optimiser work, not language work.

### Where it does not fit

Castle-sim needs authored medieval geometry, not a digital twin of a photographed room. Milestone v0 uses placeholder art (@concepts/art-pipeline-v0-requirements.md), so this pattern is a shelf item for a later 3D pass. It is a reference for harness shape, not a dependency.

Related work: @concepts/vibeworlding-3d-agent-stub.md holds the CCC-primary VibeWorlding line on 3D world construction agents.

## Snippets

```
"brings 3D vision into the agentic loop as tools and leaves the judgments to the agent"
```

## Dead Ends

- Treating AHa-3D as a castle-sim art generator: the output is a faithful reconstruction of a photographed room, not game-ready medieval assets.
