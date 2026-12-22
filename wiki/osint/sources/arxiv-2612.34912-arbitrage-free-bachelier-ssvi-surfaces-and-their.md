---
title: "Arbitrage-free Bachelier SSVI surfaces and their connection to Normal SABR (arXiv 2612.34912)"
type: source
related:
  - concepts/bachelier-ssvi-normal-sabr.md
  - concepts/sabr-explosive-diffusion-representation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Arbitrage-free Bachelier SSVI surfaces and their connection to Normal SABR |
| Authors | Fabien Le Floc'h (Independent Researcher, France) |
| Type | Preprint, arXiv 2612.34912v1 [q-fin.PR] |
| arXiv | 2612.34912, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf` |
| URL | https://arxiv.org/abs/2612.34912 |
| Pages | 31 |
| Read status | read |

## Narrative

The paper constructs a Bachelier (normal) analogue of the SSVI implied-volatility parameterization, used to quote interest-rate options. The key point is that one cannot simply substitute normal for lognormal variables: linear normal-volatility wings imply a defective density. The author derives the Bachelier butterfly function and moment formulas linking the wings to the tails of the underlying. [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf pp.1-2]

**Main construction.** The large-maturity limit of the Normal Heston model yields the SSVI hyperbola in normal total variance. Its no-arbitrage conditions differ from Black-Scholes: the butterfly bound is θφ²(1+|ρ|) ≤ 8, twice as wide, and there is no analogue of the Lee bound. A scale-invariant backbone is free of static arbitrage at all maturities, and the admissible corridor of the maturity-dependent beSSVI widens with maturity. [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf pp.1-2,24]

**Steeper wings and Normal SABR.** q-Bachelier SSVI has wings growing like |x|^q with q ∈ [1/2, 1) and closed-form butterfly bounds; a log-damped variant reproduces the |x|/ln|x| wings of Normal SABR. Closed-form maps from Normal SABR parameters give a simpler formula than Hagan's, more accurate at large ν²T, and never producing a negative density. [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf pp.1-2,24]

**Empirical calibration (11 March 2020 EUR and GBP 10Y swaptions).** 27 expiries (1W to 50Y), 425 EUR and 459 GBP normal volatility quotes. All-27-expiry RMSE: Normal SABR 1.06 bps EUR / 2.27 bps GBP; independent bSSVI 3.52 / 2.17; q-bSSVI 0.99 / 1.86; sequential beSSVI 3.56 / 2.18; q-beSSVI (q* = 0.697 EUR, 0.684 GBP) 1.43 / 1.95. The author cautions that vendor quotes are SABR-generated in the far wings and come from a single date. [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf pp.20-22,24]

**Limits and fit.** The q-bSSVI closed-form bound for |ρ|<1 rests on numerical evidence, and maturity-corrected Normal SABR decay rates are an empirical choice. It is a surface-parameterization/pricing tool for rates and spread options, not a trade signal. [TENTATIVE] Single-date vendor quotes; author's own calibration. [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf p.24]

**Fit.** New concept `@concepts/bachelier-ssvi-normal-sabr.md`; adjacent to `@concepts/sabr-explosive-diffusion-representation.md`.

## Snippets

> "We construct an analogue of the SSVI implied volatility parameterization for the Bachelier (normal) model, used to quote interest-rate options." [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf p.1]

> "Its butterfly condition 𝜃𝜙2(1+ |𝜌|) ≤ 8 is twice as wide as in the Black–Scholes model and has no analogue of the Lee bound." [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf p.2]

> "Taking the SSVI hyperbola in normal total variance, rather than in normal volatility, gives a Bachelier parameterization with the properties that made SSVI useful in the Black–Scholes model." [Source: arxiv-2612.34912-arbitrage-free-bachelier-ssvi-surfaces-and-their.pdf p.24]
