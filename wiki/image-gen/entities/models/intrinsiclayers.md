---
title: IntrinsicLayers — amodal layering plus intrinsic decomposition, with IntrinsicInsert
type: entity
related:
  - sources/arxiv-2611-37846-intrinsiclayers-amodal-intrinsic-layers.md
  - concepts/amodal-intrinsic-layer-decomposition.md
  - concepts/albedo-guided-instance-video-editing.md
maturity: draft
updated: 2026-12-03
---

## Raw Concept

Entity from the 2026-12-03 ingest of arXiv:2611.37846. Two named models and one named dataset.

Prompts this page: can the wiki use this for persona asset extraction, and what does it cost?

## Narrative

### Ships as three artefacts

| Name | Kind | Role |
|---|---|---|
| IntrinsicPairs | Dataset | Blender-rendered object-present/absent pairs with amodal foreground and intrinsic maps; 300-sample test split |
| IntrinsicLayers | Model | Joint denoiser for background, amodal foreground, and albedo, normal, metalness, roughness, transmission, emission |
| IntrinsicInsert | Model | Companion inserter; frozen during training, used at inference for cross-scene placement |

### Build

| Item | Value |
|---|---|
| Base model | Qwen-Image-2.1, rank-64 LoRA |
| Resolution | 1024 × 1024 |
| Training | 20k steps: 15k decomposition, then 5k insertion-response |
| Inference | 40-step Euler |
| Authors | Beihang University, MT Lab (Meitu Inc.) |

### Cost profile

A 20B-class diffusion backbone at 40 steps per image, on top of a second model for insertion. This is a workstation or server tool. It does not fit a consumer-GPU persona pipeline today.

### Licence position

The base is Qwen-Image-2.1, so the deployment inherits that model's licence terms and its safety filters. The paper states no licence for the released code or data.

### Status

`[OPEN QUESTION 2026-12-03]` A project page exists at cr-1201.github.io/IntrinsicLayers/. Code and dataset release are not confirmed. Phase-0 audit not run. No WIRE row.
