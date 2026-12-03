---
title: Video try-on anything (OmniTryOn task)
type: concept
tags: [video-editing, virtual-try-on, persona, wardrobe, multi-object]
keywords: [Try-On Anything, OmniTryOn, TryAny-Bench, multi-garment VVT, mask-free try-on, STC-RoPE, wearable cache, persona wardrobe]
related:
  - sources/arxiv-2606-08514-omnitryon-video-try-on.md
  - entities/models/omnitryon.md
  - concepts/video-identity-inheritance.md
  - concepts/persona-consistency-methods.md
  - concepts/task-isolated-unified-video-editing.md
  - concepts/albedo-guided-instance-video-editing.md
  - entities/models/wan-2-2.md
  - sources/video-generation-survey-2026.md
  - sources/arxiv-2607-14807-tamf-vton-mask-free-virtual-try-on.md
  - entities/models/tamf-vton.md
  - sweeps/2026-07-17-daily.md
  - concepts/pixel-space-image-matting.md
  - sources/arxiv-2611-34929-pixelmatte-pixel-space-image-matting.md
  - concepts/amodal-intrinsic-layer-decomposition.md
  - sources/arxiv-2611-37846-intrinsiclayers-amodal-intrinsic-layers.md
maturity: draft
created: 2026-06-10
updated: 2026-12-03
---

## Relations

@sources/arxiv-2606-08514-omnitryon-video-try-on.md @entities/models/omnitryon.md @concepts/video-identity-inheritance.md @concepts/persona-consistency-methods.md

## Raw Concept

Ingest 2026-06-10 — extends single-garment VVT to **multi-object simultaneous try-on** in one video pass, mask-free.

## Narrative

**Inputs:** source person video + reference wearables (clothing, shoes, bag, optional face). **Output:** same motion/background, new appearance on all wearables at once.

### vs legacy VVT stack

| | Single-garment VVT (MagicTryOn class) | Try-On Anything |
|--|--------------------------------------|-----------------|
| Objects per pass | 1 garment | Many wearables + face |
| External priors | Masks, dense pose | None (STC-RoPE anchors) |
| Training pairs | Masked/destructive refs | Genuine paired videos |

### Persona ops use cases

- Refresh wardrobe on **existing performance clips** (dance, walk cycle) without re-shooting Wan I2V
- A/B outfit variants for monetized persona feeds from one master motion take
- Face swap + outfit in unified pass (TryAny-Bench includes identity changes)

Complements **static** try-on (IDM-VTON image) and **generative** customization (OmniCustom joint A/V) — this is **video-preserving** appearance transfer.

**2026-07-17:** @entities/models/tamf-vton.md — image-domain **mask-free** VTON (texture-aware). No code yet; watch for wardrobe stills / OmniTryOn adjacency.

**2026-11-29:** the mask stage of any try-on pipeline needs a clean alpha matte. PixelMatte (@concepts/pixel-space-image-matting.md) shows pixel-space diffusion gives sharper hair and garment edges than latent matting. It is image-only, so it updates the cutout stage, not the video try-on model.

## Snippets

> "Try-On Anything task, which aims to simultaneously transfer diverse wearable objects onto a person in a video in a single inference pass."

## Dead Ends

E-commerce pose prior — NSFW motion/clothing edge cases untested. GitHub typo `OminTryOn` in paper URL `[OPEN QUESTION 2026-06-10]`.
