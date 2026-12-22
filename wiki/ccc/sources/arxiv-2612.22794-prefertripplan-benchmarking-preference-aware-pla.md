---
title: "PreferTripPlan: Benchmarking Preference-Aware Planning with LLMs (arXiv 2612.22794)"
type: source
related:
  - concepts/preference-aware-long-horizon-planning.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | PREFERTRIPPLAN: Benchmarking Preference-Aware Planning with LLMs |
| Authors | Md Imbesat Hassan Rizvi, Subhabrata Dutta, Xiaodan Zhu, Iryna Gurevych |
| Affiliation | UKP Lab, TU Darmstadt and ATHENE; Queen's University |
| Type | Preprint, arXiv:2612.22794v1 [cs.AI] |
| arXiv | 2612.22794, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.pdf` |
| URL | https://arxiv.org/abs/2612.22794 |
| Pages | 19 |
| Read status | read |

## Narrative

### What the paper is

PreferTripPlan is a benchmark for structured preference reasoning over multi-day, multi-city travel plans [Source: arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.pdf p.1]. It covers eight structural preference paradigms (composition, priority, trade-offs, contextual scope, optimization, temporal ordering and others). Queries are paired with long-term user profiles that can deliberately diverge from the current request.

### Method

- Structure-aware evaluation diagnoses satisfaction of each preference component.
- It tests five LLMs, plus an agentic retrieval-and-repair harness using a verifier feedback loop.
- The harness compiles constraints and preferences into Python checks, then runs retrieval, plan construction and verification/repair (at most 5 rounds). It has 7 database tools, 2 pool tools and 4 other tools [p.18].
- Test split has 225 tasks; test-large has 1,000.

### Key results

- The best model, Qwen-3.8-27B, reaches **20.9% PreferPlan-PR on test** and 21.1% on test-large [p.7].
- Adding the agentic retrieval-and-repair loop raises the same model to **31.1%** [p.11].
- Models show profile bias and specification gaming. Trivial satisfaction is inflated by **35-48 percentage points** [p.11].
- Temporal preferences are hardest and lexicographic easiest, with about a 19-point gap for GPT-5.6-terra [p.7].
- Delivery rate is near-saturated (about 100%); the bottleneck is plan content [p.7].

### Why it matters and where it belongs

This is a ccc planning-evaluation source for the new concept @concepts/preference-aware-long-horizon-planning.md. It is a useful case where a benchmark shows that verifier feedback plus an agentic repair loop improves long-horizon plans, and where the benchmark itself exposes gaming. Author-only numbers are [TENTATIVE].

### Limits

The benchmark inherits TravelPlanner's English-only, closed-sandbox design and U.S. city scope. Hard-constraint and commonsense evaluators reflect the original authors' consensus [p.11].

## Snippets

> "Across 5 LLMs, the best performing model achieves 20.9% preference-compliant plans under direct planning on test set, whereas equipping the same model with an agentic retrieval-and-repair loop using verifier feedback raises this to 31.1%." [Source: arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.pdf p.1]

> "Models favour historical profiles over conflicting queries, neglect lower-priority criteria despite their joint satisfiability, and evade conditional triggers under profile–query deviations, inflating trivial satisfaction by 35–48 percentage points." [Source: ... p.11]

> "Qwen-3.8-27B attains the highest PreferPlan-PR (20.9/21.1% on test/test-large)" [Source: ... p.7]
