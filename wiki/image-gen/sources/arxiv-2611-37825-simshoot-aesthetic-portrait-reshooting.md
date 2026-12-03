---
title: "SimShoot — aesthetic portrait reshooting with video action simulators (arXiv:2611.37825)"
type: source
related:
  - concepts/aesthetic-portrait-reshooting.md
  - entities/models/simshoot.md
  - concepts/agentic-video-editing-orchestration.md
  - entities/models/minimax-h3-pose-transfer-lora.md
maturity: draft
read_status: read
updated: 2026-12-03
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Edit the Shoot, Not the Shot: Aesthetic Portrait Reshooting with Video Action Simulators |
| Authors | Shen Ou-Yang, Dong Chen, Xianhui Lin, Xiaoming Li (corresponding) |
| Affiliations | Tsinghua University, Vivo, Nanjing University |
| Type | arXiv:2611.37825v1 [cs.CV] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2611.37825-edit-the-shoot-not-the-shot-aesthetic-portrait-r.pdf` |
| URL | https://arxiv.org/abs/2611.37825 · https://shenouy03.github.io/simshoot |
| Retrieved | 2026-11-30 |
| Pages | 18 |
| Read status | read (abstract, method, dataset, results tables, ablations) |

## Narrative

### What it is

SimShoot improves a portrait by simulating a photo shoot, not by retouching the final frame. A vision-language planner proposes one photographic action at a time. A video diffusion model acts as an **action simulator**. It generates that single action as a gradual 39-frame transition. A selector then keeps the best frame, or rejects the action and sends feedback to the next round.

The split is deliberate. The planner decides **which** adjustment to make. The frame selector decides **how far** to carry it out. A single-pass image editor collapses both decisions into one output, so the operator cannot calibrate the strength of "zoom in slightly".

### Action space — read carefully

The permitted action space is Camera, Pose, Expression, and Lighting. The paper **excludes** post-capture cropping, aspect-ratio change, global color grading, beauty retouching, and scene object insertion or removal [Source: arxiv-2611.37825 ... p.3].

So this is not a retouching paper. It is a photograph-simulation paper. The name "Aesthetic Portrait Reshooting" is meant to separate it from the retouching class.

Actions are written in a structured DSL, for example `camera.zoom(direction=in)`, `camera.aperture(direction=wider)`, `light.fill(direction=stronger)`. Body-pose and one-sided expression parameters use the subject's own left and right. Camera, gaze, and key-light directions use the viewer's image plane. This removes the left/right ambiguity that spoils text-only edits.

### Training data — three routes

Each training clip must show one isolated action, with identity, clothing, and non-target scene content held steady.

| Route | What it gives | How it is built |
|---|---|---|
| BlenderSynth | Exact 3D camera geometry | 20 Objaverse objects in 10 scenes; orbit, translate, and fixed-position zoom rendered in Blender Cycles; ray-cast checks drop collisions and framing errors |
| RealSynth | Pose, expression, shallow depth of field | Verified start/end portrait pairs from PortraitCraft; endpoints generated with ChatGPT Images 2.5; each pair screened by automation and a VLM |
| Linear-light relighting | Portrait lighting | Blend of source portrait and verified relit endpoint in linear-light RGB |

The corpus covers 65 photographic primitives and 98 variants. Progress-aware temporal sampling builds 39-frame clips from it. Endpoint conditioning is used only to build data. At inference the simulator sees only the starting portrait and the action text.

### Model and inference

Seven rank-16 LoRA adapters train on a frozen MiniMax H3 backbone. Each action becomes a 39-frame, 24 fps transition on A100 GPUs. GPT-6.1 Sol serves as both planner and two-stage selector. The selector first scans coarse frames, then refines the best local interval at no extra video-generation cost. Interval refinement is the key trick: it finds the balanced extent between two coarse samples.

### Results

The benchmark is AesReShot-Eval: 240 portraits, an open-ended track, and a targeted track with 308 prescribed actions (mean 2.57 per portrait).

| Measure | SimShoot | Best baseline |
|---|---|---|
| Targeted instruction completion (3-VLM mean) | 83.71% | FLUX 3 Klein 75.40% |
| Targeted PortraitAes-Structure gain | +10.16% | Nano Banana 2.1 +5.85% |
| Open-ended PortraitAes-Structure gain | +15.47% | Nano Banana 2.1 +14.65% |
| Open-ended Q-Align gain | +10.15% | FLUX 3 Klein +7.60% |

Crowd raters (12,000 pairwise votes) prefer SimShoot over the four open-weight and reshooting baselines at 54.9–60.8% win rate. They rate it level with the proprietary Nano Banana 2.1 at 49.7% [TENTATIVE: single source, author-run study].

### Ablations that matter

| Change | Effect |
|---|---|
| Drop the H3 action LoRAs | Background PSNR 27.08 → 24.02 dB; edit acceptance 82.3% → 59.4% |
| Replace the simulator with FLUX 3 Klein | Monotonic actions 92.9% → 16.7%; generation calls per portrait 3.29 → 18.88 |
| Freeze the plan after round 1 | Accepted edits 650 → 594; open-ended plans exhausted 0.0% → 30.0% |

The third row is the useful lesson. Closed-loop replanning, not better single-step editing, is what carries multi-action reshoots.

### Workspace relevance

This is a persona-portrait tool, but a narrow one. It adjusts pose, expression, gaze, camera, and light while it preserves identity, clothing, and scene. It does **not** do skin retouching or colour grading, by design. For a persona workflow, the interesting parts are the isolation guarantee, the frame-selection method for extent, and the closed-loop supervisor pattern. The 3.29 generation calls per portrait is the realistic cost figure for a single 39-frame rollout per action.

`[OPEN QUESTION 2026-12-03]` The authors state that code will be released. No repository URL is given in the paper text. Local adoption needs a check on the MiniMax H3 licence first; see @entities/models/minimax-h3-pose-transfer-lora.md for the territorial restriction that applies to that base model.
