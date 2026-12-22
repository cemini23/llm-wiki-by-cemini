---
title: "Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness (arXiv:2612.27210)"
type: source
related:
  - concepts/pixel-space-programmatic-image-editing.md
  - concepts/code-proxy-video-control.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Image to Code to Image: Bridging the Photorealism Gap with Coding Agent Harness |
| Authors | Jiacheng Cui, Xinyue Bi, Jiacheng Liu, Xiaohan Zhao, Zhiqiang Shen |
| Affiliation | Department of Machine Learning, Mohamed bin Zayed University of Artificial Intelligence |
| Type | Preprint, arXiv 2612.27210v1 [cs.CV] |
| arXiv | 2612.27210, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf` |
| URL | https://arxiv.org/abs/2612.27210 |
| Pages | 22 |
| Read status | read |

## Narrative

CEVR (Code as Executable Visual Representation) is an Image-to-Code-to-Image framework: a coding agent writes a Blender scene program, renders it, critiques the result, and revises the code. There is no generative model and no external asset in the loop. Every pixel comes from code.

### The claim

Code-drawn scenes are interpretable, editable, and verifiable, but not photorealistic. The authors argue that much of the photorealism gap is a **harness gap**, not an agent gap. They build a photographic agentic harness with three parts: a physical world (Blender scene tooling), a photographic camera (exposure, aerial haze, AgX tone curve), and a critical eye (VLM feedback loop that names three CG giveaways per turn). [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.1]

### Results

Across four frontier coding agents (astra-6.2, sol-6.2, Opus 5.5, Fable 5.2) and 12,790 real photographs from ten ImageNet-1K scene categories (100 captions; 512x512 output; six turns max):

- CEVR reduces KD-DINOv2 by 41-61% and CMMD by 4-17% versus a Canvas 2D harness. [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.1]
- With Fable 5.2, CEVR lowers KD by 61% vs Canvas 2D and 45% vs Raw Blender, and CMMD by 7% and 10%. [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.6]
- The harness matters more than the agent on KD: CEVR with any agent beats either baseline with any agent; the spread of KD across agents shrinks from 0.686 on Canvas 2D to 0.205 on CEVR. [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.6]
- A raw Blender renderer alone gives only 28-48% of CEVR's gain; most of the gain comes from the rest of the harness (world, camera, critical eye). The largest improvement is color (Color KD down 76-97%) and image variety (recall up). [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.6] [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.8]
- The realism gap remains wide: CEVR closes only 13-17% of the CMMD gap and 18-20% of the coverage gap to the real-photograph floor. [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.6]
- Cost is 3.3 to 8.9 times that of Canvas 2D per image. [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.8]

### Why it matters

This is the "code as the control surface" idea taken to pure rendering. It connects to pixel-space programmatic editing (code edits pixels, a diffusion model restores realism) and code-proxy video control (executable proxy + renderer). CEVR shows the renderer alone is not enough; the harness around it carries most of the gain.

### Limits

- Still far from real photographs in CLIP features and coverage.
- Expensive: 3.3-8.9x Canvas 2D cost per image.
- Comparisons use a specific Canvas 2D baseline from prior work; no diffusion/autoregressive generator is in the comparison.
- Author-only numbers. [TENTATIVE]

## Snippets

> "Despite its interpretability, editability, and verifiability, code-based image generation exhibits a substantial photorealism gap. We argue that much of this realism gap is a harness gap." [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.1]

> "Across four frontier coding agents and 12,790 real photographs from ten ImageNet-1K scene categories, CEVR reduces KD-DINOv2 by 41-61% and CMMD by 4-17% relative to a Canvas 2D harness." [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.1]

> "the range of KD across coding agents shrinks from 0.686 on Canvas 2D to 0.205 on CEVR" [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.6]

> "Realism in code thus depends not only on the agent but also on what it draws with, how its program becomes a photograph, and who looks critically at each rendered result." [Source: arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.pdf p.8]
