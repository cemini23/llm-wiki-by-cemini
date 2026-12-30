---
title: "Iris Texture Inpainting and Synthesis for the Design of 3D-Printed Artificial Eyes (arXiv 2612.36004)"
type: source
related:
  - concepts/niche-fdm-applications.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Iris Texture Inpainting and Synthesis for the Design of 3D-printed Artificial Eyes |
| Authors | Johann Reinhard, Arjan Kuijper |
| Affiliation | Fraunhofer IGD, Darmstadt, Germany; Computer Science, TU Darmstadt, Germany |
| Type | Preprint, arXiv 2612.36004v1 [cs.GR], 21 Dec 2026 |
| arXiv | 2612.36004 (2026-12-21) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf` |
| URL | https://arxiv.org/abs/2612.36004 |
| Pages | 58 |
| Read status | read |

## Narrative

The paper builds two lightweight convolutional networks for the digital design stage of a 3D-printed ocular prosthesis. The intended print process is PolyJet multi-material material jetting, which prints the iris colour and shape, not FDM [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.3]. One network inpaints missing iris colour texture: eyelid occlusion, specular highlights, and holes such as coloboma. The other network synthesises an iris displacement map from colour alone, so a prosthesis can show surface relief instead of a flat iris disk [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.2].

### Context and data

- About up to one in 1,000 people need an ocular prosthesis. Traditional prostheses are hand-made by ocularists [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.2].
- Typical PolyJet resolution is 600–1800 dpi with a voxel of 42 to 18 µm (Stratasys J8 series named as example); the paper takes a 12 mm average iris diameter [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.14].
- Data: UPOL (384 images, 64 individuals), a partly proprietary OCT set (429 images and geometries, 334 individuals), and a 27-image custom set = 840 colour samples. Only 429 colour–geometry pairs exist for displacement synthesis [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.10].

### Method and results

The inpainting model is a Partial Convolution encoder–decoder with a modified decoder, a Sliced Wasserstein loss, a GAN term, and two-stage training. It fills synthetic eyelid masks that cover up to half of the image [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.44]. On the Retrain set, Ours32|64 (0.61M parameters) reaches LPIPS 0.117 and FID 100.1, against 0.120 and 118.4 for the 25.78M-parameter Partial Convolution baseline. Ours64|128 (1.86M parameters) reaches LPIPS 0.115 and FID 93.8. DeepFill v1, DeepFill v2 and HiFill are worse on most metrics [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.31].

Displacement synthesis (Disp32|64, 0.470M parameters) reaches SSIM 0.645. The per-pixel mean error is about 55 µm; row-averaged it is about 35 µm, against a median displacement range of 767 µm. That is 7.2% or 4.6%, or about 2–3 voxels at the highest PolyJet resolution [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.43]. A side experiment reuses the inpainting model for super-resolution from a fixed 512×128 mask: 98.4% of the texture is missing, yet the network restores it with minor differences [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.36].

### Fit and limits

The paper shows rendered and printed artificial eyes (Fig. 12 and Fig. 13). It states that the print process acts as a low-pass filter, so fine iris structure is barely visible while low-frequency relief changes the look [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.46]. It reports no printer model for the prints, no resin, no layer height and no slicer settings. Its cost claim is only that the small models fit a container without dedicated acceleration hardware. [TENTATIVE — one source; no print parameters]

Fit: weak-to-moderate 3D-printing fit. It is a computer-graphics and medical-design paper for a PolyJet (not FFF) niche. The transferable part is the design-stage problem: incomplete capture data and a colour-to-topography map must be solved before a multi-material print can be made. Source code is on GitLab (p.49). Author-stated limits: the 429-pair set has alignment errors, models bias toward common iris features, and VGG-16/Inception metrics may misjudge iris similarity [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.47].

## Snippets

> "Optimizations to the network architecture and loss function reduce the number of parameters from over 25 million to 612 thousand while improving the output quality, as measured by the Learned Perceptual Image Patch Similarity (LPIPS) and Fréchet inception distance (FID)." [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.1]

> "Note that the typical resolution of PolyJet 3D printers, such as the Stratasys J8 series, is about 600 to 1800 dpi, with a voxel size of 42 to 18 µm." [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.14]

> "Even a small network with less than 500,000 parameters yields an average error of 7.2% to 4.6% of the median iris topography range, or about 2 to 3 voxels, which is acceptable for our use case of 3D-printing where the printing process effectively represents a low-pass filter." [Source: arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.pdf p.46]
