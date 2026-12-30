---
title: LLM influence on research tool selection — excess use without a recent origin
type: concept
related:
  - sources/arxiv-2612.37726-is-holm-correction-the-new-delve-tracing-ai-infl.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: can you detect LLM influence on research from the tools a paper uses, not from its wording?

From "Is Holm Correction the New 'Delve'?" (arXiv 2612.37726), an analysis of 98,657 ICLR submissions from 2017 to 2027.

## Narrative

Keyword spikes ("delve") detect AI help with prose. This paper moves the same excess-frequency logic to the set of technical tools each paper's method uses.

The method has three steps:

1. Extract a structured idea (problem, method, evaluation) per paper; treat the method as a list of tools.
2. Compare observed tool frequency with a linear-extrapolation counterfactual. Excess gap δ measures absolute lift; excess ratio r measures relative lift. A tool is an "excess tool" if δ > 0.004 or the lower two-standard-error bound of r exceeds 2.
3. Check citation overlap. If most papers using a tool cite the same recent base paper, a research trend explains the spike. If not, the tool has no attributable recent origin.

The 2027 ICLR cycle differs from every earlier year. For 2019–2026, only 1 of 88 excess tools lacked a recent shared origin; in 2027 the count is 28 of 94 (30%). Sixteen of those 28 are old statistical procedures. Holm correction rose 19-fold, to 1,489 papers, and bootstrap confidence intervals rose 10-fold to over 5,600.

Two caveats stay pinned to the claim. The link to LLM recommendation is an inference from citation absence, not observed chat logs. And the authors note that inferential-statistics reporting rose 3.4× overall, so the spike sits inside a broader shift in evaluation practice.

For research-method auditing, the reusable test is: a sudden tool spike with no shared recent reference is a candidate AI-suggested tool, and its role in the paper must be classified as core, minor, or evaluation-only.
