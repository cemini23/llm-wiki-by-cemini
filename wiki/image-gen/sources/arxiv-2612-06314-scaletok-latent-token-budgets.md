---
title: "ScaleTok — how latent token budgets should scale (arXiv:2612.06314)"
type: source
tags: [paper, tokenizer, vae, latent-diffusion, dit, efficiency, resolution]
keywords: [ScaleTok, latent token budget, square-root allocation, CAPE, continuous tokenizer, DiT FLOPs, register tokens, ImageNet]
related:
  - concepts/latent-token-budget-allocation.md
  - entities/models/scaletok.md
  - concepts/vae-latent-space-downstream-diffusion.md
  - concepts/holistic-visual-tokenizer-umm.md
  - concepts/streaming-vae-causal-window-attention.md
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ScaleTok: How Should Latent Token Budgets Scale for Diffusion Transformers? |
| Authors | Yusuf Dalva, Arpit Bansal, Ashwini Pokle, Peyman Milanfar, Mauricio Delbracio |
| Affiliation | Google; Virginia Tech (work done during a Google internship) |
| Type | arXiv:2612.06314v1 [cs.CV], 3 Dec 2026, 26 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.06314-scaletok-how-should-latent-token-budgets-scale-f.pdf` |
| URL | https://arxiv.org/abs/2612.06314 · https://scaletok.github.io |
| Retrieved | 2026-12-06 |
| Read status | read (abstract, intro, results, conclusion) |

## Narrative

**Problem.** A standard patch tokenizer gives one token per patch. Token count then grows linearly with image area. DiT self-attention cost grows quadratically with token count, so the token budget inherited by the generator sets both training and inference cost. Multi-resolution training makes the question sharper: how fast should the token budget grow with area?

**Method.** ScaleTok is a continuous visual tokenizer that decouples latent sequence length from the patch grid. Learned latent tokens attend to the 2D patch grid and form a compact 1D representation. **Continuous Aspect-Aware Positional Embeddings (CAPE)** crop a shared master coordinate grid to each aspect ratio before resizing to the patch grid. That keeps coordinate scale consistent across wide and tall images. One tokenizer trains jointly across four ImageNet-1K geometries per configuration, on a ViT-B/16 backbone. [Source: arxiv-2612.06314 p.1]

**Three allocation rules.**

| Rule | Token count vs area |
|------|--------------------|
| Fixed | Constant |
| Square-root | Grows with √area |
| Linear | Grows with area (patch-tokenizer behaviour) |

**Result.** At 512 × 512 with 256 text-token positions, square-root allocation approaches linear reconstruction fidelity with **half the visual tokens**. Under a common DiT-XL backbone, generation quality is comparable, with gFID **1.73 against 1.84**, at roughly half the estimated cost per denoising step. The paper reports **−53% DiT FLOPs** at that setting. [Source: arxiv-2612.06314 p.1–2]

**Text slots act as registers.** The authors hold the class name fixed and vary the number of padded text positions. Extra positions improve reconstruction FID under fixed and square-root allocation at larger image sizes, but worsen it under linear allocation. The interpretation is a register-like role when the visual budget is constrained. [Source: arxiv-2612.06314 p.1–2]

**Limits.** The study is class-conditional ImageNet only. It has no text-to-image and no video result. The backbone is ViT-B/16 and the downstream check is DiT-XL, so the finding is a scaling principle, not a production checkpoint. The paper states no code repository; the project page is public. `[TENTATIVE]` for transfer to a 12B–20B text-to-image or video DiT.

### Workspace relevance

This bears on the open token-budget question at @concepts/streaming-vae-causal-window-attention.md and @concepts/vae-latent-space-downstream-diffusion.md, but only at the concept level. The concrete claim — square-root budget growth keeps quality at half the tokens and half the attention cost — is the kind of answer a video VAE or tokenizer redesign could use. It is not a drop-in for Wan or HunyuanVideo, which use fixed spatial-temporal compression. See @concepts/latent-token-budget-allocation.md and @entities/models/scaletok.md.

## Snippets

> "The visual token count grows linearly with image area, while the cost of computing self-attention scores in a diffusion transformer (DiT) grows quadratically with token count." [Source: arxiv-2612.06314 p.1]

> "We show that the visual budget can grow with the square root of image area while retaining both reconstruction fidelity and generation quality." [Source: arxiv-2612.06314 p.1]
