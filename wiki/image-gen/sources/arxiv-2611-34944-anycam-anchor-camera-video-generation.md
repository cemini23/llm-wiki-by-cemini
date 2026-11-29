---
title: "AnyCam: an anchor object represents the camera for video generation (arXiv:2611.34944)"
type: source
maturity: draft
tags: [paper, video-generation, camera-control, single-image-to-video, reconstruction, streaming, adobe]
keywords: [AnyCam, AnyCam-AR, anchor object, object-centric camera control, SAM 3D, H-Concat, scale-aware, view-complete, novel view synthesis]
related:
  - concepts/camera-controlled-video-generation.md
  - concepts/world-models-video-generation.md
updated: 2026-11-29
read_status: read
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AnyCam: Anything Can Represent Camera for Video Generation |
| Authors | Weijie Lyu (UC Merced), Zhixin Shu (Adobe Research), Yuntian Ke (UPenn), Ming-Hsuan Yang (UC Merced) |
| Type | arXiv preprint, cs.CV |
| arXiv | 2611.34944v1, 25 Nov 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2611.34944-anycam-anything-can-represent-camera-for-video-g.pdf` |
| URL | https://arxiv.org/abs/2611.34944 |
| Project page | https://weijielyu.github.io/AnyCam |
| Pages | 27 |
| Read status | read |
| Domain fit | **On-topic.** Camera-controlled video generation with an object-centric trajectory. Useful for cinematic persona video and product re-angles. |

## Narrative

### The problem

Camera-controlled video generation re-renders a video along a target camera path. The hard case is the object-centric move: orbit around an object. Most methods fail here because their camera representation is weak.

Two common representations break:
- **Camera parameters.** A monocular video fixes the scene only up to a global scale. The same parameters fit many scales, so the generated motion is ambiguous.
- **Warped depth or point cloud.** These cover only the visible surface. A large orbit hits the back of the object, where the warp is empty or distorted.

### The method

AnyCam represents the camera by an **anchor object** in the scene.

1. The user picks an anchor object.
2. SAM 2 tracks it across the source video to give the source camera representation.
3. SAM 3D reconstructs it as a mesh from one frame.
4. The reconstruction is rendered along the target trajectory. That rendering is the target camera signal.

The anchor rendering has three properties the authors emphasise:

| Property | Meaning |
|----------|---------|
| Scale-aware | The anchor's size sets a consistent scale; translation length is unambiguous. |
| View-complete | The reconstructed object exists on its unobserved side, unlike a depth warp. |
| Object-relative | A 90 degree orbit is specified relative to the object, with no metric scene scale. |

**H-Concat conditioning.** Source and target frames stay as separate tokens at the same temporal index. The source is offset in height. Each half gets its camera representation through channel concatenation. The diffusion transformer denoises only the target half. This layout is streamable: the first target frame needs only one source frame, not the whole source clip.

**AnyCam-AR.** A few-step streaming variant distilled from the bidirectional model. It runs on the fly and streams at 3.63 FPS.

**Training data.** Quadruplets of source video, source camera, target camera, and target video. Built from MultiCamVideo (7,810 dynamic clips) and DL3DV (5,217 static captures). A vision-language model (Qwen3-VL) proposes valid anchors during data preparation.

### Results

| Benchmark | Metric | AnyCam | Best baseline |
|-----------|--------|--------|---------------|
| CO3D (video) | anchor IoU | 0.814 | under 0.40 |
| DAVIS | translation error | 0.028 | 0.046 |
| RealEstate10K (165 frames) | rotation error | 4.84 | 13.92 (InSpatio-World) |
| Mip-NeRF 360 (single image) | FID | 80.1 | 94.3 |
| CO3D (single image) | oPSNR | 13.52 | 12.12 (SEVA) |

On long video, the anchor rendering gives every chunk a fixed reference to the object, so AnyCam-AR stays registered over hundreds of frames where the baselines drift.

### Limits

The anchor must be rigid, stationary, visible in all frames, large enough to reconstruct, and have a clear orientation. The paper's anchor-selection prompt rejects people, animals, cloth, water, symmetric objects, and flat surfaces. This rules out a face as the anchor, so AnyCam is not a talking-head or selfie camera tool.

### Workspace relevance

This is a strong camera-control route for object-centric moves. For persona work it fits product-in-hand shots, room or set reveals, and orbit-around-object clips. It is not a head-motion tool, because the anchor cannot be a person.

The streaming variant matters for interactive use. The H-Concat layout is the reusable idea: keep source and target as separate token streams at the same time index to stay streamable without a custom attention mask.

## Snippets

> "We present AnyCam, a method that represents the camera with an anchor object in the scene." [Source: arxiv-2611.34944 p.1]

> "Our H-Concat keeps the source and target as separate tokens at the same temporal index and offsets the source in height, so the base model is used without new parameters or a custom attention mask." [Source: arxiv-2611.34944 p.4]

> "AnyCam has the lowest translation error, 0.028 against 0.046 for the next best method." [Source: arxiv-2611.34944 p.7]
