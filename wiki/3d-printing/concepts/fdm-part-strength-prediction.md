---
title: FDM Part Strength Prediction from Slicing Settings
type: concept
related:
  - sources/arxiv-intent-driven-fdm-strength-optimization-2612.14877.md
  - concepts/fdm-printing.md
  - concepts/inverse-design-am-parts.md
  - concepts/filaments-baseline.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

Question this page answers: given a required load, how do you choose infill, wall count and layer height for an FDM part without printing test coupons?

Opened on the 2026-12-12 ingest of @sources/arxiv-intent-driven-fdm-strength-optimization-2612.14877.md.

## Narrative

### The two failure modes

A designer who guesses high wastes filament and machine hours. A designer who guesses low gets a part that fails and must be reprinted, which loses the whole build. Both errors are common because slicers expose process settings, not strength.

### Three ways to close the gap

| Approach | Input | Output | Cost |
|---|---|---|---|
| Physical coupon campaign | Print and break specimens | A table or curve for one geometry | High; one table per material and geometry |
| Physics or FEA model | Material law and load case | Predicted stress | Needs calibrated material data; poor at layer bonds |
| Learned surrogate plus search | Measured campaign and a model | Ranked settings for a target load | One campaign, then cheap queries |

The third row is the method in the IntentNet paper. A surrogate maps settings to a normalised strength, and a search returns settings that meet a target.

### What the source measured

The campaign used PLA, PETG and ABS on flat 100 × 40 × 10 mm beams in three-point bending. Infill, wall count, pattern and layer height varied. The normalised response is a Dimensionless Ratio: apparent failure stress over a literature reference strength.

The practical finding is the trade, not the model score. At a fixed target, wall count and infill are interchangeable to a degree, and a wall-heavy low-infill part can use less filament than a solid low-wall part. In the worked example, 20% infill with 2 walls beat a 3-wall option by 5.41% in estimated volume at the same predicted load.

### Rules that survive the caveats

1. Normalise before you compare. Material reference strength differs, so raw failure stress does not compare across PLA, PETG and ABS.
2. Rank, do not decide. Return several feasible settings with predicted load and material use, and let the designer choose.
3. Check the specification error both ways. An unmet target must show as unmet before the print starts.
4. Treat the estimate as geometry-specific. Beam size changes the shell fraction, the cell scale and the contact area, so a load number does not transfer to another part.
5. Keep a margin. The paper uses 10%.

### Open questions in this page

[OPEN QUESTION 2026-12-12] Does the same surrogate hold for a non-beam part, a different span-to-depth ratio, or a part loaded in tension? The source tests one geometry.

[OPEN QUESTION 2026-12-12] How much of the accuracy comes from the model and how much from interpolation across a dense grid? Random Forest was within 0.14 points of MAPE, and a 9.5k-parameter MLP within 0.62 points. A plain interpolated table is not compared.

## Snippets

> "leaving designers to translate a target failure load into suitable settings through trial and error." [Source: arxiv-2612.14877-intent-driven-strength-optimization-of-fdm-print.pdf p.1]
