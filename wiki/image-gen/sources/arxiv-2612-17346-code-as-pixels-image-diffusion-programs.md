---
title: "Code as Pixels — language-model programs for image diffusion (arXiv:2612.17346)"
type: source
related:
  - concepts/pixel-space-programmatic-image-editing.md
  - concepts/code-proxy-video-control.md
  - concepts/sparse-edit-map-local-generation.md
  - concepts/test-time-scaling-visual-generation.md
  - concepts/causal-multi-turn-image-editing.md
read_status: read
maturity: draft
updated: 2026-12-13
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Code as Pixels: Language Model Programs for Better Image Diffusion |
| **Authors** | Hongyang Du, Yunfei Xie, Cheng Wan, Xiaoyan Cong, Shihang Gui, Shitian Zhao, Vitor Guizilini, Chen Wei, Junjie Ye, Yue Wang (USC; Brown; Rice; Cornell; TRI) |
| **Type** | arXiv:2612.17346v1 [cs.CV], 10 Dec 2026 (preprint) |
| **Location** | `research to be indexed/image-gen/arxiv-2612.17346-code-as-pixels-language-model-programs-for-bette.pdf` |
| **URL** | https://arxiv.org/abs/2612.17346 |
| **Retrieved** | 2026-12-13 |
| **Read status** | read (abstract + introduction) |

## Narrative

Code as Pixels (CaP) is a training-free framework that puts an executable Python program between the prompt and a frozen diffusion model.

The loop:

1. At an intermediate denoising step, decode the one-step clean latent estimate into pixels.
2. A coding agent inspects those pixels and writes a Python edit. The edit can set glyphs, counts, coordinates or a mask.
3. Re-encode the result and denoise **only the modified region**. Pixels outside the mask keep their identity.

The generator stays frozen. The code supplies exact control; the diffusion model supplies realistic appearance. The authors state that text prompts cannot specify exact glyphs, counts or spatial coordinates, and that latent-space editing entangles local changes with global drift.

Reported results: open-source state of the art on six of seven text-to-image benchmarks, above Qwen-Image and Nano-Banana-Pro overall. Within three refinement rounds, frozen T2I models perform single-turn and drift-free multi-turn editing without fine-tuning, above Nano-Banana-2 and GPT-Image-2. The paper claims first place on GEditBench v2 and state of the art on 14 benchmarks. `[TENTATIVE]` Author-reported.

Backbones named in the figures: Qwen-Image, LongCat-Image, FLUX.1-dev and MiniMax-H3-Image.

### Why it matters here

This is generation and editing, not reconstruction. It is the image analogue of code-proxy video control: author structure in an artifact you can run and check, then let the generator render. The difference is that CaP needs no trained renderer and no fine-tuning. It also gives a controlled answer to multi-turn drift: unmasked pixels never change.

## Snippets

> "At an intermediate step, we decode the one-step clean latent estimate for a coding agent to inspect and edit pixels, then re-encode and denoise only the modified region." [Source: arxiv-2612.17346-code-as-pixels-language-model-programs-for-bette.pdf p.1]

> "Code as Pixels thus pairs deterministic code for precise control with diffusion for realistic generation and editing." [Source: arxiv-2612.17346-code-as-pixels-language-model-programs-for-bette.pdf p.1]

## Dead Ends

The method needs a capable coding agent at each refinement round. Cost and latency per image are not stated in the pages read. Not verified against a local run.
