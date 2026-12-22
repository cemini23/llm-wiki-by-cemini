---
title: "Group-differential refusal and the plausibility gap in public statistics"
type: concept
related:
  - sources/arxiv-2612.34578-plausible-but-wrong-a-statistical-evaluation-of.md
  - concepts/refusal-persistence-and-its-cost.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: when an LLM answers a factual public-statistics query, does its willingness to answer differ by social group, and does removing refusal improve accuracy? Primary source: @sources/arxiv-2612.34578-plausible-but-wrong-a-statistical-evaluation-of.md.

## Narrative

The paper tests four GPT models (GPT-4 Turbo, GPT-4o, GPT-5 chat, GPT-5.1) on educational-attainment distributions for national and foreign citizens aged 25–54. The task covers 34 European countries for 2020–2023, both sexes, and three ISCED 2011 categories. There are 544 query configurations, 447 with complete Eurostat references, and 10 repeats per configuration. `[Source: arxiv-2612.34578 p.4–5]`

**Plausible form is not accuracy.** All four models keep a high cosine similarity to the Eurostat vector (> 0.93) while missing the values by 10.36–14.32 percentage points RMSE and 11.88–16.37 points TVD. The AWGN baseline has RMSE 0.99 and TVD 1.21. The authors call this an output-level analog of the illusion of competence. `[Source: arxiv-2612.34578 p.6]`

**Refusal is uneven, then disappears.** GPT-4 Turbo gives explicit non-answers for 77.5% of responses: 91.0% for foreign citizens versus 64.1% for nationals. GPT-4o gives 29.6% overall: 45.9% foreign versus 13.4% national, a 3.4× ratio. GPT-5 chat and GPT-5.1 give 0.0% non-answers. The error remains and is larger for foreign citizens (GPT-5.1 RMSE 13.65 versus 7.02 pp). Eliminating refusal replaces abstention with fabricated values; it does not close the factual gap. `[Source: arxiv-2612.34578 p.1, p.6–7]`

**Why it belongs here.** It extends @concepts/refusal-persistence-and-its-cost.md to structured factual queries. Measure refusal and factual error together, and split both by the group named in the query. A safety filter that withholds statistics about one group denies access; a model that invents those statistics supplies false evidence.

**Limits.** Single source, four GPT models, one statistic, one zero-shot prompt, no RAG or agent. The group differences are descriptive; the paper does not identify a mechanism. `[Source: arxiv-2612.34578 p.9]`
