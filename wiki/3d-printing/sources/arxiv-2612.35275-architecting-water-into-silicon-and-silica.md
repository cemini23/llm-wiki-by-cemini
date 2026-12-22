---
title: "Architecting water into silicon and silica (arXiv 2612.35275)"
type: source
related:
  - concepts/hierarchical-vascular-silicon-silica.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Architecting water into silicon and silica |
| Authors | Manfred May, Philipp Timm, Maria Isabelle Maiwald, Serhan Acikgöz, Dirk Herzog, Jingxuan Zeng, Imke Greving, Sami Wirtensohn, Berit Zeller-Plumhoff, Andreas Moschallski, Arne Speerforck, Ingomar Kelbassa, Michael Fröba, Howard A. Stone, Manuel Brinker, Patrick Huber |
| Affiliation | Hamburg University of Technology; DESY; Helmholtz-Zentrum Hereon; University of Hamburg; University of Rostock; Princeton University |
| Type | Preprint, arXiv 2612.35275v1 [cond-mat.mtrl-sci], 21 Dec 2026 |
| arXiv | 2612.35275 (2026-12-21) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf` |
| URL | https://arxiv.org/abs/2612.35275 |
| Pages | 52 (main text pp. 1–9, Methods, references, extended data, supplementary) |
| Read status | read |

## Narrative

The paper builds a hydraulically connected pore hierarchy in silicon and silica monoliths. The hierarchy spans seven orders of magnitude, from centimetre-scale printed networks to nanometre-scale pores [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.1].

### Fabrication: print, dealloy, oxidize

Laser powder-bed fusion (PBF-LB/M) prints the macroscopic body (H0) and its strut network (H1) from commercial near-eutectic AlSi10Mg and hypereutectic AlSi40 powder. The authors use a TruPrint 1000 (55 µm laser spot, 100 mm build diameter) at 36.5 J mm⁻³ and an EOS M290 (250 × 250 × 325 mm³, 400 W laser, 200 °C build plate) at 35 J mm⁻³ [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.9].

Selective dealloying in 1 M HCl for 24 h converts the printed alloy into porous silicon. Al-rich regions become micrometre cavities (H2); the eutectic becomes a silicon framework (H3) with 50–200 nm ligaments. Anodic etching adds mesopores (H4) and raises the Si40 specific surface area by 44%. Thermal oxidation at 850 °C for 72 h converts Si10 fully into silica; Si40 reaches 72.2 ± 0.5% conversion after 144 h. Pseudomorphic transformation gives Silica10Meso ordered MCM-41-type walls and raises the BET area from 33 to 606 m² g⁻¹ and the volumetric interfacial area from 13.6 to 500 m² cm⁻³ [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.4-5, p.9].

### Results

| Result | Value |
|---|---|
| Trunk imbibition rate Γ | 0.52 ± 0.07 to 2.08 ± 0.38 mm² s⁻¹ |
| Fill time over 3 cm, Silica40 | 9 min (Vycor 7930: about 12 h) |
| Four-root feed vs trunk feed | 5.6× less time to 90% filling |
| Silica10Meso interface-wetting speed a_vΓ | ≈300 m s⁻¹; about 7× the ideal capillary-bundle limit |
| Capillary dry-out ceiling at L = 1 mm | 56–119 W cm⁻² |
| Strain, 11.3 mm Silica10Meso rod | 0.26% in 206 s; 2.9× the Vycor stroke, ~190× mean strain rate |

[Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.5-8]

In a Si10 tree, the wetted path cools 8–10 K below the dry background and about 5 K below the reservoir. Silica10 sustains about 9 K and Si40 about 6 K without a pump [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.7].

### Fit and limits

Moderate 3d-printing fit. LPBF is the first step and sets the printed hydraulic topology; the paper reports the two printer models and the energy densities. The rest is a materials and transport-physics result. The paper reports no print-quality, defect, or surface measurement, and it prints grids and gyroids without analysing their transport. The paper has no FFF/FDM content. [TENTATIVE — one source; no independent confirmation]

Stated limits: AlSi10Mg tends to delaminate along print-layer interfaces during dealloying, so the authors reduce the HCl excess to twofold [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.9]. Oxidation of Si40 remains incomplete and leaves a silicon core. The 0.26% stroke is small compared with soft actuators [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.8]. Tomographic porosity values are lower bounds [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.10].

## Snippets

> "Water traverses three centimetres of a vascularized monolith in nine minutes, versus twelve hours in benchmark nanoporous glass, and rewiring a printed, tree-shaped monolith changes its filling time sixfold." [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.1]

> "Silica10Meso breaks this coupling: its walls have pores finer than those of Vycor (geometric hydraulic radii 2φ/av of 2.5 and 3.3 nm), yet water fills it 30 times faster and wets its internal surface about 80 times faster (Fig. 4c)." [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.6]

> "On contact with water, an 11.3-mm Silica10Meso rod lengthens by 0.26%, four times the stroke of Si10, within 206 s (Fig. 4d)." [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.8]

> "AlSi10Mg architectures showed a tendency to delaminate along printing-layer interfaces, where preferential α-Al segregation produces a less interconnected precursor silicon network (Extended Data Fig. 6)." [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.9]
