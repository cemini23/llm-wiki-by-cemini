---
title: "On the Transmission of Image Quality Cues in Vision Encoders (arXiv 2612.39597)"
type: source
related:
  - concepts/vision-encoder-quality-cue-transmission.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | On the Transmission of Image Quality Cues in Vision Encoders |
| Authors | Jiangcan Jia, Zihan Gu, Anran Ding, Lulu Zhao, Hua Zhang, Haichuan Song |
| Affiliation | East China Normal University; Institute of Information Engineering, CAS; UCAS; Kling AI; Alibaba Group |
| Type | Preprint, arXiv 2612.39597v1 [cs.CV] |
| arXiv | 2612.39597, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf` |
| URL | https://arxiv.org/abs/2612.39597 |
| Pages | 23 |
| Read status | read |

## Narrative

No-reference image quality assessment (IQA) needs localized perceptual cues that recognition encoders discard. This paper studies how intermediate quality representations reach a pretrained encoder's output and how quality fine-tuning changes that transmission. It uses counterfactual weight transplants between frozen CLIP and its quality-adapted version RALI. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.1]

### Transfer reversal

There are 21 contiguous four-block updates. Each update raises mean external SRCC when inserted into frozen CLIP, and also raises it when removed from intact RALI. The marginal transfer effect of a local update flips sign with the surrounding adapted weights. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.1]

A KonIQ-fitted linear ridge readout on the block-18 class token of frozen CLIP ViT-L/14-336 reaches 0.754 mean external SRCC, within 0.001 of RALI's released scorer (0.755). The same readout at CLIP's final embedding drops to 0.702. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.1] Routing the block-18 CLS token straight to CLIP's output head collapses CIFAR-100 zero-shot accuracy from 77.24% to 2.18%. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.2]

### Residual protection

The authors hold a KonIQ-fitted eight-dimensional quality subspace fixed across later blocks with an orthogonal projection. The rest of the representation keeps changing. Across four frozen configurations (CLIP, DINOv2, SigLIP), this raises mean external SRCC. On CLIP-336, block-14 protection reaches 0.744 external SRCC and 75.85% zero-shot accuracy; the seven-dataset mean SRCC is 0.770, within 0.009 of published RALI. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.2] [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.8]

### Multimodal scorers

On Qwen2.5-VL-7B at a matched 15M visual+merger budget, LoRA raises external PLCC/SRCC to 0.748/0.724. A spatial relay reaches 0.758/0.735 (+0.0112 SRCC over LoRA, 95% CI 0.0065–0.0156); a token relay reaches 0.751/0.726. Over seven datasets, token relay averages 0.757 SRCC and spatial relay 0.765. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.7] [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.8]

### Why it matters

This is a mechanistic study of whether quality signals survive to the readout of a recognition encoder. It gives an interpretable fix: protect a small quality subspace instead of fine-tuning the full vision tower, which keeps recognition accuracy. [TENTATIVE — author-reported evaluations]

### Limits

- The interventions prioritize clean mechanistic realization over engineering optimization: one source-selected reference block, a fixed rank-eight subspace, a closed-form gain rule, and a linear ridge readout. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.8]
- The multimodal experiments use a single backbone (Qwen2.5-VL-7B) trained only on KonIQ-10k. [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.9]

## Snippets

> "A KonIQ-fitted linear ridge readout on the block-18 class token (CLS) of frozen CLIP ViT-L/14-336 reaches 0.754 mean external SRCC, within 0.001 of RALI's released scorer (0.755), whereas an identical readout at CLIP's final embedding drops to 0.702." [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.1]

> "routing the block-18 CLS token straight to CLIP's output head collapses CIFAR-100 zero-shot accuracy from 77.24% to 2.18%." [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.2]

> "The largest gains over LoRA at epoch three occur on different datasets." [Source: arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.pdf p.7]
