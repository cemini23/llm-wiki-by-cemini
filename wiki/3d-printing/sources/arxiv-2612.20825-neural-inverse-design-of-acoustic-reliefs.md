---
title: "Neural Inverse Design of Acoustic Reliefs (arXiv 2612.20825)"
type: source
related:
  - concepts/printed-acoustic-diffusers.md
  - concepts/inverse-design-am-parts.md
  - entities/printers/bambu-h2d.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Neural Inverse Design of Acoustic Reliefs |
| Authors | Rafael Bischof, Matiss Abolins, Chia-Wei Lee, Jeremy Chew, Elena Bösch, Yuhan Zhang, Michael A. Kraus, Siddhartha Mishra, Bernd Bickel |
| Affiliation | ETH Zürich, Switzerland; Technische Universität Darmstadt, Germany |
| Type | Preprint, arXiv 2612.20825v1 [cs.LG], 13 Dec 2026 |
| arXiv | 2612.20825 (2026-12-13) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf` |
| URL | https://arxiv.org/abs/2612.20825 |
| Pages | 36 |
| Read status | read |

## Narrative

An acoustic diffuser is an uneven wall panel that scatters sound and removes echoes. The paper designs relief panels whose shape also follows a target image or text prompt. It replaces the boundary element method (BEM) solver inside the design loop of Acoustic Reliefs (Chew et al., 2025) with neural surrogates [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.4].

### The surrogate

The team generated 50,000 relief height fields from photographs and parametric shapes. Each label holds diffusion coefficients in 17 third-octave bands from 100 Hz to 4 kHz. An ensemble of ViT-S/16, a Fourier neural operator (FNO), and ResNet-50 predicts the mean design-band diffusion coefficient with R² = 0.975. On the 7,518-relief test set, only 8 miss by more than 0.05 [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.10]. Per-band accuracy in Table 1 is R² = 0.930 for the ensemble (55.6M parameters, MSE 6.2×10⁻⁴). VGG-11-BN falls behind at R² = 0.821 and is excluded [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.10].

### The inverse loop and results

A generator gives the relief. A frozen surrogate supplies the acoustic loss, and a CLIP-based visual loss supplies the image term. Gradients update the generator [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.16].

- **200 held-out reliefs:** solver-validated d_design rises from 0.31 to 0.57 on average in about 2.5 minutes per relief on one GPU. Normalized diffusion d_n rises from 0.12 to 0.43. Every relief improves [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.15].
- **Cost:** the BEM solver takes 5–6 hours per panel for 500 iterations on 16 CPU cores and a GPU. The surrogate loop takes a few minutes on one GPU. A 330-run ablation took 15 GPU-hours against about 120 times more with the solver [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.28].
- **Hybrid:** surrogate designs warm-start adjoint BEM refinement. The surrogate alone reaches d_design = 0.493 in 13 minutes; solver-based methods need about two hours to match. All methods end at 0.56–0.58 after 10 hours [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.19].
- **Tiling:** overlapping 0.6 m windows design larger panels. For the "flowers" target, optimized panels reach d_design = 0.515, 0.398, and 0.337 at 0.6, 1.2, and 1.8 m. Flat plates of the same sizes reach 0.210, 0.089, and 0.053 [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.20].
- **Text prompts:** optimize the starting noise of distilled FLUX.3 Image Klein over 50 iterations. Across 21 prompts, d_design rises from 0.348 to 0.498. Across 80 COCO classes it rises from 0.352 to 0.493 [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.23].

### Fabrication

A 1 × 1 m panel was designed from a text prompt of a Van Gogh–Hokusai hybrid image. The 100-iteration optimization took 22 minutes on an RTX 5090. The panel reaches d_design = 0.435 against 0.111 for a flat plate. The team split the panel into nine pieces of about 34 × 34 cm, printed them in PLA on a Bambu Lab H2D, and photographed the assembly [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.27].

### Fit and limits

This is an acoustics, machine-learning, and inverse-design paper. For 3D printing, the fit is weak: the printed panel is a demonstration, and the paper reports no layer height, infill, or print time. Its wiki value is the design pipeline and the H2D large-panel datapoint. [TENTATIVE — one source]

Limits stated by the authors: the dataset fixes panel size at 0.6 × 0.6 m and depth at ±7 cm. The relief has little effect below 500 Hz, and the 0.6 m window provides no gradient there. Labeling took about 200k core-hours and ensemble training about 19 GPU-hours [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.28].

## Snippets

> "Trained on 50,000 reliefs from photographs and parametric shapes, an ensemble of a vision transformer, a Fourier neural operator, and a residual network predicts the diffusion of unseen reliefs with a coefficient of determination of 0.975." [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.1]

> "Backpropagating through this ensemble, combined with a neural reparameterization of the relief, nearly doubles the solver-validated diffusion of 200 held-out reliefs, from 0.31 to 0.57, in 2.5 minutes per relief on a single graphics processing unit." [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.1]

> "The optimization takes 22 minutes on an RTX 5090. The final panel reaches ddesign = 0.435, compared to 0.111 for a flat plate of the same size. For printing, we split the panel into nine pieces of about 34 × 34 cm that fit the build plate of a Bambu Lab H2D, and print them in PLA." [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.27]

> "In return, the cost per design drops by one to two orders of magnitude, from 5 to 6 hours on 16 CPU cores and a GPU, to a few minutes on a single GPU, for any target image or text prompt." [Source: arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.pdf p.28]
