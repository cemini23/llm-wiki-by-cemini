---
title: Survey timing audit, white-space prediction, and living domain genealogies (SciLineage)
type: concept
related:
  - sources/arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.md
  - concepts/autosci-research-lifecycle-memory.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: when should a new survey be written, which emerging topics are undersurveyed, and how can a domain taxonomy stay stable as the literature changes?

From Haoyang Su (arXiv 2612.24627, 15 December 2026). Source: `@sources/arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.md`.

## Narrative

Static literature reviews assume a topic is already fixed. SCILINEAGE operates one level above an individual review. At the macro level it discovers and names emerging domains from open scholarly structure: bibliographic coupling, researcher migration, survey coverage, and ecosystem activity such as HuggingFace or GitHub release velocity. At the micro level it maintains a living domain genealogy. It extracts epistemic triples from full manuscripts, splits leaves with a gate, and links shared principles across branches by retroactive lifting. Synchronized survey views are then compiled with verbatim attribution.

The timing evidence is stark. Across 107,998 OpenAlex AI papers from December 2025 through November 2026, 76.7% of one-month-old papers and 42.7% of four-month-old papers have zero citations, while bottleneck markers stay visible in titles and abstracts. Across 3,200 AI surveys, a survey indexes only 9.69% of the top-40 active frontier references at publication, drops 34.3% in one month, and decays 44.0% by nine months.

White-space prediction links structural signals. Raw publication volume scores 0.224 NDCG@10, citation ranking 0.412, and the combined framework 0.745 balanced and 0.851 with migration emphasis. Author migration is the strongest single leading signal. The paper reports that nascent domains are detected months ahead of survey waves.

Limits: coarse disciplinary labels, incomplete full text for older papers, and a single LLM judge for the blinded taxonomy evaluation. [TENTATIVE] The backtest numbers are the author's own. The page connects to `@concepts/autosci-research-lifecycle-memory.md` on research-workflow memory, though the topic is literature synthesis rather than agent memory.
