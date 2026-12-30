---
title: "Analog Dispersion Engineering in THz Links Using 3D-Printed Curved Serpentine Waveguides (arXiv 2612.39871)"
type: source
related:
  - concepts/printed-photonics-background.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Analog Dispersion Engineering in THz Links Using 3D-Printed Curved Serpentine Waveguides |
| Authors | Yasmine I. Abdelhak, Babak Yahyapour, Maksim Skorobogatiy, Hichem Guerboukha |
| Affiliation | School of Science and Engineering, University of Missouri-Kansas City; Engineering Physics, Polytechnique Montreal |
| Type | Preprint, arXiv 2612.39871 (journal-style manuscript; the PDF has no arXiv stamp) |
| arXiv | 2612.39871 (2026-12) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf` |
| URL | https://arxiv.org/abs/2612.39871 |
| Pages | 14 |
| Read status | read |

## Narrative

The paper uses waveguide curvature as a geometric control for group-velocity dispersion (GVD) in terahertz parallel-plate waveguides (PPWG). The structure prints a serpentine stack of curved bends in resin, then metallises it with silver. Measured time-domain signals show negative, near-zero, and positive chirp as the bend radius changes [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.1].

### Why it matters

Broadband THz links (0.1–10 THz) suffer frequency-dependent delay from atmospheric water vapour, which broadens pulses and causes inter-symbol interference. The paper states that dispersion can cut achievable data rates by factors of 3 or more, and that digital signal processing is impractical at THz bandwidths [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.1]. Analog dispersion compensation in the waveguide geometry is offered as the alternative.

### Method and numerical results

- A finite-difference eigenmode model solves a uniformly curved PPWG (air gap b = 1 mm, PEC plates). Curvature pushes the fundamental TE field toward the outer plate and changes beta(omega) [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.4].
- The GVD of the R = 0.1 mm curved guide changes sign at about 237 GHz; a straight PPWG stays negative. Zero-GVD radii: 0.1 mm at 240 GHz, 0.2 mm at 260 GHz, 0.35 mm at 280 GHz [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.6].
- COMSOL full-wave models of the serpentine geometry keep the result: the R = 0.1 mm serpentine has its group-delay minimum near 221 GHz. A simulated 280 GHz pulse (75 GHz FWHM bandwidth) emerges positively chirped from the R = 0.1 mm serpentine and negatively chirped from a parallel-plate guide [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.8].
- Losses rise as the radius falls (impedance model, sigma = 4 × 10^7 S/m): the field crowds the outer plate, which increases ohmic loss [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.9].

### Fabrication and experiment

- Stereolithography printer Asiga Freeform PRO2, XY resolution 50 µm, 10 min UV cure, then silver mirror deposition [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.10].
- Two serpentine waveguides (R = 0.1 mm and 0.35 mm) and a straight PPWG reference, all with the same propagation length, measured by THz time-domain spectroscopy [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.11].
- Measured result: the R = 0.1 mm guide gives positive dispersion from 221 GHz to 300 GHz; the R = 0.35 mm guide gives near-zero dispersion at 257 GHz. Time-frequency spectrograms agree with the simulation [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.12].

### Fit and limits

Strong fit for printed THz/RF photonics (SLA plus plating), no FDM content. It belongs with the printed waveguides on @concepts/printed-photonics-background.md. Limits: one polarisation and fundamental mode, two fabricated samples, no link test or bit-error-rate measurement, and no resin, layer-height or plating-thickness data. Dispersion control trades against higher loss at small radius. [TENTATIVE — one source]

## Snippets

> "Using a finite-difference eigenmode model of a uniformly curved waveguide, we show that the curvature radius strongly influences the frequency dependence of the modal propagation constant, enabling a transition from the conventional negative group-velocity dispersion of a straight parallel-plate waveguide toward zero- and positive-dispersion regimes." [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.1]

> "The serpentine waveguides are fabricated using a stereolithography (SLA) 3D printer (Asiga® Freeform PRO2), which provides an XY-axis resolution of 50 µm for high precision fabrication of intricate parts" [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.10]

> "The R = 0.1 mm waveguide showed positive dispersion over a broad frequency range from 221 GHz to 300 GHz, while the second waveguide achieved a near-zero dispersion at 257 GHz." [Source: arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.pdf p.12]
