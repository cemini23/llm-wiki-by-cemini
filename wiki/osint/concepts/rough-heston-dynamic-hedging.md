---
title: Dynamic hedging in the rough Heston model — stock plus one option
type: concept
related:
  - sources/arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.md
  - concepts/rough-log-normal-volatility.md
  - concepts/deep-rl-delta-vega-hedging.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how do you hedge a European option in the non-Markovian rough Heston model, and what is the cost of using a daily-recalibrated classical Heston hedge instead?

From Gnabeyeu, Nuzzo, Rosenbaum and Souilmi (arXiv 2612.31558, 18 December 2026). Source: `@sources/arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.md`.

## Narrative

Rough Heston is non-Markovian in the stock and instantaneous variance. Option prices depend on the entire forward-variance curve. The paper shows the hedge nevertheless needs only the stock and one liquid option. The mechanism is that a single Brownian motion drives forward variance at every maturity, so the option's whole variance exposure is a single scalar quantity. The stock hedges the remaining spot risk.

The hedges are not standard Greeks. They are computed under the rough-volatility paradigm from the same characteristic-function representation as classical Heston, with a fractional Riccati equation. In the experiment, a six-month European call is hedged with a one-year call in five market configurations, using the hybrid quadratic-exponential simulation and Fourier pricing.

The authors study two effects. First, discrete rebalancing: the correctly specified rough Heston error falls substantially as trading becomes more frequent. Second, misspecification: a classical Heston model is recalibrated daily to the rough-Heston surface. Its 95th percentile of absolute terminal P&L exceeds the rough Heston percentile at every strike. For an ATM target the ratio falls from 1.96 at α = 0.55 to 1.23 at α = 0.95; at α = 0.55 the percentile is 6.79% vs 13.33% of initial premium. Even frequent recalibration does not fix the dynamic sensitivities.

Limits: synthetic rough-Heston paths, illustrative contract choices, and the authors' own numbers. [TENTATIVE] Links to `@concepts/rough-log-normal-volatility.md` and the learned-hedging page `@concepts/deep-rl-delta-vega-hedging.md`.
