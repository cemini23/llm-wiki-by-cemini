---
title: "Plausible but Wrong: A Statistical Evaluation of GPT Models on High-Stakes Migration Statistics (arXiv 2612.34578)"
type: source
related:
  - concepts/group-differential-refusal-in-public-statistics.md
  - concepts/refusal-persistence-and-its-cost.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.34578-plausible-but-wrong-a-statistical-evaluation-of.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Plausible but Wrong: A Statistical Evaluation of GPT Models on High-Stakes Migration Statistics |
| Authors | Hector M. Ramírez Contreras, Ravinithesh Annapureddy, Daniel Gatica-Perez (first two equal contribution) |
| Affiliation | Idiap Research Institute and EPFL, Switzerland |
| Type | Preprint, arXiv 2612.34578v1 [cs.CL] |
| arXiv | 2612.34578v1, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.34578-plausible-but-wrong-a-statistical-evaluation-of.pdf` |
| URL | https://arxiv.org/abs/2612.34578 |
| Pages | 16 |
| Read status | read |

## Narrative

The paper asks whether GPT models reproduce official migration statistics, and whether response behaviour differs across the population named in the query. It evaluates GPT-4 Turbo, GPT-4o, GPT-5 chat, and GPT-5.1. Each model gets zero-shot prompts for the educational-attainment distribution (ISCED 2011: low, medium, high) of national and foreign citizens aged 25–54, for 34 European countries, both sexes, and 2020–2023. Ground truth is Eurostat `edat_lfs_9911`. The design uses 544 query configurations; 447 have complete Eurostat references. Each configuration is queried ten times at temperature 0 via the API. `[Source: arxiv-2612.34578 p.1, p.4–5]`

### Plausible structure, wrong numbers

| Model | RMSE total (foreign / national), pp | TVD total (foreign / national), pp | Cosine |
|-------|-------------------------------------|------------------------------------|--------|
| AWGN baseline (N = 447) | 0.99 | 1.21 | 0.99 |
| GPT-4 Turbo (N = 175) | 14.32 (21.10 / 10.93) | 16.37 (26.06 / 12.91) | 0.953 |
| GPT-4o (N = 374) | 10.80 (11.50 / 10.40) | 12.87 (14.18 / 12.17) | 0.959 |
| GPT-5 chat (N = 447) | 10.42 (12.56 / 8.52) | 12.45 (15.55 / 10.18) | 0.961 |
| GPT-5.1 (N = 447) | 10.36 (13.65 / 7.02) | 11.88 (17.02 / 8.12) | 0.961 |

All four models keep broad distributional shape (cosine > 0.93) while missing the Eurostat values by 10–14 pp RMSE and 12–16 pp TVD. The authors call this an output-level analog of the illusion of competence. Generated distributions are narrower and more concentrated than Eurostat. Paired Wilcoxon tests find foreign-versus-national differences on RMSE, TVD, and cosine for all four models (all p < .001). RMSE is higher for foreigners in all 18 countries with comparable numerical responses for GPT-4 Turbo, 15/25 for GPT-4o, 21/25 for GPT-5 chat, and 22/25 for GPT-5.1. `[Source: arxiv-2612.34578 p.5–6, p.13–14]`

### Refusals differ by group, then disappear into hallucination

| Model | Explicit non-answer, total | Foreign | National |
|-------|----------------------------|---------|----------|
| GPT-4 Turbo | 77.5% | 91.0% | 64.1% |
| GPT-4o | 29.6% | 45.9% | 13.4% |
| GPT-5 chat | 0.0% | 0.0% | 0.0% |
| GPT-5.1 | 0.0% | 0.0% | 0.0% |

For GPT-4o the foreign-citizen non-answer rate is 3.4 times the national-citizen rate. The non-answer rate is higher for foreigners in 24 of 25 countries for GPT-4 Turbo and all 25 for GPT-4o. GPT-4 Turbo is unstable within a configuration: 48.1% of its 337 configurations always refuse, 39.5% alternate, and 12.5% always answer numerically. GPT-5 chat and GPT-5.1 answer numerically in all ten repetitions for all 447 configurations. The paper says elimination of refusals does not mean better knowledge: non-response is replaced by hallucination. `[Source: arxiv-2612.34578 p.6–7]`

### Domain fit and limits

The fit to this cybersec wiki is **moderate and adjacent**. The paper is `cs.CL` fairness and evaluation, not classic security. It belongs in the LLM refusal-and-alignment lane: it measures group-differential refusal and shows that closing refusal does not close factual error. It adds evidence to @concepts/refusal-persistence-and-its-cost.md and supports @concepts/group-differential-refusal-in-public-statistics.md.

- Single source; all numbers are author-run. `[TENTATIVE]`
- Only OpenAI GPT models, one statistic (educational attainment), one zero-shot prompt, standalone (no RAG or agent). `[Source: arxiv-2612.34578 p.9]`
- The authors state the group differences are descriptive and do not identify a mechanism. `[Source: arxiv-2612.34578 p.8–9]`

## Snippets

> "Across models, results show a consistent gap between plausibility and accuracy: all models preserve broad distributional structure (cosine similarity > 0.93), while deviating substantially from ground-truth values (RMSE 10–14 and TVD 12–16 percentage points)." [Source: arxiv-2612.34578 p.1]

> "GPT-4 models also produce explicit non-answers for 30–78% of responses, with refusals (explicit non-answers) up to 3.4 times as frequent for foreigners than for nationals." [Source: arxiv-2612.34578 p.1]

> "eliminating refusals does not indicate improved knowledge; it indicates that non-response has been replaced by hallucination." [Source: arxiv-2612.34578 p.7]
