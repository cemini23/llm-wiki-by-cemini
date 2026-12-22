---
title: "Multi-Part Sewing Pattern Generation from Garment Images for Practical Garment Fabrication (arXiv:2612.24894)"
type: source
related:
  - concepts/sewing-pattern-generation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Multi-Part Sewing Pattern Generation from Garment Images for Practical Garment Fabrication |
| Authors | Hikaru Suzuki, Takuya Igaue, Sarthak Pathak, Kazunori Umeda |
| Affiliation | Chuo University; Shibaura Institute of Technology |
| Type | Preprint, arXiv 2612.24894v1 [cs.CV] |
| arXiv | 2612.24894, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf` |
| URL | https://arxiv.org/abs/2612.24894 |
| Pages | 23 |
| Read status | read |

## Narrative

The paper generates sewing pattern pieces from a single garment photograph plus a text caption naming the target piece. It targets practical garment fabrication: pieces can be converted to full scale, printed, and sewn.

### Method

- Learns a latent space specialized for sewing-pattern geometry using a VAE trained only on pattern images.
- A pretrained Stable Diffusion model extracts garment-image features; the features map into the pattern latent space to generate the specified piece.
- A data-augmentation pipeline diversifies garment colours/patterns, wearer appearance, and backgrounds while preserving garment-shape to pattern correspondence.
- A scale predictor estimates a per-piece restoration factor. A single user waist circumference (or a default 80 cm) sets full scale; panel lengths are then matched.
- Dataset: 3,451 garments from GarmentCodeData, 5,612 ground-truth pattern images, 18 part-name captions, 28,060 augmented samples; split 8:1:1 by garment. [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.8]

### Results

On real photographs, the model trained on the augmented dataset beats one trained on GarmentCodeData only: IoU 0.663 vs 0.609, DINOv2 similarity 0.415 vs 0.322, LPIPS 0.407 vs 0.479, SSIM 0.739 vs 0.657. [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.9]

On ten garment photographs, mean part IoU is comparable (0.58 vs 0.53 for SewFormer and 0.60 for ChatGarment), but part-count error is far lower (0.10 vs 2.80 and 3.20) and edge-count accuracy much higher (0.69 vs 0.39 and 0.53). [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.9]

Full-scale patterns for a pencil skirt and a pair of pants were printed, cut, and sewn into wearable garments.

### Why it matters

This is a domain application of a Stable Diffusion feature extractor plus a small pattern VAE: image-to-structured-output with exact counts and edges. It is peripheral to mainstream image generation, but it is the only sewing-pattern paper in the wiki.

### Limits

- Quantitative evaluation uses 10 garments photographed by the authors; fabrication test is 1 skirt and 1 pair of pants.
- Edge counts by a single evaluator; no inter-rater agreement.
- Panels are generated independently; seam-length consistency is not guaranteed, and manual adjustments were needed.
- The method needs the user to name each target piece and estimates shape from a single front view.
- Author-only numbers. [TENTATIVE]

## Snippets

> "In this study, we propose a method for generating multiple types of sewing pattern components that can be used for actual garment fabrication from a single garment image and a part name caption specifying the generation target." [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.1]

> "The proposed method achieved shape agreement with the ground-truth patterns comparable to that of the other methods evaluated and outperformed them in reproducing the numbers of pattern pieces and contour edges." [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.14]

> "Even at the same waist measurement, however, the generated and ground-truth patterns differed in panel length." [Source: arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.pdf p.14]
