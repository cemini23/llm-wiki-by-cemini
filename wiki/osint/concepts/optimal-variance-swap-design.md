---
title: Optimal variance swap design — choosing the convex contract function
type: concept
related:
  - sources/arxiv-2612.33918-optimal-variance-swaps.md
  - concepts/variance-option-short-maturity-asymptotics.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: which generalized variance swap has the highest Sharpe ratio, and where should the investor concentrate variance exposure?

From Luzzi, Schneider and Sen (USI Lugano / Swiss Finance Institute; HKUST, arXiv 2612.33918, 21 December 2026). Source: `@sources/arxiv-2612.33918-optimal-variance-swaps.md`.

## Narrative

A generalized variance swap is set by one convex contract function. That function determines both the option-strip weights and the dynamic delta hedge in the forward. Conventional variance swaps and the VIX contract allocate variance exposure according to realised-variance measurement, not according to the compensation for bearing it.

The paper poses contract design as an investment problem: project the unit payoff onto the closed convex cone of attainable variance swap payoffs, which maximises the Sharpe ratio. It estimates the contract nonparametrically in a Sobolev reproducing-kernel Hilbert space and enforces convexity on a finite grid with a quadratic program. Finite-sample bounds separate estimation, regularisation and discretisation error, and consistency holds even when no contract attains the optimum.

Empirical results on S&P 500 index options from September 1997 to December 2023: out of sample from August 2009, the estimated monthly long contract has an annualized Sharpe ratio of 0.81, against -0.41 for VIX and -0.38 for SVIX. Linear market exposure explains only 0.17 of the Sharpe ratio, and gains survive transaction costs and alternative designs. Gains accrue to the buyer; the seller shows no significant improvement, and the quarterly long result depends on COVID-19. The contract concentrates exposure in calls just above the forward while retaining some crash protection, and has lower excess kurtosis than VIX despite 3x the maximal normalized curvature.

Limit: authors' own backtest on one dataset. [TENTATIVE] It challenges the view that the negative variance risk premium is intrinsic to buying variance; the instrument design matters. See `@concepts/variance-option-short-maturity-asymptotics.md` for variance-option pricing theory.
