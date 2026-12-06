---
title: "Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating"
type: source
related:
  - concepts/printed-photonics-background.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating |
| Authors | Wenbo Liu, Boquan Xu, Xiaoxiang Li, Kefeng Huang, Peian Li, Bailiang Liu, Yasith Amarasinghe, Jianjun Ma |
| Affiliation | Beijing Institute of Technology; Tangshan Research Institute; Philipps University of Marburg |
| Type | arXiv preprint, physics / photonics |
| arXiv | 2612.01401v1 (Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.01401-power-response-of-air-clad-polypropylene-teraher.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 22 |
| Read status | read |

## Narrative

The paper studies how local heat changes a printed polymer terahertz waveguide. It scans four sizes of air-clad polypropylene guide from 110 to 320 GHz. It combines measurement with a thermomechanical model, a modal analysis, and a coupled-mode calculation. It derives a closed-form expression for the thermal phase shift of a guided mode.

The main finding is that phase, not loss, sets the power response. A 32 K local rise changes modal attenuation by only tenths of a decibel. The same rise shifts mode phase by up to 2.2 rad. Interference at the receiver turns these phase shifts into power changes from −8 dB to +3.9 dB. The sign depends on the interference state before the heat is applied. The authors conclude that link coherence, not material loss, sets thermal stability.

The paper claims three uses: a design rule for thermally stable interconnects, a phase-based temperature sensor, and a platform for printed terahertz guides. [TENTATIVE — single source, simulation plus bench measurement]

**Relevance to a desktop FDM reader: none.** The waveguide is a printed polymer optical part. The paper reports terahertz transmission and thermal phase, not print settings, filament, or a printer. The word "3D-printed" describes how the guide was made; it is not the object of study. A consumer FDM print farm runs none of this work.

## Snippets

> "The received-power response is governed by thermally induced phase shifts, not attenuation: a 32-K local temperature rise changes the modal attenuation by only tenths of a decibel but shifts the modal phases by as much as 2.2 rad."
[Source: arxiv-2612.01401-power-response-of-air-clad-polypropylene-teraher.pdf p.1]
