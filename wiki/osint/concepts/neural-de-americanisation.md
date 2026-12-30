---
title: Neural de-Americanisation of option quotes
type: concept
maturity: draft
related:
  - sources/arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.md
  - concepts/local-stochastic-volatility-calibration.md
  - concepts/american-option-pide-numerical-methods.md
updated: 2026-12-30
---

## Raw Concept

Question this page answers: how do you recover pseudo-European implied volatilities from American option quotes without a slow per-contract inversion?

From Wiedemann, Jacquier and Gonon, "Neural De-Americanisation for Implied Volatility" (arXiv 2612.37692, 2026-12-22).

## Narrative

American-style options (individual stocks and ETFs) contain an early-exercise premium. De-Americanisation removes it to obtain pseudo-European prices for implied-volatility surface construction. The classical method fits a constant volatility to each contract and bootstraps carry from Put–Call parity; it calls a numerical American pricer inside an iterative loop. It ignores how the smile and term structure change the early-exercise premium, and the bias grows with interest rates. A Dupire local-volatility formulation accounts for them. However, joint inference of the local-volatility surface and residual carry from American quotes is a coupled, high-dimensional and ill-conditioned inverse problem.

The paper recasts de-Americanisation as Bayesian inference over the pseudo-European implied-volatility surface and residual-carry curve. A prior over complete American snapshots combines a learned generative surface model with samplers for interest-rate and carry curves, discrete dividends and bid–ask quotes. A transformer, the Volformer, is trained on this prior to output marginal posterior quantiles in one forward pass. On 2025 out-of-sample chains of nineteen US equities, 99.1% vs 98.3% of contracts reprice inside the quoted spread on prior underlyings; near-the-money Puts beyond three months reach 98.0% vs 85.8%. On 4×10⁴ held-out prior snapshots the median absolute implied-volatility error is 2.1 bp vs 7.2 bp for classical de-Americanisation. A 5,426-option chain takes 0.68 s vs 10.7 s on CPU. The trade is a one-off ~158 GPU-hour training cost and >20,000 CPU hours of synthetic data.

Limits. Accuracy drops in thin prior tails (long-dated far out-of-the-money Calls: 92.1% vs 99.8% inside the spread). The network is tied to the prior's interpolation and dividend conventions. [TENTATIVE] Author-reported results.

## Snippets

> "We propose a neural approach that directly learns the map from an American option chain to pseudo-European implied volatilities and residual carry under this local volatility assumption." [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.1]

> "On near-the-money Puts beyond three months, where assuming constant volatility introduces the largest bias, this share is 98%, compared with 88% under the classical procedure." [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.1]
