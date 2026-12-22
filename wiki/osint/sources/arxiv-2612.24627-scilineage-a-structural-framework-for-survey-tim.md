---
title: "SCILINEAGE, a Structural Framework for Survey Timing Audit, White Space Prediction, and Living Domain Genealogies (arXiv 2612.24627)"
type: source
related:
  - concepts/sci-lineage-survey-timing-audit.md
  - concepts/autosci-research-lifecycle-memory.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SCILINEAGE, a Structural Framework for Survey Timing Audit, White Space Prediction, and Living Domain Genealogies |
| Authors | Haoyang Su (Frontier Discovery, Survey Lifecycle Auditing, and Living Domain Genealogies) |
| Type | Technical report / preprint, arXiv 2612.24627v1 [cs.AI] |
| arXiv | 2612.24627, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf` |
| URL | https://arxiv.org/abs/2612.24627 |
| Pages | 22 |
| Read status | read |

## Narrative

SCILINEAGE is a meta-level framework that sits above individual surveys. It has two layers: (1) macro frontier discovery from open scholarly structure (bibliographic coupling, researcher migration, survey coverage, ecosystem activity), with unconstrained naming of emerging domains; and (2) a living domain genealogy that extracts epistemic triples from full manuscripts, splits leaves locally, and lifts shared principles across branches. It also compiles synchronized survey views with verbatim attribution. [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf pp.1-2]

**Evaluation corpora.** 107,998 OpenAlex AI papers (Dec 2025-Nov 2026), 3,200 AI surveys (2023-2026, 52 topics), 12,000 citation/author-linked papers (45 topics, 15 white spaces), historical 2021-2023 archive (11,432 arXiv CS/AI preprints, 4,126 surveys), 12-month replays over 892 streamed papers, and 144 preprints from Nov-Dec 2026. [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf p.8]

**Timing audit.** 76.7% of one-month-old papers and 42.7% of four-month-old papers have zero citations, while bottleneck markers in titles/abstracts are immediately observable. Among 3,200 surveys, a static survey indexes only 9.69% of the top-40 active frontier references in its publication month, drops 34.3% after one month, and decays 44.0% after nine months (to 5.43%). [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf p.9]

**White-space prediction.** On the H1-to-H2 split, raw publication volume gets NDCG@10 0.224, citation rank 0.412, and SciLineage 0.745 balanced / 0.851 in the migration-focused setting (P@5 = 1.00 in the sensitivity plot). Author migration is the strongest single leading indicator. [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf pp.9-10]

**Limits.** Coarse disciplinary labels; older archival full texts are incomplete; blinded evaluation uses a single frontier LLM judge. Performance numbers are the author's own backtests. [TENTATIVE] [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf p.16]

**Fit.** New concept `@concepts/sci-lineage-survey-timing-audit.md`. It relates to research-workflow memory on `@concepts/autosci-research-lifecycle-memory.md`, but is about literature synthesis rather than agent memory.

## Snippets

> "Across historical backtests, contemporary streams, and recent benchmarks, nascent domains are detected months ahead of survey waves." [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf p.1]

> "Over three quarters of one-month-old papers (76.7%) and 42.7% of four-month-old papers have zero citations" [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf p.8]

> "even in its publication month, a static survey indexes only 9.69% of the top 40 active frontier references cited by concurrent papers in its topic, dropping by 34.3% within one month and decaying by 44.0% after nine months." [Source: arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.pdf p.9]
