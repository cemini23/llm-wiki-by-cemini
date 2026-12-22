---
title: Gaussian field theory and intrinsic metric of the implied-volatility surface
type: concept
related:
  - sources/arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.md
  - concepts/option-surface-vs-stock-price.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how do all strikes and maturities on one option surface move together, and can their full correlation matrix be described by a few geometric parameters?

From Le Coz, Ioselevich and Bouchaud (Capital Fund Management, arXiv 2612.25552, 15 December 2026). Source: `@sources/arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.md`.

## Narrative

The paper treats the implied-volatility surface as an elastic sheet that deforms daily. The quantity modelled is the correlation tensor of daily implied-volatility changes, with a maturity and a strike on each leg. Factor models compress this tensor to a few risk factors and leave riskless combinations. The field model instead gives the covariance full rank, so no combination of listed options is riskless.

The surface is modelled as a stiff Gaussian field driven by white noise on a grid of maturity and volatility-normalized log-moneyness. Five parameters set two stiffnesses, a time-distortion scale, a strike-coordinate deformation, and the angle between the maturity and strike axes. The operator is the Laplace-Beltrami operator of an intrinsic metric on that plane. There is no boundary condition at the short end.

Calibrated on 14 liquid underlyings over 2012-2026, the model reproduces 11,628 distinct pairwise correlations of the 153-node surface with 1.3% typical error (1.0% on six equity indices/ETFs, 1.6% FX, 1.5% other commodities; 1.5% mean over 14). Natural gas is the exception at 3.6% because of seasonality. Parameters are stable to 17-25% over three-year windows, and correlation lengths vary by 1.8x along maturity and 1.5x along strike across underlyings.

The same parameters reproduce three untouched stylized facts: elastic-membrane principal modes, power-law eigenvalue decay (r^-2.3 model vs r^-2.4 data), and power-law ridge curvature. Use it for covariance-aware surface risk, not as a pricing model. [TENTATIVE] Authors' own fit statistics.
