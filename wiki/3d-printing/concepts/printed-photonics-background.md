---
title: Printed Photonics and Metamaterials — Background
type: concept
tags: [photonics, SLA, 2PP, THz, background, stub-hub]
keywords: [dielectric design, scintillator, Smith-Purcell, technomolecular, OPA]
related:
  - concepts/fdm-printing.md
  - concepts/volumetric-additive-manufacturing.md
  - sources/2025-adams-fdm-thz-em-vortices.md
  - sources/2026-taleb-helical-waveguide-2pp.md
  - sources/2026-passia-locabinaconn-dielectric-sla.md
  - sources/2026-moore-plastic-scintillators-sla.md
  - sources/2026-hamoudi-technomolecular-nanosheets.md
  - sources/2026-yue-lithium-tantalate-opa.md
  - sources/arxiv-gradient-free-inverse-design-3d-nanophotonics-2611.15656.md
  - concepts/inverse-design-am-parts.md
  - sources/arxiv-compact-slow-wave-hybrid-magnonics-2611.31612.md
  - sources/arxiv-air-clad-polypropylene-thz-waveguides-2612.01401.md
  - sources/arxiv-hybrid-holographic-acoustic-tweezers-2612.05345.md
  - sources/arxiv-3d-printing-crystalline-silicon-nanostructures-2612.05706.md
  - sources/arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.md
  - sources/arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.md
maturity: draft
created: 2026-06-01
updated: 2026-12-30
---

## Relations

@concepts/fdm-printing.md @concepts/volumetric-additive-manufacturing.md @sources/2025-adams-fdm-thz-em-vortices.md @sources/2026-taleb-helical-waveguide-2pp.md @sources/2026-passia-locabinaconn-dielectric-sla.md @sources/2026-moore-plastic-scintillators-sla.md @sources/2026-hamoudi-technomolecular-nanosheets.md @sources/2026-yue-lithium-tantalate-opa.md

## Raw Concept

Ingest pass 14 — photonics / metamaterials papers. Only @sources/2025-adams-fdm-thz-em-vortices.md uses **commodity FDM**; rest is SLA/2PP/specialty materials.

## Narrative

**Etsy/store-ops relevance:** essentially none. Indexed so inbox is empty and cross-wiki queries don't false-positive on FDM pages.

Exception: planar FDM prints as **THz optics** (@sources/2025-adams-fdm-thz-em-vortices.md) — curiosity only.

### Design side (2026-11-14)

@sources/arxiv-gradient-free-inverse-design-3d-nanophotonics-2611.15656.md is the first page here about how a 2PP device gets its shape. It uses gradient-free level-set optimization to design a micron-scale Y-splitter while holding a discrete rule: the material and the void must each be connected. The method is background; the constraint pattern is on @concepts/inverse-design-am-parts.md.

### Additively manufactured electronics on a foreign substrate (2026-11-25)

@sources/arxiv-compact-slow-wave-hybrid-magnonics-2611.31612.md is an inkjet AME paper: silver-nanoparticle and polymer dielectric inks, 100 µm minimum feature, 1 µm layers. It prints microwave waveguides directly onto a brittle ceramic that a thin-film process cannot coat.

The pattern worth keeping is the pause-and-insert fixture. Print a dielectric pocket first, pause the job, drop an external part into the pocket, then print on top of it. The printer keeps its coordinate frame across the pause, so the pattern stays registered. This needs a control extension that exposes the layer sequence. It is not a stock feature.

Still not an FDM result. No desktop printer, filament, or slicer is involved. The fixture trick is a design pattern with no desktop measurement behind it. [TENTATIVE]

### Printed diffractive and nanophotonic devices (2026-12-06)

Three more papers with no FDM content, filed so the inbox is clean and a query does not false-positive on the word "printed".

- @sources/arxiv-air-clad-polypropylene-thz-waveguides-2612.01401.md — printed polypropylene terahertz guides. The study is thermal phase shift, not printing. A 32 K rise moves mode phase by up to 2.2 rad and power by −8 to +3.9 dB. The guide is a printed optical part; the paper says nothing about how to print it.
- @sources/arxiv-hybrid-holographic-acoustic-tweezers-2612.05345.md — a passive 3D-printed resin hologram sits on a phased ultrasonic array. This is acoustics, not photonics, but the printed part is the same class of passive diffractive element. Lab instrument; no FDM setting reported.
- @sources/arxiv-3d-printing-crystalline-silicon-nanostructures-2612.05706.md — crystalline-silicon optics at 20 nm. The "printing" is layer transfer of lithographically patterned silicon layers, not additive extrusion. A six-layer photonic crystal converts up to nearly half of transmitted light to the orthogonal polarisation, about 7x a single layer.

None of the three changes the store-ops verdict above: near zero. [TENTATIVE — one paper each]

### FFF microwave absorber from commodity PETG (2026-12-22)

@sources/arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.md is a stronger FFF counterexample to the near-zero verdict. It prints a non-grounded microwave absorber on a dual-toolhead Prusa XL from two commercial filaments, PETG and PETG-ESD. Measured absorption is about 90% or higher from 8.5 to 11.5 GHz. It needs no custom composite filament and no metal backing. This is still lab RF hardware, not store stock. [TENTATIVE — one source]

### 3D-printed THz serpentine waveguides (2026-12-30)

@sources/arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.md sets the group-velocity dispersion of terahertz pulses by the bend radius of a parallel-plate waveguide. The guides are printed in resin on an SLA printer (Asiga Freeform PRO2, 50 µm XY) and coated with silver by mirror deposition. Measured THz time-domain signals show positive dispersion over 221–300 GHz at R = 0.1 mm and near-zero dispersion at 257 GHz at R = 0.35 mm. This is an optics and communications result, not an FDM result. It adds one more SLA-plus-plating item to this page. The paper reports no resin, layer height, or plating thickness. [TENTATIVE — one source]

## Snippets

(none — synthesis page)
