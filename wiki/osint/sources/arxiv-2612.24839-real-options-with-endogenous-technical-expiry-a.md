---
title: "Real options with endogenous technical expiry: a hybrid numerical approach to LPG conversion (arXiv 2612.24839)"
type: source
related:
  - concepts/real-options-technical-expiry-renewal.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Real options with endogenous technical expiry: a hybrid numerical approach to LPG conversion |
| Authors | Andrea Molent (Università degli Studi di Udine) |
| Type | Preprint, arXiv 2612.24839v1 [q-fin.CP] |
| arXiv | 2612.24839, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf` |
| URL | https://arxiv.org/abs/2612.24839 |
| Pages | 65 |
| Read status | read |

## Narrative

The paper studies a finite-horizon real-options problem where the initial investment date also fixes when installed equipment expires and must be renewed. It models active installations by absolute expiry date, giving a cohort-based dynamic programme with one irreversible entry, permanent cessation, and renewal only at technical expiry. It shows value functions are monotone and convex in fuel prices, derives a recursion for the loss from expiry, and gives a counterexample to a single-threshold entry region. [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf pp.1-2]

**Numerical method.** A positive hybrid tree/PDE-FFT method combines nonnegative moment matching for integrated variance, a conditional spectral kernel for correlated fuel prices, integrated-variance cubature and stochastic discounting. The author proves local consistency, Bellman stability, and a conditional convergence result for a fixed decision calendar. Accuracy uses independent payoff benchmarks, grid refinement, and action-specific primal-dual bounds. [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf pp.1-2]

**Application: petrol-to-LPG vehicle conversion.** Uses an empirically motivated stochastic-volatility model with explicit taxes and equipment replacement costs. At the reference state (petrol EUR 2.0191122/litre, LPG EUR 0.784338/litre), immediate conversion is optimal in all ten scenarios where renewal is allowed. At 7,500 km/year, extending the horizon from 10 to 20 years raises the value from EUR 2,308 to EUR 6,101, while the advantage of immediate entry falls from EUR 368 to EUR 353. At LPG EUR 0.80/litre, the petrol-price entry crossing rises from about EUR 1.685/litre at year 0 to EUR 1.878/litre at year 10. Raising replacement cost from EUR 500 to EUR 900 lifts the year-10 crossing from EUR 1.373 to EUR 1.477/litre. [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf pp.22-25]

**Limits.** The author states that some local CIR diagnostics miss the original tolerance and one intermediate-grid value lies outside its nominal enclosure. Economic results assume zero energy-risk premium, full information, fixed nominal excises, exogenous mileage, and deterministic retirement. Model uncertainty is much larger than grid-refinement changes. [TENTATIVE] Single-author numerics; replication package on Zenodo. [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf pp.28-29]

**Fit.** New concept `@concepts/real-options-technical-expiry-renewal.md`. This is energy-project valuation methodology, not a trading signal or a wiki-wide core topic.

## Snippets

> "We represent active installations by their absolute expiry dates and derive a cohort-based dynamic programme." [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf p.1]

> "It also shows that the optimal entry region need not have a single-threshold form." [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf p.1]

> "At 7,500 km per year, extending the horizon from 10 to 20 years increases the value from EUR 2,308 to EUR 6,101. However, the advantage of immediate entry falls from EUR 368 to EUR 353." [Source: arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.pdf p.23]
