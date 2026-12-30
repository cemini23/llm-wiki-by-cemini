---
related:
  - sources/sana-wm-minute-scale-world-model.md
  - entities/models/sana-wm.md
  - concepts/world-models-video-generation.md
  - sources/arxiv-2606-09507-prisma-world-multi-agent-video.md
  - entities/models/prisma-world.md
  - concepts/multi-agent-cross-view-video-world-models.md
  - sources/arxiv-2606-09828-mirage-latent-spatial-memory.md
  - entities/models/mirage.md
  - concepts/latent-spatial-memory-video-world-models.md
  - sources/arxiv-2606-13376-moverse-panoramic-gaussian-world.md
  - concepts/panoramic-gaussian-video-world-models.md
  - entities/models/moverse.md
  - sources/arxiv-2606-16449-permavid-disentangled-context-memory.md
  - concepts/disentangled-context-memory-video-edits.md
  - entities/models/permavid.md
  - sources/arxiv-2606-13768-cineorchestra-entity-centric-cinematic-video.md
  - concepts/entity-centric-cinematic-video-conditioning.md
  - entities/models/cineorchestra.md
  - sources/arxiv-2606-17536-omnidrive-llm-choreographed-driving-world.md
  - concepts/llm-choreographed-multi-view-world-models.md
  - concepts/implicit-memory-retrieval-video-world-models.md
  - entities/models/car.md
  - sources/arxiv-2606-23105-car-implicit-memory-video-world.md
  - sources/arxiv-2606-27345-raype-ray-space-positional-encoding-3d-video.md
  - concepts/ray-space-positional-encoding-video.md
  - sources/arxiv-2602-22960-ucm-camera-control-memory-world-models.md
  - concepts/ucm-time-aware-pe-warping-world-models.md
  - sources/arxiv-2607-01869-qwerty-query-warped-video-motion-control.md
  - concepts/query-warped-video-motion-control.md
  - entities/models/moworld.md
  - sources/arxiv-2607-06216-moworld-flash-world-model.md
  - sweeps/2026-07-13-daily.md
  - entities/models/wonder.md
  - entities/models/garfield.md
  - sources/arxiv-2607-26037-wonder.md
  - sources/arxiv-2607-25984-schroedingers-cat.md
  - entities/benchmarks/camworldqa.md
  - sources/arxiv-2608-18710-camworldqa.md
  - entities/models/merope.md
  - entities/models/cameraeditor.md
  - sources/arxiv-2609-01252-merope.md
  - sources/arxiv-2609-01479-cameraeditor.md
  - sweeps/2026-09-02-daily.md
  - sources/arxiv-2610-02180-generative-cinematographer.md
  - concepts/constrained-braided-diffusion-sampling.md
  - sources/arxiv-2610-02210-moore-escher-penrose.md
  - sources/arxiv-2610-03636-logo-video-consistency.md
  - sources/arxiv-2610-06687-chronoworld.md
  - sources/arxiv-2610-12442-lego-exo-to-ego.md
  - concepts/latent-action-learning-video-dit.md
  - sources/arxiv-2611-26617-one-prior-two-dynamics-latent-action.md
  - concepts/audio-grounded-dialogue-recinematography.md
  - sources/arxiv-2611-33147-one-take-many-cameras-recinematography.md
  - sources/arxiv-2611-34944-anycam-anchor-camera-video-generation.md
  - sources/arxiv-2612-04354-rover-interaction-preserving-video-reshooting.md
  - concepts/interaction-preserving-video-reshooting.md
  - entities/models/rover.md
  - sources/arxiv-2612-07890-codev-agentic-coding-video.md
  - concepts/code-proxy-video-control.md
  - entities/models/codev.md
  - sources/arxiv-2612.22924-surround-camera-controllable-360-video-generatio.md
  - sources/arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.md
title: Camera-Controlled Video Generation
type: concept
tags: [concept, video-generation, camera-control, 6-dof, conditioning]
keywords: [camera control, 6-DoF camera trajectory, Plucker coordinates, Plucker mixing, UCPE, dual-branch camera control, metric-scale camera pose, camera conditioning, temporal VAE stride, revisit trajectory]
maturity: draft
created: 2026-05-16
updated: 2026-12-30
---

## Relations

@sources/sana-wm-minute-scale-world-model.md @entities/models/sana-wm.md @concepts/world-models-video-generation.md @entities/models/prisma-world.md @concepts/multi-agent-cross-view-video-world-models.md @concepts/query-warped-video-motion-control.md @sources/arxiv-2610-02180-generative-cinematographer.md @concepts/constrained-braided-diffusion-sampling.md @sources/arxiv-2610-02210-moore-escher-penrose.md @sources/arxiv-2610-03636-logo-video-consistency.md @sources/arxiv-2610-06687-chronoworld.md @sources/arxiv-2610-12442-lego-exo-to-ego.md

## Raw Concept

Stub created during the cross-wiki ingest of NVIDIA's SANA-WM paper (@sources/sana-wm-minute-scale-world-model.md), routed from the OSINT workspace 2026-05-16. Anchors the technique of conditioning video generation on an explicit camera trajectory.

## Narrative

**Camera-controlled video generation** conditions a video model on an explicit 6-DoF camera trajectory (position + orientation) so the synthesized video follows a chosen motion path through the scene. A core difficulty: aggressive temporal VAE compression collapses many raw frames into one latent token, destroying fine camera motion. SANA-WM's answer is **dual-branch camera control** — a latent-rate UCPE branch capturing global trajectory structure plus a raw-frame Plücker mixing branch that restores fine motion inside each temporal VAE stride. Accurate **metric-scale** pose annotation (consistent real-world units) is a prerequisite, which is why SANA-WM built a dedicated pose-recovery annotation pipeline. → @entities/models/sana-wm.md

**2026-07-02 additions:** **RayPE** (@concepts/ray-space-positional-encoding-video.md) injects Plücker rays directly into Wan2.2 self-attention Q/K (zero-init). **UCM** (@concepts/ucm-time-aware-pe-warping-world-models.md) warps 3D PEs of memory frames for world-model revisit consistency.

**2026-07-04 addition:** **QWERTY** (@concepts/query-warped-video-motion-control.md) is the inference-time branch of the same camera-control story: derive optical flow from depth + camera pose, then warp semantic query channels during early denoising instead of training a camera-control module.

**2026-11-29 addition — AnyCam: the anchor object as camera.** AnyCam (@sources/arxiv-2611-34944-anycam-anchor-camera-video-generation.md) replaces both camera parameters and warped geometry with a reconstructed anchor object. The user picks an object; SAM 3D reconstructs it; the mesh is rendered along the target trajectory. That rendering is the camera signal. It is scale-aware (the anchor sets scale), view-complete (the mesh has a back side), and object-relative (orbits are specified against the object). The H-Concat layout keeps source and target as separate tokens at the same time index, so the model streams. This is a third camera representation alongside the parameter and depth-warp families. It suits object-centric moves, not head motion, because the anchor cannot be a person.
