---
title: Pixel programming for video generation (PixelWorld)
type: concept
related:
  - sources/arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.md
  - concepts/pixel-space-programmatic-image-editing.md
  - concepts/code-proxy-video-control.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: can a general-purpose LLM simulate physics by writing Python that outputs RGB pixels directly, with no diffusion model, 3D renderer, or physics engine? The evidence base is PixelWorld (CUHK; ByteDance; Westlake University; NVIDIA, arXiv:2612.47147) — @sources/arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.md.

## Narrative

**The idea.** An LLM writes and executes Python code that computes scene dynamics and writes raw RGB frames. The paper calls this "pixel programming". It removes the 3D engine step of hybrid pipelines (LLM writes Blender scene, diffusion renders frames) and avoids diffusion drift on prescribed motion. [Source: arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.pdf p.1]

**Evidence.** With GPT-6.3-Astra, PixelWorld tops all four physical video benchmarks: Physics-IQ 60.46 (MiniMax H3 39.79), World Models' Last Exam 73.54 (MiniMax H3 54.89), PhyGenBench 0.833 (ties Gemini Hydrogen; MiniMax H3 0.610), and PCVE 0.788 (Seedance 2.5 −0.087). On embodied video it reaches RBench 0.439, RoboJudge 4.110, and WorldArena2 69.92. On physical image tasks it reaches OmniPhys 0.526 and PhyEditBench 8.25. Controlled tests with GPT-6.2-Sol beat Blender and Blender-guided diffusion. [Source: arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.pdf p.5]

**Cost and modality.** Per-video cost can be lower than commercial video APIs. The model still beats video diffusion baselines without visual tokens. Results scale with general LLM capabilities (multimodal reasoning, scientific reasoning, agentic coding). [Source: arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.pdf p.13]

**Limits.** High-frequency natural textures need substantial procedural rendering code. Single-frame parameter ambiguity bounds forward prediction. Moving cameras, large disocclusions, and execution latency are open challenges. Post-draft revision adds 10%–112% cost for little aggregate gain. [Source: arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.pdf p.13]

**Relation to the wiki.** This differs from code-proxy control (`@concepts/code-proxy-video-control.md`), where a diffusion model still renders appearance, and from pixel-space programmatic editing, where code edits a decoded latent. Here the program produces the final frames.

## Snippets

> "an LLM writes and executes Python code to compute scene dynamics and output raw RGB frames directly, without external physics engines, 3D renderers, or diffusion models." [Source: arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.pdf p.1]

> "Single-frame parameter ambiguity also bounds forward prediction, while moving cameras, large disocclusions, and execution latency remain open challenges." [Source: arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.pdf p.13]
