---
title: "Optimal Variance Swaps (arXiv 2612.33918)"
type: source
related:
  - concepts/optimal-variance-swap-design.md
  - concepts/variance-option-short-maturity-asymptotics.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.33918-optimal-variance-swaps.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Optimal Variance Swaps |
| Authors | Emanuele Luzzi (USI Lugano; Swiss Finance Institute), Paul Schneider (USI Lugano; Swiss Finance Institute), Rohan Sen (HKUST Business School) |
| Type | Preprint, arXiv 2612.33918v1 [stat.ML] |
| arXiv | 2612.33918, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.33918-optimal-variance-swaps.pdf` |
| URL | https://arxiv.org/abs/2612.33918 |
| Pages | 82 |
| Read status | read |

## Narrative

The paper builds a nonparametric estimator of the generalized variance swap with maximal Sharpe ratio. A single convex contract function sets both the option-strip weights and the delta hedge, so the data choose where variance exposure accrues. The investment problem is a projection of the unit payoff onto the closed convex cone of attainable swap payoffs. [Source: arxiv-2612.33918-optimal-variance-swaps.pdf pp.1-2]

**Method.** The contract is estimated in a Sobolev reproducing kernel Hilbert space (RKHS), convexity is enforced on a finite grid via a quadratic program, and finite-sample bounds under temporal dependence separate estimation, regularization and discretization error. The estimator remains consistent even when no contract function attains the optimum. [Source: arxiv-2612.33918-optimal-variance-swaps.pdf pp.1-2]

**Empirical result (S&P 500 index options, Sept 1997-Dec 2023).** Out of sample from August 2009, the estimated monthly long contract earns an annualized Sharpe ratio of 0.81, against -0.41 for VIX and -0.38 for SVIX contracts. Linear market exposure explains only 0.17 of the Sharpe ratio; gains withstand option transaction costs, alternative estimation windows and retraining schedules. [Source: arxiv-2612.33918-optimal-variance-swaps.pdf pp.1,3]

**Asymmetry and details.** Gains accrue to the buyer of variance; for the seller there is no significant improvement, and the positive quarterly Sharpe ratio depends on the COVID-19 episode. The monthly long contract concentrates exposure in calls just above the forward while keeping some protection against severe declines. Despite 3x the maximal normalized curvature of the VIX contract, it transmits less variation and has lower excess kurtosis; capping curvature raises kurtosis and lowers performance. Gains persist with 30- or 60-minute rebalancing. [Source: arxiv-2612.33918-optimal-variance-swaps.pdf pp.1,3,31]

**Why it matters.** It challenges the view that a negative variance risk premium is intrinsic to buying variance; the traded instrument design matters. Useful for vol-premium structuring and SPX variance exposure. [TENTATIVE] Authors' own backtest from one dataset; not a live-trading result. [Source: arxiv-2612.33918-optimal-variance-swaps.pdf p.31]

**Fit.** New concept `@concepts/optimal-variance-swap-design.md`; related asymptotics page `@concepts/variance-option-short-maturity-asymptotics.md`.

## Snippets

> "In S&P 500 index options from 1997 to 2023, the gains accrue to the buyer of variance, and the monthly long contract earns an annualized out-of-sample Sharpe ratio of 0.81, against −0.41 for the VIX contract." [Source: arxiv-2612.33918-optimal-variance-swaps.pdf p.1]

> "Out of sample from August 2009, the estimated monthly contract for the buyer achieves an annualized Sharpe ratio of 0.81, compared with −0.41 and −0.38 for the VIX and SVIX contracts" [Source: arxiv-2612.33918-optimal-variance-swaps.pdf p.3]

> "The negative variance risk premium has long been regarded as a defining feature of equity index option markets. Our findings suggest that it depends critically on the instruments through which variance is traded" [Source: arxiv-2612.33918-optimal-variance-swaps.pdf p.31]
