---
title: "Option Pricing and Market Calibration of Merton-Garman Stochastic Volatility via Feynman Path Integrals and Neural Surrogates (2612.09638)"
type: source
related:
  - concepts/merton-garman-path-integral-pricing.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Option Pricing and Market Calibration of Merton–Garman Stochastic Volatility via Feynman Path Integrals and Neural Surrogates |
| Authors | Cláudia Nunes, Pedro Teigão (CEMAT, Instituto Superior Técnico, Lisbon) |
| Type | arXiv preprint, q-fin.MF |
| arXiv | 2612.09638v1, 6 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.09638-option-pricing-and-market-calibration-of-merton.pdf` |
| Pages | 33 |
| Read status | read |

## Narrative

The paper joins two ideas. The first is a semi-analytical price under the Merton–Garman stochastic volatility model, derived from a Hamiltonian formulation and Feynman path integrals. The second is a neural network that learns that pricing map, so calibration becomes cheap.

### The Merton–Garman model

The variance process is a CKLS-type diffusion:

```
dV = (λ + µV) dt + ξ V^α dR2
```

With `µ < 0` and `λ > 0` the process mean-reverts to `V* = -λ/µ`. The exponent `α` selects the family: `α = 0` gives Vasicek-type, `α = 1/2` gives CIR-type, and `α = 1` gives Dothan-type dynamics. The paper restricts to `α ∈ [1/2, 1]`, where the diffusion is well posed and the required moments are finite.

### The pricing method

The path integral integrates over the asset-price path in closed form. What remains is a lower-dimensional numerical problem in the variance process alone, solved as a convolution of a pricing kernel with the payoff. The authors benchmark this against Monte Carlo at comparable statistical accuracy:

| Metric | Result |
|---|---|
| Speedup | 3.7x to 15x |
| Memory | about 50% lower |
| Best case | deep out-of-the-money options, long maturities |

The paper is honest about a limit. In heavy-tailed regimes — low `α`, high volatility-of-volatility `ξ` — a fixed integration domain drops probability mass, and the Put–Call parity residual grows. Finer grids reduce the error only up to the domain boundary. The fix the authors name is an adaptive, volatility-dependent domain.

### The calibration experiment

The surrogate replaces each forward price evaluation with one network inference. Automatic differentiation gives closed-form Greeks.

The study fits sixteen trading days of S&P 500 index option data under four loss functions, all defined in implied-volatility space:

| Objective | Priority |
|---|---|
| Market Maker (MM) | balanced fit across the whole surface |
| Risk Manager (RM) | directional exposure |
| Structurer (STR) | specific strike and tenor regions |
| Exotics Desk (EXO) | tail accuracy plus a smile-convexity penalty |

Optimization runs Differential Evolution first, then L-BFGS-B refinement.

The main finding is the useful one. **The calibration objective decides which part of the surface fits well.** A fit is therefore not unique, and "the model is calibrated" is an incomplete claim unless the loss is stated.

### Why it matters here

This is a direct contribution to the pricing side of derivative work, not to trading signals. The transferable parts are the objective-design point and the surrogate pattern: train once on the pricing operator, then calibrate against many parameter vectors at negligible forward cost. The same pattern already appears on `@concepts/random-feature-option-pricing.md` with a training-free solver, and there the paper's warning repeats: a good fit does not prove the parameters are right.

The path-integral method is new to this wiki and complements `@concepts/local-stochastic-volatility-calibration.md`, which fits a leverage surface instead of a parametric variance process.

[OPEN QUESTION 2026-12-08] No result here is measured against a live production pricer. The speedup is the paper's own benchmark.

## Snippets

> "it delivers a 3.7- to 15-fold speedup while reducing memory usage by approximately 50%, with the largest gains for deep out-of-the-money options and long maturities" — [Source: arxiv-2612.09638-option-pricing-and-market-calibration-of-merton.pdf p.1]

> "We show that the choice of calibration objective materially influences which regions of the implied volatility surface are fitted most accurately." — [Source: same, p.1]

> "highly volatile regimes require not only finer spatial discretization but also adaptive enlargement of the integration domain" — [Source: same, p.9]
