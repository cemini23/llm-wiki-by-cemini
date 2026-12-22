---
title: "Simple dynamic hedging in the rough Heston model (arXiv 2612.31558)"
type: source
related:
  - concepts/rough-heston-dynamic-hedging.md
  - concepts/rough-log-normal-volatility.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Simple dynamic hedging in the rough Heston model |
| Authors | Emmanuel Gnabeyeu (LPSM, Sorbonne Université), Giulia Nuzzo (Sapienza Università di Roma), Mathieu Rosenbaum (Université Paris Dauphine-PSL; École Polytechnique), Saad Souilmi (Sorbonne Université) |
| Type | Preprint, arXiv 2612.31558v1 [q-fin.MF] |
| arXiv | 2612.31558, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf` |
| URL | https://arxiv.org/abs/2612.31558 |
| Pages | 19 |
| Read status | read |

## Narrative

The paper shows that dynamic hedging in rough Heston is as practical as in conventional stochastic volatility models. The model is non-Markovian, but one Brownian motion drives the whole forward-variance curve, so the stock plus one liquid option eliminate all risk. Hedge ratios are derived under the rough-volatility paradigm, not from standard Greeks. [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf pp.1-2]

**Experiment design.** Target: six-month European call; hedge option: one-year call. Five market configurations. Paths are simulated with the hybrid quadratic-exponential scheme, prices and hedge coefficients from Fourier representations. Discrete rebalancing at several frequencies is tested on identical paths. A classical Heston model is recalibrated daily to the rough-Heston-generated surface to test misspecification. [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf pp.2,10]

**Main numbers.** The classical Heston 95th percentile of absolute terminal P&L exceeds rough Heston at every strike in every market. For the ATM target the ratio falls from 1.96 at α = 0.55 to 1.23 at α = 0.95; at α = 0.95 it is 1.30 for ITM and 1.61 for OTM targets. At α = 0.55 the 95th percentile is 6.79% (rough) vs 13.33% (classical) of initial premium for ATM, and 16.56% vs 30.57% for OTM. [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf p.10]

**Takeaway.** Correctly specified rough Heston error falls substantially as trading becomes more frequent; a daily-recalibrated classical Heston hedge still produces significantly larger tail errors. Fitting the option surface does not ensure correct dynamic sensitivities. [TENTATIVE] Synthetic rough-Heston experiments, authors' own numbers. [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf pp.10-11]

**Fit.** New concept `@concepts/rough-heston-dynamic-hedging.md`; also relates to `@concepts/rough-log-normal-volatility.md` and the deep-hedging page `@concepts/deep-rl-delta-vega-hedging.md`.

## Snippets

> "Although the model is not Markovian, a combination of the stock and one liquid option is enough to eliminate all sources of risk." [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf p.1]

> "For the at-the-money target, their ratio decreases from 1.96 at α = 0.55 to 1.23 at α = 0.95. At α = 0.95, the ratio is 1.30 for the in-the-money target and 1.61 for the out-of-the-money target." [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf p.10]

> "The numerical examples illustrate the cost of getting the volatility dynamics wrong. Even with daily recalibration, the classical Heston hedge produced significantly larger errors in the tails" [Source: arxiv-2612.31558-simple-dynamic-hedging-in-the-rough-heston-model.pdf p.11]
