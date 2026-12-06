---
title: "Hybrid Holographic Acoustic Tweezers"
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
| Title | Hybrid Holographic Acoustic Tweezers |
| Authors | Barnaby Emmens, Valeria Sandoval Torres, James P. K. Armstrong, Adrian Barnes, Bruce Drinkwater |
| Affiliation | University of Bristol (Physics, Medical School, Engineering) |
| Type | arXiv preprint, physics.app-ph |
| arXiv | 2612.05345v1 (3 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.05345-hybrid-holographic-acoustic-tweezers.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 12 |
| Read status | read |

## Narrative

Phased arrays of ultrasonic transducers make reconfigurable acoustic traps. The limit is element pitch: a low-cost array cannot resolve a fine hologram. The paper splits each desired hologram into two parts. The phased array carries the dynamic part. A higher-resolution 3D-printed resin hologram sits on top of the array and carries the static part. The combined device is the Hybrid Holographic Acoustic Tweezer (HyHAT).

The test case traps and moves a fixed ovarian-cancer spheroid around a Petri dish. The authors compare the HyHAT field with a non-hybrid source by hydrophone scan.

| Measure | Result |
|---|---|
| Field uniformity | HyHAT is more uniform |
| Drive voltage for the same peak RMS pressure | one quarter |
| Trap stiffness in simulation (focused vortex) | up to 3x stiffer than a same-geometry array |
| Mean trapping time | 23 s → 3 s |

The authors also discuss element symmetry against the source phase map, and how spatial resolution bounds the usable numerical aperture. They present the device as a cheap, open, easy-to-modify platform for acoustic-tweezer work.

**Relevance to a desktop FDM reader: none.** The printed part is a passive resin hologram, and the process is likely SLA or a similar high-resolution resin method. The paper reports acoustic fields and biological manipulation, not print settings, filament, or a printer. It is a lab instrument, not an FDM study.

## Snippets

> "HyHAT ... can selectively trap and move a fixed ovarian cancer spheroid around a Petri dish ... requiring only one-quarter of the driving voltage to achieve the same peak RMS pressure."
[Source: arxiv-2612.05345-hybrid-holographic-acoustic-tweezers.pdf p.1]
