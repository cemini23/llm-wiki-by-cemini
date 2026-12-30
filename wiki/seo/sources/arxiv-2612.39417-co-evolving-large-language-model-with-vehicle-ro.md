---
title: "Co-evolving Large Language Model with Vehicle Routing Solver: An LLM-Evolved Hybrid Genetic Search (arXiv 2612.39417)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Co-evolving Large Language Model with Vehicle Routing Solver: An LLM-Evolved Hybrid Genetic Search |
| Authors | Zihao Guo, Yiding Shi, Xia Jiang, Yaoxin Wu, Jie Gao, Andrea Araldo, Awais Hussain Sani, Nassima Ould-Ouali, Mounîm El-Yacoubi |
| Affiliation | Institut Polytechnique de Paris; Nanyang Technological University; Eindhoven University of Technology; Delft University of Technology; Hi! PARIS Center |
| Type | Preprint, arXiv:2612.39417v1 [cs.NE], 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf` |
| URL | https://arxiv.org/abs/2612.39417 |
| Pages | 38 |
| Read status | read (abstract, intro, main results, conclusion) |

## Narrative

EvoHGS co-evolves an LLM with a Hybrid Genetic Search (HGS) vehicle-routing solver. The LLM proposes C++ operator modifications for the HGS pipeline. A supervised fine-tuning stage on six VRP variants teaches the model to emit compilable modifications. A reinforcement-learning loop then updates the LLM from solver feedback (compilability, feasibility, objective). Candidate operators are generated, evaluated, selected, and refined as the pool and the model change together. The backbone is Qwen3-8B.

**Key results:**
- **Seen variants.** On six VRP variants (CVRP, OVRP, VRPB, VRPTW, VRPL, OVRPTW) at n = 100, 500, and 1000, EvoHGS beats the HGS-PyVRP baseline at the evolution scale (n = 100): CVRP gap **−0.16%**, OVRP **−0.13%**, VRPB **−0.11%**, VRPTW **−0.21%**, VRPL **−0.14%**, OVRPTW **−0.15%** (negative gap = improvement). [Source: arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf p.7]
- **Larger instances.** Gains shrink at n = 500 and n = 1000; the method stays close to HGS-PyVRP. [Source: arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf p.7]
- **Unseen variants.** Zero-shot transfer over ten unseen variants is mixed: single-task operators improve in most settings, and multi-task operators help more on variants without time windows. [Source: arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf p.34, p.35]
- **Runtime.** One-time SFT takes 8 h; an EvoHGS run averages **6.8 h**, against ReEvo at 7.5 h and OpenEvolve at 30.8 h. [Source: arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf p.7]

**SEO relevance — no SEO link.** This is a combinatorial optimization and operations-research paper (cs.NE). "Search" means genetic search over routing heuristics. It has no connection to local SEO, GBP, GEO/AEO, web design, or creator marketing.

**Limits.** Improvements over the baseline are small (fractions of one percent). `[TENTATIVE]` — author-reported, mean over three evolution runs.

## Snippets

> "Experiments on multiple VRP variants show that EvoHGS consistently outperforms the original HGS baseline at the scale used for evolution, remains competitive when the evolved operators are applied to larger instances, and demonstrates promising zero-shot generalization to unseen VRP variants." [Source: arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf p.1]

> "Aside from a one-time 8 h SFT overhead, an EvoHGS run requires an average of 6.8 h." [Source: arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.pdf p.7]
