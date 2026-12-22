---
title: Arbitrage-free Bachelier SSVI surfaces and their link to Normal SABR
type: concept
related:
  - sources/arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.md
  - concepts/sabr-explosive-diffusion-representation.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: what is the correct no-arbitrage parameterization of a normal (Bachelier) implied-volatility surface for interest-rate and spread options, and how does it map to Normal SABR?

From Fabien Le Floc'h (arXiv 2612.34912, 21 December 2026). Source: `@sources/arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.md`.

## Narrative

In interest-rate markets, options are quoted in Bachelier (normal) volatility, not Black-Scholes. The standard smile model is SABR, usually with Hagan's asymptotic formula, which can produce negative densities at low strikes and long maturities. The Black-Scholes SSVI parameterization has explicit no-arbitrage bounds; the paper constructs the Bachelier analogue.

The paper shows that linear normal-volatility wings imply a defective density, so taking the SSVI hyperbola directly in normal volatility is arbitrageable. It derives the Bachelier butterfly function and moment formulas linking wing growth to the tails of the underlying. The large-maturity limit of Normal Heston gives the SSVI hyperbola in normal total variance. Its butterfly condition is θφ²(1+|ρ|) ≤ 8, twice as wide as Black-Scholes, and there is no Lee-bound analogue. A scale-invariant backbone is free of static arbitrage at all maturities.

It also introduces q-Bachelier SSVI with wings growing like |x|^q for q in [1/2, 1), closed-form butterfly bounds, and a log-damped variant matching Normal SABR's |x|/ln|x| wings. Closed-form maps from Normal SABR parameters give a simpler formula than Hagan's, more accurate at large ν²T, and never negative densities.

Calibration to EUR and GBP 10Y swaptions on 11 March 2020: all-27-expiry RMSE is 1.06/2.27 bps for Normal SABR, 0.99/1.86 for q-bSSVI, and 1.43/1.95 for q-beSSVI. Caveat: single date, vendor quotes, SABR-generated far wings. [TENTATIVE] Shows how to parameterize normal-vol surfaces without negative densities. See `@concepts/sabr-explosive-diffusion-representation.md` for exact SABR distributions.
