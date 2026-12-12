---
title: AIGC degradation synthesis and document authenticity
type: concept
related:
  - sources/arxiv-realhdr-aigc-degradation-synthesis-2612-17201.md
updated: 2026-12-12
maturity: draft
---

## Raw Concept

Question this page answers: what does AIGC-based degradation synthesis mean for assessing the authenticity of document and text imagery? Raised by one source (arXiv 2612.17201), a historical-document restoration paper.

## Narrative

Commercial AIGC editors can now add realistic physical damage to an image of text. The RealHDR paper applies **Nano Banana Pro** to clean scans and produces water damage, paper loss, cracks, oxidation and other degradations that match the color distribution of real aged manuscripts far better than rule-based synthesis. It reports a 47.7% FID reduction over rule-based degradation. [Source: sources/arxiv-realhdr-aigc-degradation-synthesis-2612-17201.md]

For OSINT work, the useful part is not the restoration model. It is the failure record. The authors state that a generated degradation can look real and still change the underlying content. They detect three failure modes with separate checks: moved, scaled or rewritten characters (OCR plus RANSAC), global color drift (tile-level LAB ΔE), and pixel misalignment against the clean source.

The lesson for authenticity triage is a working rule:

1. Visual realism is not evidence of content preservation. An edit can pass a realism check and fail a text check.
2. A degradation claim needs two independent checks: one for appearance, one for text and geometry.
3. The tooling to make the edit is public and commercial. The tooling to verify it is separate.

### Scope limit

This page rests on one paper by its authors. The paper measures its own pipeline. No third party has replicated the numbers on 2026-12-12. Treat the failure modes as plausible and measured; treat the exact figures as `[TENTATIVE]`.

The image-generation method detail belongs in `@image-gen-wiki`. Related synthetic-media risk is covered in `@image-gen-wiki/concepts/generative-ai-era-deepfake-landscape.md`.
