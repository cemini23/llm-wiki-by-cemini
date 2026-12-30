---
title: Code-proxy video control
type: concept
tags: [concept, video-generation, code, agentic-coding, control, camera-control]
keywords: [executable proxy, Three.js, symbolic bridge, constraint satisfaction, agent orchestration, verifiable control]
related:
  - sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md
  - concepts/pixel-space-programmatic-image-editing.md
  - sources/arxiv-2612-07890-codev-agentic-coding-video.md
  - entities/models/codev.md
  - concepts/camera-controlled-video-generation.md
  - concepts/knowledge-graph-structured-video-control.md
  - entities/models/code-plans-diffusion-renders.md
  - sources/arxiv-2612-13678-program2video-visual-programs-dsl.md
  - sources/arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.md
  - sources/eval-2026-12-22-url-14-doorlessai-explainer-video.md
  - concepts/pixel-programming-video-generation.md
maturity: draft
created: 2026-12-08
updated: 2026-12-30
---

## Raw Concept

The question this page answers: **can executable code carry video control better than text?** The evidence base is CodeV (arXiv:2612.07890), with adjacent work on code plans and knowledge-graph structure.

## Narrative

**The problem with text control.** A text prompt is implicit. You cannot run it, so you cannot check it. When several constraints stack (action plus camera plus scene state), the model drifts: wrong trajectory, wrong action order, broken continuity.

**The idea.** Insert a program between the prompt and the generator. The agent writes code, executes it, and produces a **proxy video** — clay-rendered, geometrically simple, but exact on layout, motion and camera. A diffusion renderer then adds realistic appearance. The proxy is a symbolic bridge: you can verify it before you spend render compute.

**What the code layer buys you.**
- **Verifiable constraints.** Trajectory, timing and shot transitions are deterministic in code. A checker can reject a scene that breaks them.
- **Separated schedules.** Actor motion and camera motion run on the same clock but as independent schedules. That decoupling is hard to express in prose.
- **Tool routing.** Hard motions (backflips, martial arts) go to a text-to-motion model; easy and medium motions stay in code.
- **State that persists.** Object state carries across shots and viewpoints because the program holds it.

**What it costs.** A full agent stack (parse, direct, choreograph, code, verify) plus a renderer fine-tuned across proxy granularities. That is heavier than a single diffusion call. The renderer must also avoid copying proxy appearance, which cross-granularity training addresses.

**Relation to neighbours.** Knowledge-graph control (KGEdit) injects structure through the prompt and is training-free. Code-proxy control injects structure through an executable artifact and needs a trained renderer. The first is cheaper; the second is more exact on motion and camera. Code-plans-to-diffusion work is the same instinct applied to world models.

**The 2026-12 extension — Program2Video.** Program2Video (arXiv:2612.13678) narrows the artifact from general code to a compiler-backed DSL. A short program declares entities, camera, time and physics; a compiler resolves one world-time schedule and rasterizes a control video; a LoRA-tuned DiT follows that video. The difference from CodeV is the source of supervision: CodeV uses an agent that writes and runs Three.js, while Program2Video learns from motion-graphics templates with exact geometry and timing. Both share the core claim: author structure in an artifact you can preview and revise, then let the generator supply appearance.

**Open question.** Does the proxy-renderer generalize past clay proxies to real footage, meshes and sketches? CodeV shows low/mid/high-poly coverage; other proxy types are untested here. `[OPEN QUESTION 2026-12-08]`

## Snippets

> "Code provides a structured, verifiable representation for enforcing deterministic rules, such as timing, subject motion, camera trajectories, and shot transitions, while tracking explicit scene states across time and viewpoints." [Source: @sources/arxiv-2612-07890-codev-agentic-coding-video.md §1]

## Dead Ends

- Using code alone to make pixels. CodeV still relies on a diffusion renderer for appearance; the code gives structure only.
- Reading the proxy as the output. The proxy is a control artifact, not the deliverable.
