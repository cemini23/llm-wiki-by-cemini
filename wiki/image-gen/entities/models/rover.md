---
title: Rover — NVIDIA interaction-preserving video reshooting system
type: entity
related:
  - sources/arxiv-2612-04354-rover-interaction-preserving-video-reshooting.md
  - concepts/interaction-preserving-video-reshooting.md
  - concepts/camera-controlled-video-generation.md
  - entities/models/wan-2-2.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

Entity from the 2026-12-06 ingest of arXiv:2612.04354. Named NVIDIA research system, project page public, no code stated.

Prompts this page: what does it cost to run, and can it re-angle a persona clip without regenerating identity?

## Narrative

### What it is

A video reshooting model. Input: a source video plus a target camera trajectory. Output: new views that keep the observed hand–object or robot–object interaction.

### Build

| Item | Value |
|------|-------|
| Base model | Wan2.1-I2V-14B, fine-tuned |
| Frozen parts | VAE, cross-attention, feed-forward layers |
| Trained parts | Self-attention and conditioning modules |
| Extra conditions | Unwarped source, target-view warp, Plücker rays, coordinate maps |
| Output shape | 49 frames at 832 × 480 |
| Inference | 50 sampling steps, empty text prompt |
| Training data | ObjAlive 13.5K generated clips plus multi-view and real single-view video |

### Cost profile

A 14B backbone with 50 steps puts this above a consumer card. One call produces a 49-frame clip, so the unit of cost is a short video generation, not an image.

### Quality signals

71.6% of interaction-fidelity votes on human–object video and 63.6% on robotics, in a blinded four-way study. Best source–output consistency (MEt3R) in both domains. Hand pose error 6.16 mm, down from 6.70 mm.

### Status

`[OPEN QUESTION 2026-12-06]` No code or weight release stated. Phase-0 audit not run. No WIRE row; this page records a research system.

### Licence

Inherits the Wan2.1-I2V-14B base licence. See @entities/models/wan-2-2.md for the base-model position.
