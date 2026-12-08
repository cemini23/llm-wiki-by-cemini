---
title: CodeV — Tencent agentic-coding video generation system
type: entity
tags: [entity, model, video-generation, agentic-coding, code-proxy, tencent]
keywords: [CodeV, CodeV-Renderer, CodeVid-Bench, Three.js, MiniMax-H3, hierarchical agents]
related:
  - sources/arxiv-2612-07890-codev-agentic-coding-video.md
  - concepts/code-proxy-video-control.md
  - concepts/camera-controlled-video-generation.md
  - entities/models/code-plans-diffusion-renders.md
maturity: draft
created: 2026-12-08
updated: 2026-12-08
phase0_verdict: WATCH
wire_status: not_wired
---

## Raw Concept

Entity from the 2026-12-08 ingest of arXiv:2612.07890. Tencent Online Video BU research system with a public project page. The paper states no public weights or code at ingest.

Prompts this page: does code as a control layer beat text for multi-constraint video, and can the proxy renderer be reused on its own?

## Narrative

**CodeV** generates video in two stages. First, an agent writes a **Three.js** program from text plus reference images, runs it, and gets a clay-photoreal proxy video with camera and trajectory metadata. Second, a diffusion renderer (**CodeV-Renderer**, fine-tuned from **MiniMax-H3**) turns the proxy into a realistic video.

Two agent designs carry the load. **Hierarchical orchestration** splits work across a Parser, Director, Choreographer and Coder. **Constraint-aware adaptive refinement** executes the scene, checks it against the constraints, and routes corrections back.

**CodeVid-Bench** is the paper's own benchmark: 60 requests, 5 to 18 s, five constraint families composed together.

Reported CodeVid-Bench results: action accuracy 0.870, camera accuracy 0.891, overall 0.791. That beats Seedance 2.5 (0.778 overall) and MiniMax-H3 (0.733 overall) in the paper's tables.

**Status.** WATCH. No weights or code stated. The method is the value here, not a checkpoint.
