---
title: Hierarchical Vascularized Silicon and Silica by LPBF and Dealloying
type: concept
related:
  - sources/arxiv-2612.35275-architecting-water-into-silicon-and-silica.md
maturity: draft
updated: 2026-12-22
---

## Raw Concept

Question this page answers: can additive manufacturing set a designed liquid-transport network in silicon and silica, while self-organized nanopores supply capillary suction and interfacial area?

Opened on the 2026-12-22 ingest of @sources/arxiv-2612.35275-architecting-water-into-silicon-and-silica.md. The AM step is the first level of the hierarchy.

## Narrative

Hierarchical vascularization divides one function into two levels. Large pores conduct water; small pores pull it and provide interfacial area. A single pore size cannot optimize both, because imbibition rate grows with pore radius while internal area per unit volume falls as 1/r [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.1].

The paper builds five connected levels (H0 to H4) in one monolith. Laser powder-bed fusion prints AlSi10Mg or AlSi40 trees, grids and gyroids (H0/H1). Selective dealloying in 1 M HCl converts the alloy into porous silicon: micrometre cavities (H2) plus a silicon framework with 50–200 nm ligaments (H3). Anodic etching adds mesopores (H4), and thermal oxidation at 850 °C converts Si10 into silica. Ordered MCM-41-type wall mesopores raise the BET area from 33 to 606 m² g⁻¹ and the volumetric interfacial area from 13.6 to 500 m² cm⁻³ [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.4-5, p.9].

The printed topology programs the filling time. The same Silica10 tree fills 5.6× faster when fed through four roots instead of the trunk, and Silica40 covers 3 cm in 9 min against about 12 h for Vycor 7930. Silica10Meso reaches an interface-wetting speed of about 300 m s⁻¹, about 7× the ideal capillary-bundle limit for a single pore size [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.5-6].

For 3D printing, this is a materials-design pattern: the AM process writes the macroscopic architecture, and chemistry fills in the nanoscale function [TENTATIVE — one source].

### Limits

The paper reports no print-quality or defect data. AlSi10Mg delaminates along print-layer interfaces during dealloying unless the acid excess is reduced. Oxidation of Si40 stops at 72.2 ± 0.5% conversion. The wetting stroke is only 0.26% [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.8-9].

## Snippets

> "Laser powder-bed fusion defines the macroscopic hydraulic topology (H0/H1): a tree is the principal architecture." [Source: arxiv-2612.35275-architecting-water-into-silicon-and-silica.pdf p.2]
