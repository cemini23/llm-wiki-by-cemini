---
title: SimShoot — closed-loop portrait reshooting on a video action simulator
type: entity
related:
  - sources/arxiv-2611-37825-simshoot-aesthetic-portrait-reshooting.md
  - concepts/aesthetic-portrait-reshooting.md
  - entities/models/minimax-h3-pose-transfer-lora.md
maturity: draft
updated: 2026-12-03
---

## Raw Concept

Entity from the 2026-12-03 ingest of arXiv:2611.37825. Named system, no repository link in the paper text.

Prompts this page: is this a usable portrait pipeline, and what does it cost to run?

## Narrative

### What it is

A closed-loop portrait reshooting system. Three parts: a VLM planner, a video-diffusion action simulator, and a VLM selector. The loop repeats until the planner stops or the selector rejects the last action.

### Build

| Item | Value |
|---|---|
| Base model | MiniMax H3, frozen |
| Adapters | Seven rank-16 LoRAs, alpha 16 |
| Clip shape | 39 frames at 24 fps |
| Planner and selector | GPT-6.1 Sol |
| Training data | BlenderSynth camera renders, RealSynth portrait pairs, linear-light relighting |
| Training corpus | 65 primitives, 98 variants |
| Inference hardware | NVIDIA A100 |

### Cost profile

3.29 video-generation calls per portrait in the full loop. Each call is one 39-frame rollout, so the cost is a video-generation call, not an image-generation call. That is the practical reason this is a research method and not a laptop tool today.

### Licence position

The base model is MiniMax H3. Its community licence excludes the United States, the European Union, the United Kingdom, and South Korea, and needs a manual waiver. The SimShoot LoRAs do not remove this restriction. See @entities/models/minimax-h3-pose-transfer-lora.md.

### Status

`[OPEN QUESTION 2026-12-03]` Code promised, not located at ingest. Phase-0 audit not run. No WIRE row; this page records a research method only.
