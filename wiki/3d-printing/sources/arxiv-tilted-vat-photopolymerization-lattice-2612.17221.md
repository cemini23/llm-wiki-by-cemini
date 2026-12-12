---
title: "Tilted-Vat Photopolymerization for High-Density Lattices (arXiv:2612.17221)"
type: source
tags: [paper, resin, vat-photopolymerization, lattice, metamaterials, non-FDM]
keywords: [t-VPP, overcuring, dose accumulation, penetration depth, resin drainage, Purdue]
related:
  - concepts/vat-photopolymerization-overcuring.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

- Title: Tilted-Vat Photopolymerization for High-Density Heterogeneous Lattice Architectures with Functional Integration
- Authors: Yujie Shan, Yizhuo Liu, Junyu Hua, Zixiang Zhou, Shaocheng Wu, Junfei Li, Huachao Mao (Purdue University)
- Type: arXiv preprint, 2612.17221v1, Dec 2026
- Location: `research to be indexed/3d-printing/arxiv-2612.17221-tilted-vat-photopolymerization-for-high-density.pdf`
- Retrieved: 2026-12-12
- Read-status: read

## Narrative

This is a resin process paper: vat photopolymerization (VPP), which covers SLA and DLP. It is not FDM. The wiki records it because the failure mode it attacks — trapped liquid and dose accumulation inside small voids — is a clean statement of what a layer-wise photopolymer process cannot do.

### The problem

In VPP, light dose adds up across layers. Near a confined pore, scattered light and penetration depth overcure the resin and close the pore. The authors show a designed lattice with 100 µm voids at 50% density. It closes completely under standard conditions and stays partly blocked after parameter tuning.

The standard limit is set by the Beer-Lambert penetration depth h_a:

H_min ≈ 2.3 h_a.

For the commercial transparent resin in this work, h_a = 85 µm, which predicts a minimum printable gap near 196 µm.

### The method

- Tilt the vat during exposure. A fixed 11° tilt gives about 0.2 g of gravity-assisted drainage.
- Add an extended wait before each exposure, so resin refills the cavities.
- Redesign the unit cell to compensate for the different growth rate in the lateral and vertical directions.
- Slice the lattice as repeated unit-cell blocks, not as a full solid model.

A controlled-tilt mode varies the angle during the build, which allows gradient lattices.

### Results

- Lateral pores down to 40 µm (2 pixels), with 50 and 60 µm also shown.
- Vertical gaps from 20 to 100 µm.
- Gaps of 20 µm are well below the predicted 196 µm limit.
- Relative density above 50%, with unit cells above 1,000 per cm².
- 4 cm parts with uniform geometry.
- Works with commercial resins across a range of viscosities, with no custom formulation.

### Transfer to FDM

Almost none. The physics is light dose in a liquid bath. FDM has no vat, no penetration depth and no drainage step. An FDM printer cannot hold 40 µm pores at any setting.

Two ideas do travel, and both are generic:

1. The failure is dose accumulation in a confined space, not a bad single exposure. Look for accumulation, not only per-layer error.
2. Redesign the cell to match the process anisotropy, then slice from repeated blocks. This is the same logic as a print-in-place lattice, but the anisotropy source is different.

The paper gives no FDM data, no filament, and no printer. [TENTATIVE — one source]

## Snippets

> "For the commercial transparent resin used in this work, the measured penetration depth is h_a = 85 µm, yielding a predicted minimum printable height of about 196 µm. In contrast, the tilted-vat photopolymerization process breaks this limit." [Source: arxiv-2612.17221-tilted-vat-photopolymerization-for-high-density.pdf p.6]

> "a designed lattice with 100 µm voids and 50% density exhibits complete pore closure under standard printing conditions." [Source: arxiv-2612.17221-tilted-vat-photopolymerization-for-high-density.pdf p.2]

## Dead Ends

- FDM transfer. The process is a resin bath with optical curing. No parameter, mechanism or measurement maps onto a filament printer. Do not cite this page for FDM pore size or lattice infill.
- Volumetric AM. This process is still layer-wise. It is not tomographic volumetric printing, so it does not belong on the VAM shelf either.
