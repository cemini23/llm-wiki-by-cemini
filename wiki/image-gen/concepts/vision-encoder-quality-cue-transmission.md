---
title: Vision-encoder quality cue transmission
type: concept
related:
  - sources/arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.md
  - concepts/metric-validity-vs-human-judgement.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: when a recognition encoder like CLIP is adapted for no-reference image quality assessment (IQA), do the perceptual quality cues reach the output, and how does fine-tuning change that transfer? The evidence base is Jia et al. (arXiv:2612.39597) — @sources/arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.md.

## Narrative

**The problem.** No-reference IQA depends on localized perceptual cues (for example, blur in a wing or background). Semantic pretraining rewards invariance to such degradations, so the cues exist in intermediate features but can fade before the output. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.1]

**Key evidence.**
- A ridge readout on the block-18 class token of frozen CLIP ViT-L/14-336 reaches 0.754 mean external SRCC, within 0.001 of the quality-adapted RALI scorer (0.755). The same readout at the final embedding falls to 0.702.
- Inserting each of 21 four-block adapted updates into frozen CLIP raises external SRCC; removing it from RALI also raises external SRCC. The sign of a local update flips with the surrounding weights.
- Routing the block-18 token straight to the output head collapses CIFAR-100 zero-shot accuracy from 77.24% to 2.18%. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.2]

**Residual protection.** The authors project each downstream residual update orthogonal to a KonIQ-fitted eight-dimensional quality subspace. On CLIP-336, block-14 protection reaches 0.744 external SRCC and 75.85% zero-shot accuracy, within 0.009 of RALI on the seven-dataset mean SRCC. On Qwen2.5-VL, spatial and token relays compare with matched-budget LoRA; the spatial relay reaches 0.758/0.735 external PLCC/SRCC vs 0.748/0.724 for LoRA. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.7]

**Why it matters.** The page links quality measurement to encoder adaptation. Protecting a small subspace preserves recognition while improving quality ranking; it also shows that metric improvements can trade off against per-domain sensitivity. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.9]

## Snippets

> "routing the block-18 CLS token straight to CLIP's output head collapses CIFAR-100 zero-shot accuracy from 77.24% to 2.18%." [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.2]

> "The largest gains over LoRA at epoch three occur on different datasets." [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.7]
