---
title: Sewing pattern generation from garment images
type: concept
related:
  - sources/arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: can a single garment photograph become a full-scale sewing pattern that a person can print, cut, and sew? The evidence base is Suzuki et al. (Chuo University; Shibaura Institute of Technology), arXiv:2612.24894 — @sources/arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.md.

## Narrative

**The task.** A user supplies one garment image and a part-name caption (for example "left front torso"). The model returns the binary sewing-pattern mask for that piece. The pipeline then estimates a scale factor per piece and uses one user waist circumference to bring all pieces to full scale. [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.1]

**The method.** A small VAE is trained only on sewing-pattern images to build a pattern-geometry latent space. A pretrained Stable Diffusion model extracts garment-image features; a projector maps them into that latent space, conditioned on the part name. A separate data augmentation step diversifies garment colour/pattern, wearer appearance, and background while keeping the garment-shape to pattern correspondence. [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.2]

**Why it matters for generation.** It is image-to-structured-output: the output is a clean binary contour mask, not a photorealistic image. The paper shows the augmentation improves real-photo agreement: IoU 0.663 vs 0.609, DINOv2 similarity 0.415 vs 0.322, SSIM 0.739 vs 0.657 over the GarmentCodeData-only baseline. [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.9]

**Counts and edges.** Compared with SewFormer and ChatGarment on ten photographs, the proposed method has comparable mean part IoU (0.58 vs 0.53 and 0.60) but much lower part-count error (0.10 vs 2.80 and 3.20) and higher edge-count accuracy (0.69 vs 0.39 and 0.53). [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.9]

**What remains open.** Pieces are generated independently; seam lengths do not always match, and manual adjustment was needed. One skirt and one pair of pants were actually sewn. [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.14] [OPEN QUESTION 2026-12-22] Does the single-view pattern estimate hold for more garment classes and unseen garments?

## Snippets

> "The proposed method achieved shape agreement with the ground-truth patterns comparable to that of the other methods evaluated and outperformed them in reproducing the numbers of pattern pieces and contour edges." [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.14]
