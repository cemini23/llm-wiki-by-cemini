---
title: "Scientific image analysis agent harness"
type: concept
related:
  - sources/arxiv-2612.27086-braintrace-v2-benchmarking-vision-language-model.md
  - sources/arxiv-2612.30657-agentic-proofreading-for-live-cell-microscopy-tr.md
updated: 2026-12-22
maturity: draft
---

## Narrative

A scientific image analysis agent harness wraps a vision-language model with domain-specific tools, skills and verification rules. Two recent papers in this wiki show the same pattern in radiology and in live-cell microscopy.

BrainTRACE v2 evaluates brain MRI reading with 10,262 single-step questions and 35 multi-visit complete readings [Source: @sources/arxiv-2612.27086-braintrace-v2-benchmarking-vision-language-model.md]. It introduces BrainReader, a radiology harness with 18 specialist tools and 25 clinical reading skills. Giving a base agent 3D volumes and Python brings no significant first-reading gain for four of five frontier models. Adding BrainReader raises all five models by 21 to 26 points, and open-weight models then beat closed frontier VLMs [p.1].

Agentic Proofreading repairs live-cell tracking outputs with an agentic repair harness [Source: @sources/arxiv-2612.30657-agentic-proofreading-for-live-cell-microscopy-tr.md]. The VLM inspects morphology and trajectories, invokes SAM 2, and proposes mask, link or division edits. The harness verifies each edit before acceptance. A fine-tuned open-weight VLM reaches 72.2% target removal and 58.9% clean cases, recovering 83% of GPT-6.2 Sol's removals and 79% of its clean cases, with 30% fewer tool calls [p.8, p.9].

The shared lesson is that raw modality access and general code are not enough. The harness contributes the domain tools, the skill decomposition and the accept/reject gate. Both are domain-specific; the transferable part is harness design [TENTATIVE].
