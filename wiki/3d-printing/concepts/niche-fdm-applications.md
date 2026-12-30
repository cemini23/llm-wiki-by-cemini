---
title: Niche FDM Applications — Accessibility, Food, Music, Medical
type: concept
tags: [applications, accessibility, food-printing, PLA, maker]
keywords: [lithograph, TastePrint, acoustic guitar, veterinary phantom, creative]
related:
  - concepts/fdm-printing.md
  - concepts/novice-cad-workflows.md
  - entities/materials/pla.md
  - sources/2026-faulkner-lithographs-microscopy.md
  - sources/2025-mobile-food-printing-kitchens.md
  - sources/2026-miyatake-tasteprint-food-printing.md
  - sources/2025-tran-3d-printed-acoustic-guitars.md
  - sources/2024-rotoo-canine-head-phantom-vet.md
  - sources/2026-kashef-multi-vine-working-channel.md
  - sources/arxiv-ct-image-noise-phantom-2611.07357.md
  - sources/arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.md
maturity: draft
created: 2026-06-01
updated: 2026-12-30
---

## Relations

@concepts/fdm-printing.md @concepts/novice-cad-workflows.md @entities/materials/pla.md @sources/2026-faulkner-lithographs-microscopy.md @sources/2025-mobile-food-printing-kitchens.md @sources/2026-miyatake-tasteprint-food-printing.md @sources/2025-tran-3d-printed-acoustic-guitars.md @sources/2024-rotoo-canine-head-phantom-vet.md @sources/2026-kashef-multi-vine-working-channel.md

## Raw Concept

Ingest pass 12 — creative, educational, and adjacent-modality uses of 3D printing beyond mechanical parts. Deep-read pass 2026-06-05 on lithographs + guitar sources.

## Narrative

| Application | FFF? | Notes |
|-------------|------|-------|
| Microscopy lithographs | Yes | @sources/2026-faulkner-lithographs-microscopy.md — ImageJ → Bambu Maker Lab → FDM; **~$0.75/print**, TAMP GitHub workflow |
| 3D printed guitar (PLA) | Yes | @sources/2025-tran-3d-printed-acoustic-guitars.md — Prusa MK4 segmented classical guitar; treble strings ~3 Hz off, bass FFT shows octave-doubled partials |
| Food printing | Extrusion variant | TastePrint + kitchen study — not Orca-Flashforge polymer |
| Vet radiotherapy phantom | Polyjet | @sources/2024-rotoo-canine-head-phantom-vet.md — medical AM contrast |
| Ocular prosthesis iris design | PolyJet | @sources/arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.md — CNN inpainting of iris colour (0.61M params, FID 100.1) and colour-to-topography synthesis (about 2–3 PolyJet voxels of error); no print settings |

**Medical design-stage note (2026-12-30):** the artificial-eye paper is a design-stage result, not a process result. It fills incomplete iris photos and invents the missing iris relief from colour. The paper assumes PolyJet multi-material printing, names a typical voxel of 42–18 µm, and reports the print as the low-pass filter that hides the residual error. It gives no printer model, resin or layer height for the printed examples. [TENTATIVE — one source]

**Most accessible to novices after week 2:** **TAMP lithographs** (no CAD — ImageJ + Maker Lab). Guitar is multi-week tolerance/assembly project with sustained-load caveats (PLA creep at tuning head).

**Friend handoff pointer:** lithographs workflow is the only item here worth optional mention post-calibration; guitar and food printing are curiosity tier.

## Snippets

(none — synthesis page)
