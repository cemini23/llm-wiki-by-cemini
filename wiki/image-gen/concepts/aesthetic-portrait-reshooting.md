---
title: Aesthetic portrait reshooting with a video action simulator
type: concept
related:
  - sources/arxiv-2611-37825-simshoot-aesthetic-portrait-reshooting.md
  - entities/models/simshoot.md
  - concepts/agentic-video-editing-orchestration.md
  - concepts/two-pass-generation-workflow.md
  - concepts/persona-consistency-methods.md
maturity: draft
updated: 2026-12-03
---

## Raw Concept

Question this page answers: how do you change a portrait's pose, expression, camera, or light without retouching pixels and without guessing the right strength of the change?

From SimShoot (arXiv:2611.37825, Tsinghua, Vivo, Nanjing University), ingested 2026-12-03. See @sources/arxiv-2611-37825-simshoot-aesthetic-portrait-reshooting.md.

## Narrative

### The problem is two problems

A request like "orbit the camera slightly left" hides two separate decisions:

1. **Which** adjustment to make.
2. **How far** to carry it out.

A single-pass image editor answers both at once. It returns one image, with no scale. "Slightly" can mean a 3-degree orbit or a 30-degree orbit, and the operator must regenerate until one looks right. Repeated full-image synthesis also drifts texture and structure, because each round re-renders the whole canvas.

### The fix: simulate the shoot, then pick a frame

SimShoot separates the two decisions with three roles:

| Role | Job | Decides |
|---|---|---|
| Planner (VLM) | Propose one action from the current portrait plus feedback | which |
| Action simulator (VDM) | Roll the action out as a gradual transition clip | how it looks over time |
| Selector (VLM) | Keep one frame, or reject the action | how far |

The simulator is trained on single-action clips, so each clip shows one isolated adjustment. Identity, clothing, and non-target scene content stay fixed inside the clip. The selector then treats the transition as a continuum and picks the frame where the change reads best.

**Coarse-to-fine selection is the cheap part.** The selector first samples frames across the clip. If the best frame sits near a coarse sample, it opens that local interval and inspects in-between frames. The extra frames cost no new video generation, because the clip already exists. In the paper's example, a coarse scan picks frame 19, and interval refinement picks frame 17 with a more comfortable margin.

### Why a video model, not an image model

A video diffusion model predicts coherent intermediate states along a trajectory. That is exactly what an extent sweep needs. An image editor has no notion of a path, so it can only return endpoints. The ablation shows the gap: with an image editor as the simulator, only 16.7% of actions read as monotonic, against 92.9% for the video model, and generation calls per portrait rise from 3.29 to 18.88.

### Isolation is the hard constraint

A useful action must not change anything else. The data pipeline enforces this:

- **Camera** comes from rendered 3D trajectories, so camera motion carries no subject motion.
- **Pose, expression, and depth of field** come from verified start/end pairs, so the endpoint defines the change.
- **Lighting** comes from a linear-light blend, which avoids the drift that a full re-render introduces.

This isolation is what lets a closed loop keep prior edits intact. Without it, round 2 would undo round 1.

### The closed loop is the load-bearing part

Freezing the plan after round 1 costs real accuracy. Accepted edits drop from 650 to 594, and 30% of open-ended plans exhaust without reaching a good result, against 0% for adaptive replanning. Replanning also recovers from rejection: when a round drifts the mouth during a pose change, the planner rewrites the next action to preserve the lips.

### Where it does not apply

The action space excludes retouching, color grading, cropping, aspect-ratio change, and object insertion or removal. A request to smooth skin, change the colour grade, or add a prop is out of scope by construction. For those, the edit stays a pixel-editing problem; see @concepts/two-pass-generation-workflow.md.

The other limit is the base model. SimShoot trains on MiniMax H3, whose community licence excludes several jurisdictions. Any deployment inherits that restriction.
