---
title: Merton–Garman pricing by path integral plus neural surrogate
type: concept
related:
  - sources/arxiv-merton-garman-path-integral-neural-surrogate-2612.09638.md
  - concepts/random-feature-option-pricing.md
  - concepts/local-stochastic-volatility-calibration.md
  - concepts/options-derivatives.md
updated: 2026-12-08
maturity: draft
---

## Raw Concept

Question this page answers: how do you price and calibrate a stochastic volatility model when the forward price is too slow to call inside an optimiser?

Built from Nunes and Teigão (arXiv 2612.09638, 2026-12-06). Source: `@sources/arxiv-merton-garman-path-integral-neural-surrogate-2612.09638.md`.

## Narrative

### The problem shape

Calibration calls the pricing function thousands of times. A Monte Carlo pricer is too slow and too noisy for that. A closed form is unavailable for most stochastic volatility models. So the useful structure is any method that is both faster than Monte Carlo and differentiable with respect to parameters.

### The model

The Merton–Garman variance process is a CKLS diffusion.

```
dV = (λ + µV) dt + ξ V^α dR2
```

The exponent `α` sets the family. `α = 0` gives Vasicek-type, `α = 1/2` gives CIR-type, and `α = 1` gives Dothan-type dynamics. The paper uses `α ∈ [1/2, 1]`.

This is a single-factor, parametric alternative to a leverage surface. Where a local stochastic volatility model fits a function, this fits three numbers per tenor, plus correlation.

### The pricing reduction

The path integral integrates out the asset price. What is left depends only on the variance path. That is the trick worth remembering: **reduce the dimension before you discretise it.** The paper reports a 3.7x to 15x speedup over Monte Carlo at comparable statistical accuracy, with about half the memory.

The failure mode is also worth remembering. In heavy tails, a fixed integration domain loses probability mass. Put–Call parity then breaks by an amount that no grid refinement can fix, because the loss is at the boundary and not in the interior.

### The surrogate layer

Train a network on (parameters, contract) → price. Then calibration is network inference plus automatic differentiation for Greeks. The network becomes the pricing operator, and the calibration loop never touches the numerical method again.

This is the same role the training-free random-feature solver plays on `@concepts/random-feature-option-pricing.md`. That page reaches the same architecture from the other direction: no gradient training, one least-squares factorisation, exact parameter derivatives.

### The lesson that generalises

The paper fits sixteen trading days of S&P 500 index options under four loss functions. The fits differ by region. A market-maker loss balances the surface. A risk-manager loss leans to directional exposure. An exotics loss adds a smile-convexity penalty.

So "calibrated" is not a property of a model. It is a property of a model plus a stated loss. Any calibration claim that omits the objective is incomplete. This matches the warning on `@concepts/random-feature-option-pricing.md`: a good fit does not prove the parameters are right, and a wrong parameter set can fit a small error.

### Fit to this wiki

No project runs a Merton–Garman pricer today. The page is filed as a method reference next to the LSV and random-feature pages, because all three answer the same operational question in different ways.

## Snippets

> "we derive a semi-analytical pricing method that analytically integrates over the asset-price path, reducing the original path integral to a lower-dimensional numerical problem involving only the stochastic volatility process" — [Source: arxiv-2612.09638-option-pricing-and-market-calibration-of-merton.pdf p.1]

> "we compare four calibration objectives reflecting the priorities of market makers, risk managers, structurers, and exotics desks" — [Source: same, p.1]
