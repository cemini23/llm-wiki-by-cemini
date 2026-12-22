---
title: "AgenticDTCO: LLM-Guided Design–Technology Co-Optimization with Partial Cell Characterization and In-Loop Instance-Level Vt Assignment (arXiv 2612.34201)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
  - concepts/llm-as-closed-loop-controller.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AgenticDTCO: LLM-Guided Design–Technology Co-Optimization with Partial Cell Characterization and In-Loop Instance-Level Vt Assignment |
| Authors | Guoyao Cheng, Baokang Peng, Lining Zhang (corresponding), Runsheng Wang |
| Affiliation | School of Electronic and Computer Engineering, Peking University, Shenzhen; School of Integrated Circuits, Peking University, Beijing |
| Type | Preprint, arXiv:2612.34201v1 [cs.AR], 21 Dec 2026 |
| arXiv id / date | 2612.34201v1, 2026-12-21 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf` |
| URL | https://arxiv.org/abs/2612.34201 |
| Pages | 7 |
| Read status | read (abstract, introduction, results, conclusion) |

## Narrative

AgenticDTCO is an LLM-guided design–technology co-optimization (DTCO) framework for semiconductor standard-cell and system design. One DTCO candidate needs a full cell-library characterization plus routed-system evaluation, about **1 h of tool time** even for a small design `[Source: arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf p.1]`. Earlier searches use preset rules and assign threshold voltages (Vt) only after the technology search. AgenticDTCO puts an **LLM controller** in every round to choose which candidates to probe, which cell libraries to complete, and which designs to evaluate.

**Method.** Two parts: (1) *partial cell characterization* probes two cells of the 26-cell library and corrects the surrogate prediction before the library is complete; (2) *in-loop instance-level Vt (iVt) assignment* builds mixed-Vt variants of evaluated designs and lets them compete with new technology settings in the same search. Experiments use an **ASAP7 8×8 MAC array**. The default controller is gpt-6.1-sol with high reasoning effort `[Source: ... p.4]`.

**Key results** (hypervolume, HV, ×10⁻³; three seeds):

- Technology-only, 90 system evals: AgenticDTCO **5.578** vs fixed policy 5.196 (+7.4%) vs Surrogate DE 5.034. That is 4.1% above Surrogate DE at **300** evals, with 70.0% fewer system evaluations and 75.0% fewer cell characterizations `[Source: ... p.5]`.
- Joint search, 30 evals: AgenticDTCO **8.866** vs fixed policy 6.755 (+31.3%) vs sequential flow 6.918. At 90 evals: **9.461** vs 8.881 vs 7.421 `[Source: ... p.4, p.6]`.
- With 30 evals, AgenticDTCO nearly matches the fixed policy at 90 (8.866 vs 8.881), with **67.9% fewer cell characterizations** and **71.4% less total time** (26.18 h vs 91.65 h) `[Source: ... p.5]`.
- In-loop iVt adds **+12.6%** HV over the sequential flow at 90 evals. The joint search beats the sequential flow by **28.2%** at 30 evals and **27.5%** at 90 `[Source: ... p.5, p.6]`.
- Probing two cells cuts power/period prediction MAPE from **1.60% / 1.14%** to **0.15% / 0.17%** in the 30-eval budget, close to full-library error (0.04% / 0.12%) `[Source: ... p.5]`.
- **42%** of final Pareto-front points come from candidates with zero initial predicted gain (58% of exclusive HV); the fixed policy gets zero. LLM cost: $2.14 per run for gpt-6.1-sol, $0.12 for gpt-6-luna (HV 8.427, +24.8% over fixed) `[Source: ... p.6]`.

**SEO relevance — none.** This is an EDA/hardware paper: standard-cell library characterization, device technology parameters, and chip power/period trade-offs. It has no SERP, crawl, ranking, citation, or content-marketing surface. The LLM-controller pattern echoes @concepts/llm-as-closed-loop-controller.md, but the domain is chip design. Filed as overflow via @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — single design (ASAP7 8×8 MAC array), one EDA flow, three seeds; the authors state future work will extend to more designs and nodes.

## Snippets

> "We therefore present AgenticDTCO, in which a large language model controller decides in every round which candidates to probe, which cell libraries to complete, and which designs to evaluate." [Source: arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf p.1]

> "On an ASAP7 multiply–accumulate array, AgenticDTCO with 30 system evaluations nearly matches the hypervolume that the same loop with preset rules reaches with 90, with 71.4% less total time, and exceeds a sequential flow with post-search Vt assignment by 28.2%." [Source: arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf p.1]

> "AgenticDTCO therefore builds variants during the search and lets them compete with new settings." [Source: arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf p.4]

> "The controller can also analyze and select candidates whose initial predicted HV gain is zero." [Source: arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.pdf p.6]
