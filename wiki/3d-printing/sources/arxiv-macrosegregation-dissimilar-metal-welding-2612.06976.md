---
title: "Modeling macrosegregation in dissimilar-metal welding and additive manufacturing with CALPHAD (arXiv 2612.06976)"
type: source
related:
  - concepts/industrial-am-monitoring.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Modeling Macrosegregation in Dissimilar-Metal Welding and Additive Manufacturing with CALPHAD Thermodynamics |
| **Authors** | Rakibul Islam Kanak, Zhengtao Gan (Arizona State University) |
| **Venue** | ASME MSEC 2027 (preprint) |
| **arXiv** | 2612.06976 |
| **Filename** | `arxiv-2612.06976-modeling-macrosegregation-in-dissimilar-metal-we.pdf` |
| **Location** | `research to be indexed/3d-printing/arxiv-2612.06976-modeling-macrosegregation-in-dissimilar-metal-we.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 11 |
| **Read status** | skimmed (abstract, introduction, model description) |

## Narrative

The paper simulates a copper-to-steel gas tungsten arc weld. When two metals melt together, incomplete mixing in the pool sets the interface composition. A previous study found an iron-rich peninsula on the steel side and an irregular copper-rich beach on the copper side. The authors test whether a melt-pool-scale thermal-fluid model reproduces both features.

**Method.** An in-house solver, PHOENIX, runs a quasi two-dimensional plan view. It solves heat transfer, Marangoni flow and iron species transport. The liquid fraction of the Cu–Fe pair comes from CALPHAD. The authors first benchmark nine advection schemes against analytical solutions. The first-order upwind scheme smears sharp fronts. Interface-sharpening schemes make smooth profiles too sharp. WENO5-Z with flux-corrected transport keeps both close to the analytical answer.

**Result.** As the Marangoni stress rises from 1% to 100%, the mixing number rises from 8 to 125 and the dimensionless steel superheat falls from 2.1 to 0.9. A steady iron-rich peninsula forms at 10% stress: the steel-side liquid is then about 165 K above the iron liquidus and swept steel freezes before it mixes. At 1% stress the hot steel mixes where it melted; at 100% the flow mixes it before it freezes. Forward jumps of a hand-held torch make a peninsula of about the same size, so they are not required. The authors suggest that oxygen and sulphur lowered the Marangoni stress in the measured weld. [TENTATIVE — single simulation study, checked against one earlier experiment]

### Fit to this wiki

This is **welding metallurgy and multi-metal additive manufacturing** (DED and LPBF class). It is not FDM, and it has no bearing on a hobby printer. It belongs under @concepts/industrial-am-monitoring.md with the other metal-process pages, on the same footing as the L-DED and WAAM items.

The transferable item is the **numerical-methods warning**, and it is general to any thermal simulation: advection scheme choice changes the answer. Upwind smears; sharpening overshoots. Benchmark the scheme against a known solution first. That lesson can reach a process model on any machine. It does not reach the printer.

## Snippets

> "The first-order upwind scheme smears sharp composition fronts, whereas interface-sharpening schemes make smooth profiles artificially sharp. WENO5-Z with flux-corrected transport keeps both close to the analytical solutions." [Source: arxiv-2612.06976-modeling-macrosegregation-in-dissimilar-metal-we.pdf p.1]

> "As the Marangoni stress rises from 1 to 100%, the mixing number rises from 8 to 125, whereas the superheat falls from 2.1 to 0.9, since the stronger flow cools the steel side." [Source: arxiv-2612.06976-modeling-macrosegregation-in-dissimilar-metal-we.pdf p.1]

## Dead Ends

- **No FDM transfer.** The subject is melt-pool mixing between copper and steel. There is no filament, extruder, layer or gantry in the paper, and no result that a Bambu owner can act on.
- **No new experiment.** The simulation is checked against features reported in one earlier weld study. Treat the mechanism as a model result, not a measured law.
