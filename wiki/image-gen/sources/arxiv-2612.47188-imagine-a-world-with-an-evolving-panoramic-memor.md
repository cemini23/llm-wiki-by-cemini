---
title: "Imagine a World with an Evolving Panoramic Memory (arXiv 2612.47188)"
type: source
related:
  - concepts/panoramic-gaussian-video-world-models.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Imagine a World with an Evolving Panoramic Memory |
| Authors | Sibo Wu, Binbin Huang, Shenhan Qian, Huachen Gao, Anpei Chen |
| Affiliation | Westlake University; The University of Hong Kong; Technical University of Munich |
| Type | Preprint, arXiv 2612.47188v1 [cs.CV] |
| arXiv | 2612.47188, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf` |
| URL | https://arxiv.org/abs/2612.47188 |
| Pages | 20 |
| Read status | read |

## Narrative

GenFusion360 generates and revises explorable 3D scenes through an evolving panoramic memory. The memory is a compact set of posed panoramas at distinct camera centers. Each panorama covers all viewing directions; different centers add parallax and complementary visibility. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.1] [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.2]

### Method

Given unposed photographs, a feed-forward reconstruction model rebuilds an initial scene. Rendered views then guide a diffusion model to jointly generate panoramas. In later rounds the diffusion model reads retained panoramas and jointly predicts replacements at selected cameras and new panoramas at added cameras. New photographs, captured or edited, guide revisions. The same reconstruction model converts the panoramic memory into an explorable 3D Gaussian scene in one feed-forward pass. Both models handle perspective, panoramic, and mixed view sets. The diffusion model adapts Wan2.1-I2V-14B with rank-128 LoRA (480x960, up to 20 frames, 50 Euler steps). [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.2] [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.7]

### Key numbers

- On ScanNet++ (50 scenes) and Replica (8 scenes) with 3, 6, and 9 input views: highest PSNR in all six settings and highest SSIM in five. PSNR gains over the strongest baseline are 2.4, 2.4, and 1.6 dB on ScanNet++, and 3.5, 2.1, and 1.0 dB on Replica. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.7]
- Coverage: highest aligned F-score and recall in all six settings; with three inputs, recall exceeds the strongest baseline by 10.2 percentage points on ScanNet++ and 11.6 on Replica. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.7]
- Compact context: on HABI-12K, six panoramas match 32 perspective images (21.52 vs 21.48 dB) using 37.5% of the input tokens; eight panoramas reach 21.95 dB with half the token budget. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.7]
- Memory update: on 10 HABI-12K scenes, WS-PSNR rises from 14.29 to 18.53 dB, SSIM from 0.5507 to 0.6646, and LPIPS falls from 0.4693 to 0.3101. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.8]
- Geometry: increasing inputs from 2 to 8 panoramas reduces accuracy error from 0.167 to 0.138 and completeness error from 0.208 to 0.144. Two-panorama view synthesis beats PanoSplatt3R by about 2.5 dB WS-PSNR; estimated poses reduce WS-PSNR by only 0.12 dB. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.8]

### Why it matters

It closes a reconstruction-generation loop through a compact panoramic image memory. The memory can be revised when new observations arrive, unlike fixed historical views. It belongs with panoramic and Gaussian world models and feed-forward 3D reconstruction. [TENTATIVE — author-reported benchmark numbers]

### Limits

- Training uses mainly indoor scenes because annotated outdoor panoramas are scarce. Outdoor generalization is partial; the authors plan outdoor panoramic video with rendering losses or self-supervised objectives. [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.8]

## Snippets

> "Six panoramas match the PSNR of 32 perspective images (21.52 vs. 21.48 dB) using only 37.5% of their input tokens; eight panoramas reach 21.95 dB with half the token budget." [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.7]

> "Updating improves WS-PSNR from 14.29 to 18.53 dB and SSIM from 0.5507 to 0.6646, while reducing LPIPS from 0.4693 to 0.3101." [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.8]

> "Training mainly uses indoor scenes because annotated outdoor panoramas are scarce." [Source: arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.pdf p.8]
