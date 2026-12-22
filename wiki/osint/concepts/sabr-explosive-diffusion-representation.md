---
title: SABR as an explosive one-dimensional diffusion — explicit distribution and Rao-Blackwellized pricing
type: concept
maturity: draft
related:
  - sources/arxiv-explicit-distributional-representation-sabr-2611.40813.md
  - sources/arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.md
  - concepts/bachelier-ssvi-normal-sabr.md
  - concepts/options-derivatives.md
updated: 2026-12-22
---

## Raw Concept

Question this page answers: can the SABR asset-price distribution be written exactly, and does that help pricing?

From one arXiv preprint (Barski, Polaczyk, Wisniewolski, 2611.40813, 30 November 2026). This page records the method and what it changes. It gives no trading signal.

## Narrative

### The model and its difficulty

SABR:

```
dS_t = S_t^beta * Y_t dW_t
dY_t = alpha * Y_t dZ_t ,   corr(W,Z) = rho
```

`beta` puts the asset into the CEV class. `alpha` sets vol-of-vol. `rho` sets the skew. Hagan's asymptotic formula is the industry default but degrades at low strikes and can produce a non-positive implied density.

Exact distribution results existed only in slices: `rho = 0`; or lognormal `beta = 1` with `rho < 0`. A general representation was open.

### The reduction

The trick is to replace the two-dimensional system with a single auxiliary process that may explode. The distribution of that process, including its explosion time, is governed by the Karatzas-Ruf one-dimensional theory. Everything else follows:

1. Power transforms `E[S_t^p]` as a functional of the auxiliary process.
2. Inverting the transform gives an exact law for `S_t` as a functional of **two independent Brownian motions**.
3. European call prices become a **Black-Scholes mixture**: integrate the BS formula against the law of the residual random variable.
4. Simulation needs only the one-dimensional auxiliary diffusion. Conditioning the two-Brownian representation analytically (Rao-Blackwellization) removes the noise from one dimension.
5. Survival probabilities to the explosion time have closed forms in the uncorrelated case.

### Why the reduction is the useful part

Direct SABR simulation is biased near zero because `x -> x^beta` is not Lipschitz at zero for `beta` in `(0,1)`. Euler schemes and many finite-difference schemes are fragile there. A one-dimensional scheme avoids the singularity. `[TENTATIVE]` — the paper argues this; it does not benchmark against an Euler SABR pricer in the sections read.

### Position against neighbours

- **Hagan asymptotics** are fast and closed-form but only approximate, with known low-strike defects.
- **Exact CEV-plus-uncorrelated-vol solutions** cover only `rho = 0`.
- **This paper** covers general `rho` in law, but needs a one-dimensional simulation and an implementation.

In the wiki's own taxonomy, this is a pricing-method result of the kind filed alongside @concepts/local-stochastic-volatility-calibration.md and @concepts/option-surface-vs-stock-price.md. It does not change calibration logic. It offers a cleaner way to price and to test.

### What would make it usable here

A Python implementation of the one-dimensional Rao-Blackwellized scheme, checked against Hagan prices across a strike/vol grid, with the failure region at low strikes measured. `[OPEN QUESTION 2026-12-06]` No such check exists in this workspace.
