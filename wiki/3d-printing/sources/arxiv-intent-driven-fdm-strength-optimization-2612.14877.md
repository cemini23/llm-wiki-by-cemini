---
title: "Intent-Driven Strength Optimization of FDM Printed Parts (arXiv:2612.14877)"
type: source
tags: [paper, FDM, strength, machine-learning, inverse-design, PLA, PETG, ABS]
keywords: [IntentNet, dimensionless ratio, three-point bending, surrogate model, infill, wall count, Cura]
related:
  - concepts/fdm-part-strength-prediction.md
  - concepts/fdm-printing.md
  - concepts/inverse-design-am-parts.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

- Title: Intent-Driven Strength Optimization of FDM Printed Parts Using Experimental Data and Machine Learning
- Authors: Namai Chandra, Manohar Mahato, Khojeshwar Sharma (Netaji Subhas University of Technology; IIT Madras)
- Type: arXiv preprint, cs.CE, 2612.14877v1, 9 Dec 2026
- Location: `research to be indexed/3d-printing/arxiv-2612.14877-intent-driven-strength-optimization-of-fdm-print.pdf`
- Retrieved: 2026-12-12
- Read-status: read

## Narrative

This paper closes the gap between a required failure load and slicer settings for FDM parts. The authors run a bending campaign, fit a small Transformer surrogate, then search a discrete settings grid for the cheapest configuration that meets a target load.

### The physical campaign

- Specimen: flat rectangular beam, 100 × 40 × 10 mm.
- Test: three-point bending over an 80 mm span. Span-to-depth ratio is 8:1. ASTM D790 uses 16:1, so the authors call the result an *apparent* bending response.
- Machine: Creality K1, 0.4 mm nozzle, flat orientation, Cura.
- Variables: material (PLA, PETG, ABS), infill 5–100%, wall count 2/4/6, layer height 0.12–0.24 mm, pattern (Honeycomb, Triangle).
- Replication: two separate prints per condition, each tested once to failure. The peak loads are averaged.
- Size: 256 prints give 128 paired means. Interpolation and augmentation expand these to 772 records; 644 rows are derived, not measured.

The authors normalise each result with a Dimensionless Ratio (DR):

DR = σfail / σref, where σfail = 3 F Ls / (2 b h²).

The reference strengths are fixed literature values: PLA 65 MPa, PETG 63 MPa, ABS 60 MPa. They are not batch measurements.

### The surrogate

IntentNet is a Transformer with 156,869 parameters. A material embedding, a pattern embedding and the three numeric settings feed an attention-fusion block and two residual blocks. MC-Dropout (p = 0.02) stays on at inference to give a spread estimate.

Saved results on the expanded table (116-row test partition):

| Model | DR MAE | DR R² | Load MAE | MAPE |
|---|---|---|---|---|
| Linear | 0.0249 | 0.9298 | 52.47 N | 8.16% |
| SVR (RBF) | 0.0130 | 0.9780 | 27.21 N | 4.23% |
| Random Forest | 0.0077 | 0.9944 | 16.13 N | 1.83% |
| MLP (9,473 params) | 0.0085 | 0.9925 | 17.73 N | 2.31% |
| IntentNet | **0.0070** | **0.9952** | **14.66 N** | **1.69%** |

The margin over Random Forest is small: 1.83% against 1.69% MAPE. A 9.5k-parameter MLP is within 0.6 points.

### The inverse module

Algorithm 1 evaluates 66 settings per material and layer height with 30 MC-Dropout passes. It keeps the settings whose predicted DR meets the required DR, then sorts them by an estimated filament volume. The target gets a 10% margin (γ = 1.10).

Worked example: PLA, 50 kg target, standard beam, 0.20 mm layer. Required DR is 0.2490. The top pick is 20% infill, 2 walls, Honeycomb, with a predicted 58.0 kg. The volume estimate is 13,398.94 mm³ against 14,164.89 mm³ for a three-wall comparator, a 5.41% reduction. Both figures are geometric estimates, not weighed parts.

### What the numbers do not show

- The test split is random at record level. Of 116 test rows, 110 share an identical five-input configuration with a training row. Augmented rows can also share measured parents across the split. The score therefore describes the expanded table, not unseen physical configurations.
- There is one geometry. Load conversion to another beam size is not validated.
- The 5% infill rows are extrapolative; the measured range starts at 10%.
- Reference strengths are literature values. A ±10% error in the reference moves DR by about 10%.
- Force ran from 228.61 to 1470.70 N across all rows, but this is not a clean physical-only range.
- Layer-height sensitivity is low on its own subset: mean R² drop 0.00529 ± 0.00391 over 20 seeded permutations.

The stated next steps are a grouped physical holdout, slicer or mass calibration, and Cura integration. Only the last one has a clear path: Cura's Python interface can enumerate the grid and write settings before G-code.

The paper is honest about its own ceiling. Treat the method as a template, and treat 1.69% MAPE as a result on an interpolated table. [TENTATIVE — one source, synthetic expansion, single geometry]

## Snippets

> "Of the 116 test rows, 110 share a slicing configuration with the training data." [Source: arxiv-2612.14877-intent-driven-strength-optimization-of-fdm-print.pdf p.1]

> "Its 1.69% means a 1.69% mean absolute relative prediction error." [Source: arxiv-2612.14877-intent-driven-strength-optimization-of-fdm-print.pdf p.8]

> "Both specification errors cost material and time: an under-specified part fails and must be reprinted ... while an over-specified one consumes filament and machine hours it never needed." [Source: arxiv-2612.14877-intent-driven-strength-optimization-of-fdm-print.pdf p.9]
