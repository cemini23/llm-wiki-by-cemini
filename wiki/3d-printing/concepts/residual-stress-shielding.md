---
title: Residual-Stress Shielding — A Computational Criterion for Brittle Fracture
type: concept
related:
  - sources/arxiv-2612.43973-residual-stress-shielding-in-brittle-fracture-a.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers, in the narrow sense the source supports: how can a simulation tell whether a residual-stress field helps or harms a crack in a brittle solid? Opened on the 2026-12-30 ingest of @sources/arxiv-2612.43973-residual-stress-shielding-in-brittle-fracture-a.md.

## Narrative

Residual stress is common in processed brittle parts: welds, coatings, composites, and additive-manufacturing processes all leave self-equilibrated stress behind. The common rule of thumb is "compression is good, tension is bad". The source rejects that rule. Because a traction-free body must balance force and moment, a compressive zone comes with a tensile zone somewhere else. What matters is where the stress sits relative to the crack that is extending.

The paper defines a **shielding index S** from a variational phase-field model. Residual stress enters as a prescribed eigenstrain. At a fixed fracture state, a diffuse virtual crack extension is applied twice: once with the residual field and once without it. The difference in configurational driving force, normalised, is S. S < 0 means shielding (the residual field lowers the crack-driving force), S ≈ 0 means neutral, and S > 0 means anti-shielding. S is a state-dependent quantity for a chosen extension mode, not a fixed label on the stress field.

Three numerical examples show the pattern. A single-edge-cracked plate gives opposite load responses when the eigenstrain sign flips. A weld-like state on an L-shaped panel raises the peak reaction from 16.178 kN to 17.167 kN and is anti-shielding through most of the weld region. A notched beam with an inclusion mismatch flips its sign as the crack passes through. In all cases, translating the same field moves where the interaction acts.

**Why it is on this page, and its limits.** The paper has no additive-manufacturing specimen, no printer, and no FDM content. It names additive manufacturing once, as one process whose residual stress can cause cracking, warping, or strength loss. It is filed as background for the day a page here covers warping or cracking of printed brittle parts. It is not a design guide for FDM parts, and it gives no print settings. [TENTATIVE — one source]

## Snippets

> "The central physical insight is that shielding depends on the spatial interaction between the equilibrated residual state and the sensitivity to a prescribed virtual crack extension." [Source: arxiv-2612.43973-residual-stress-shielding-in-brittle-fracture-a.pdf p.3]

> "The central physical implication is that compression is not intrinsically beneficial and tension is not intrinsically detrimental." [Source: arxiv-2612.43973-residual-stress-shielding-in-brittle-fracture-a.pdf p.35]
