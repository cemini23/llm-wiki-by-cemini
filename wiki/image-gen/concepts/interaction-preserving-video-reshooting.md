---
title: Interaction-preserving video reshooting
type: concept
tags: [concept, video-generation, reshooting, novel-view, camera-control, interaction]
keywords: [video reshooting, interaction preservation, ObjAlive, target-view warp, Plucker rays, coordinate maps, 3D background memory, contact]
related:
  - sources/arxiv-2612-04354-rover-interaction-preserving-video-reshooting.md
  - entities/models/rover.md
  - concepts/camera-controlled-video-generation.md
  - concepts/hand-object-interaction-generation.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Question this page answers: how do you move the camera on an existing video without breaking contact, motion, or object state?

From Rover (arXiv:2612.04354, NVIDIA, NTU, A*STAR), ingested 2026-12-06. See @sources/arxiv-2612-04354-rover-interaction-preserving-video-reshooting.md.

## Narrative

### The task

Video reshooting takes a source video and a target camera path. It returns new views of the same event. General-scene reshooting already works. Interaction reshooting is harder: hands, tools, and robot arms hide the contact region from the source camera. A new view must reveal a contact that no camera ever saw.

### Why geometry alone fails

The common method reprojects the source frames through depth into the target view. That leaves holes behind occlusions. Bad depth also bends thin structures. The generator must then do two jobs at once: fill the hole and correct the projection. Plausible output can still show the wrong finger configuration or the wrong object state.

### The load-bearing idea

Interaction priors live in the generator, not in the dataset. A pretrained image-to-video model already knows how hands hold objects. So the authors generate training clips (ObjAlive), filter them, and train the reshooting model to reconstruct those clips from incomplete geometric views. The generator supplies plausible events. The reshooting model learns to keep them when the camera moves. `[TENTATIVE]` — single source.

This matters because synchronized multi-view interaction video is scarce. Generated clips have no multi-view ground truth, but they do not need one: the pseudo-view pair comes from double reprojection.

### Four conditions

| Condition | What it contributes |
|-----------|---------------------|
| Unwarped source video | Appearance anchor and the true interaction dynamics |
| Target-view warp | Spatially aligned geometry, with holes |
| Plücker camera rays | The viewpoint itself, even where the warp is empty |
| Timestamp-aligned coordinate maps | A link from each warped pixel back to its source pixel |

The rays and maps enter the query and key projections of self-attention. That guides matching between source and target tokens. The source video stays as a separate condition so the model can trust it more than an unreliable warp.

### Long video

History conditioning covers the frame overlap between windows. For the rest, the model rebuilds a static background from generated views and stores it in a shared 3D memory. It renders that memory at later target viewpoints to fill holes, while keeping valid source pixels. Dynamic objects are excluded from the memory.

### What it buys

Blinded four-way human evaluation: 71.6% of interaction-fidelity votes on human–object videos and 63.6% on robotic manipulation, with no robot-specific fine-tuning. Best source–output consistency (MEt3R) in both domains. Hand pose error falls to 6.16 mm from 6.70 mm. That generalization across embodiments is the strongest signal: the interaction prior is not tied to human hands.

### Where it sits

This is a branch of @concepts/camera-controlled-video-generation.md, but it differs in one way. Most camera-control work generates a new scene under a camera path. Reshooting re-renders an existing event. The method also overlaps @concepts/hand-object-interaction-generation.md, because contact is the thing being preserved.

### Practical reading

For persona video, the value is identity and continuity. A generated performance can be re-angled after the fact, and the source frames carry the face. That removes one source of drift between takes. The cost is a 14B backbone, 49 frames per pass, and 50 sampling steps.

### Limits

- The paper states no code or weight release.
- Target trajectories are object-centric, and only one benchmark has synchronized ground truth.
- Depth and camera poses come from a predictor for most inputs, so warp quality sets a ceiling.
- Long video relies on a static background assumption.

## Snippets

> "Plausible outputs can still misrepresent hand geometry, contact relationships, or object-state changes." [Source: arxiv-2612.04354 p.2]

> "The generator supplies plausible events, while the reshooting model learns to preserve them under viewpoint changes." [Source: arxiv-2612.04354 p.2]
