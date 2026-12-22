---
title: "Topology-Optimized 3D-Printed Metasurfaces for Broadband Near-Perfect Absorption (arXiv 2612.30562)"
type: source
related:
  - concepts/printed-photonics-background.md
  - concepts/inverse-design-am-parts.md
  - entities/materials/petg.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Topology-Optimized 3D-Printed Metasurfaces for Broadband Near-Perfect Absorption |
| Authors | Teresa Mengual Chuliá, Marcos Molina O'Brien, Luis Manuel Máñez-Espina, Ana Díaz-Rubio |
| Affiliation | Nanophotonics Technology Center, Universitat Politècnica de València, Spain |
| Type | Preprint, arXiv 2612.30562v1 [physics.optics], 18 Dec 2026 |
| arXiv | 2612.30562 (2026-12-18) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf` |
| URL | https://arxiv.org/abs/2612.30562 |
| Pages | 13 |
| Read status | read |

## Narrative

The paper designs and prints a microwave absorber made only of dielectric thermoplastics. It combines multi-material fused filament fabrication with density-based topology optimization. The structure has no metallic backing, so it can transmit outside its absorption band [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.1].

### Materials

The two filaments are Raise3D PETG (low loss) and PETG-ESD (electrostatic-discharge variant, high loss). The team extracted permittivity with an open-waveguide X-band method. At 10 GHz, PETG-ESD is εr ≈ 12.80 − j2.80, and PETG is εr ≈ 2.56 − j0.04. Alternate layers rotate by 90° to reduce in-plane anisotropy [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.4].

### Design

The optimizer is density-based topology optimization in COMSOL, using the method of moving asymptotes (MMA) for up to 50 iterations. The objective maximizes absorption for one polarization (FOM = Txx + Rxx) [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.6].

| Design | Target | Height, period | Key result |
|---|---|---|---|
| Single-frequency | 10 GHz | 0.60 cm, 1.50 cm | three overlapping modes; near-unity absorption at 10 GHz |
| Broadband | 9.50 and 10.50 GHz | 1.30 cm, 1.60 cm | four resonances from 8.90 to 11.05 GHz; total Q 2.53–4.67; modal efficiencies 1.00, 1.00, 0.89, 0.94 |

[Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.7]

The optimized structures beat homogeneous PETG-ESD slabs of the same thickness, even though they contain less lossy material [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.9].

### Printing and measurement

All designs were sliced in PrusaSlicer and printed on an Original Prusa XL with two toolheads and 0.40 mm nozzles. PETG prints at 235 °C and PETG-ESD at 265 °C. The parts use 100% infill with a rectilinear pattern rotated 90° per layer and 0.20 mm layers. Each metasurface is a 10 × 10 cell array: 15 × 15 cm for the perforated and single-frequency designs, and 16 × 16 cm for the two-frequency design. Free-space X-band measurement uses lens horn antennas and a Keysight N5247B VNA. The measured absorption is about 90% or higher from 8.50 to 11.50 GHz for the broadband design. Numerical checks from 0° to 20° incidence show weak angle dependence [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.9].

### Fit and limits

This is a strong FFF fit: commodity filaments, a commercial dual-toolhead printer, and a full list of print settings. The application is microwave engineering, so it belongs on the photonics and metamaterials shelf, not on the farm-ops shelf. [TENTATIVE — one source]

The paper reports measured and simulated spectra differ. It attributes this in part to the focusing antennas, which produce a spread of incidence angles. The measured band covers 8.5–11.5 GHz only, and the design targets one linear polarization. No print time or material cost is reported [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.10].

## Snippets

> "The proposed designs are directly fabricated through multi-material fused filament fabrication and experimentally validated, achieving absorption levels around 90% or higher over the investigated frequency range from 8.5 to 11.5 GHz." [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.1]

> "PETG and PETG-ESD were printed at nozzle temperatures of 235 °C and 265 °C, respectively. Both the characterization samples and the metasurfaces were fabricated with 100% infill using a rectilinear pattern in which the printing direction is rotated by 90° in consecutive layers." [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.9]

> "By extending the topology optimization to multiple target frequencies, a broadband absorption response is achieved without modifying the intrinsic properties of the constituent materials." [Source: arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.pdf p.10]
