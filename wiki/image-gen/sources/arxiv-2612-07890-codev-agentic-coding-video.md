---
title: "CodeV — video generation via agentic coding (arXiv 2612.07890)"
type: source
tags: [source, arxiv, video-generation, agentic-coding, code-proxy, camera-control, tencent]
keywords: [CodeV, CodeVid-Bench, Three.js proxy, hierarchical agent orchestration, proxy renderer, MiniMax-H3, constraint satisfaction]
related:
  - entities/models/codev.md
  - concepts/code-proxy-video-control.md
  - concepts/camera-controlled-video-generation.md
  - concepts/knowledge-graph-structured-video-control.md
maturity: draft
read_status: read
created: 2026-12-08
updated: 2026-12-08
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.07890-codev-taming-video-generation-via-agentic-coding.pdf
verdict: WATCH — strong method; no weights or code stated at ingest
---

## Raw Concept

| Field | Value |
|-------|-------|
| **arXiv** | [2612.07890](https://arxiv.org/abs/2612.07890) |
| **Title** | CodeV: Taming Video Generation via Agentic Coding |
| **Authors** | Longbin Ji, Wenxue Li, Kaifei Wang, Yujia Zhang, Jiaqi Xu, Songlian Li, Xiaodi Li, Le Wang, Quande Liu, Xi Chen (Tencent, Online Video BU) |
| **Project** | https://codev-project.github.io/ |
| **Pages** | 20 |
| **Retrieved** | 2026-12-08 |

## Narrative

**Thesis.** Complex video prompts fail because text is an implicit, unverifiable control. Code is explicit and verifiable. CodeV puts an **executable code proxy** between the prompt and the video model. The code is written by an agent, run to make a clay-rendered proxy video, and then passed to a diffusion renderer that adds photorealism.

**Pipeline.**
1. **Proxy generation via agentic coding.** A coding agent turns text plus reference images into a **Three.js** program. Execution yields a proxy video plus metadata: subject trajectories, camera states, shot timing.
2. **Hierarchical agent orchestration.** Four roles: a **Parser** reads references, a **Director** builds a shot-by-shot storyboard, a **Choreographer** classifies actions as easy/medium/hard and routes tools, and a **Coder** writes the program. Hard actions (martial arts, backflips) route to a text-to-motion model; the rest use code-driven motion. Easy-only scenes use rigid blockout bodies; any medium/hard action switches to articulated bodies.
3. **Constraint-aware adaptive refinement.** The agent executes the scene, checks it against the original constraints, finds violations, and routes corrections back to the right agent or tool.
4. **Generalized proxy rendering.** The CodeV-Renderer is built on **MiniMax-H3** and fine-tuned on a 1:1 mix of text-to-video and reference-to-video data. The reference subset is 50% proxy-conditioned samples across low/mid/high-poly, 30% camera-motion references, 20% multi-reference samples.

**Benchmark.** The paper introduces **CodeVid-Bench**: 60 densely constrained requests, 5 to 18 s, spanning five constraint families (subject and identity; scene/object/world state; motion and action; camera and cinematography; temporal and narrative). Each request composes several constraint families at once.

**Reported results (CodeVid-Bench, Table 1).** CodeV action accuracy 0.870 and camera accuracy 0.891, against Seedance 2.5 at 0.819 and 0.847 and MiniMax-H3 at 0.799 and 0.813. Overall score 0.791 against 0.778 (Seedance) and 0.733 (MiniMax-H3). On the public VGIF-Bench (Table 2), CodeV action accuracy 0.899, camera 1.000, overall 0.836.

**Design point.** The renderer must accept proxies of different geometric detail. Training across low-, mid- and high-poly proxies stops the model from copying proxy appearance and forces it to read structure only.

**Status.** Preprint, Tencent. The paper states no public weights or code at ingest. Treat as a method to watch, not a stack to wire. `[NEEDS VERIFICATION 2026-12-08]`

## Snippets

> "CodeV leverages executable code as a verifiable symbolic bridge to explicitly decompose intricate instructions, enforce deterministic motion rules, and maintain persistent scene states, while delegating realistic appearance rendering to video diffusion models." [Source: arxiv:2612.07890 abstract]

> "Hard actions (e.g., martial arts and backflips) are routed to a specialized text-to-motion model … while the remaining actions are implemented through code-driven motion." [Source: arxiv:2612.07890 §3.2.1]

## Dead Ends

- Expecting text prompts to fix trajectory drift. The paper's premise is that text cannot carry deterministic motion; only the code proxy can.
- Assuming the proxy renderer copies appearance. Cross-granularity training exists to prevent exactly that.
