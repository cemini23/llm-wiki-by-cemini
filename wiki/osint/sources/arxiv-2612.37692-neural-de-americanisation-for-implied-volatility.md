---
title: "Neural De-Americanisation for Implied Volatility (arXiv 2612.37692)"
type: source
related:
  - concepts/neural-de-americanisation.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Neural De-Americanisation for Implied Volatility |
| Authors | Ruben Wiedemann (Imperial College London), Antoine Jacquier (Imperial College London), Lukas Gonon (University of St. Gallen) |
| Affiliation | Imperial College London, UK; University of St. Gallen, Switzerland |
| Type | Preprint, arXiv 2612.37692v1 [q-fin.CP] |
| arXiv | 2612.37692, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf` |
| URL | https://arxiv.org/abs/2612.37692 |
| Pages | 126 |
| Read status | read |

## Narrative

The paper replaces the classical de-Americanisation loop with a transformer. Classical de-Americanisation fits a constant Black–Scholes volatility to each American contract and iterates residual carry through Put–Call parity, calling a numerical American pricer inside the loop. It ignores how the smile and term structure move the early-exercise premium. A local-volatility formulation accounts for them, but joint calibration of the Dupire local-volatility surface and residual carry from American quotes is a coupled, high-dimensional, ill-conditioned inverse problem. [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf pp.1-2]

**Method.** The authors formulate de-Americanisation as Bayesian inference over the pseudo-European implied-volatility surface and the residual-carry curve. A prior over complete American option snapshots combines a generative implied-volatility surface model learned from historical data with samplers for interest-rate and carry curves, discrete dividends and bid–ask quotes. A transformer (the **Volformer**) is trained on draws from this prior to output marginal posterior quantiles of implied volatility and carry in one forward pass. [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf pp.2-4]

**Prior validation.** On 4×10⁴ held-out prior snapshots, the Volformer's implied-volatility error has mean −0.2 basis points and median absolute value 2.1 basis points. Classical de-Americanisation with bootstrapped carry has median absolute error 7.2 basis points. In a control with theoretical American prices, the 99th percentile of the absolute implied-volatility error falls from 36.6 to 15.3 basis points, and that of relative forward error from 7.3 to 2.4 basis points. [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.21]

**Market evaluation.** On 2025 snapshots across nineteen US equities (fifteen prior underlyings plus AMD, NFLX, BAC and VZ), average inside-spread share is 99.1% vs 98.3% for classical de-Americanisation on prior underlyings, and 99.3% vs 98.4% on non-prior ones. On near-the-money Puts beyond three months, where the constant-volatility bias is largest, the share is 98.0% vs 85.8% on prior underlyings (99.8% vs 95.1% on non-prior). The abstract rounds these to 98% vs 88%. [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf pp.1,25]

**Cost.** On chains of 524, 1,252 and 5,426 options, Volformer takes 0.07, 0.10 and 0.68 s on CPU (Apple M3 Pro), against 2.0, 3.0 and 10.7 s for classical de-Americanisation. One-off training is 780,470 updates (batch 64 snapshots, ~0.73 s per update on one NVIDIA L40S GPU), about 158 h; generating 10⁷ synthetic snapshots adds more than 20,000 CPU hours. [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.32]

**Limits.** Accuracy degrades in thin prior tails: long-dated far out-of-the-money Calls beyond one year reprice inside the spread for 92.1% of contracts vs 99.8% classical (mostly NVDA and TSLA). The network is tied to the prior's modelling conventions (inter-expiry interpolation, dividend specification); changing them requires regenerating training data. Evaluation omitted settlement offsets and used calendar time rather than a volatility clock. [TENTATIVE] Author-reported results on their own data. [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf pp.25,33]

**Fit.** New concept `@concepts/neural-de-americanisation.md`. Also relates to `@concepts/local-stochastic-volatility-calibration.md` (local-volatility calibration) and `@concepts/american-option-pide-numerical-methods.md`.

## Snippets

> "We propose a neural approach that directly learns the map from an American option chain to pseudo-European implied volatilities and residual carry under this local volatility assumption." [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.1]

> "On out-of-sample 2025 chains across nineteen US equities, over 99% of contracts reprice inside the quoted spread." [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.1]

> "On near-the-money Puts beyond three months, where assuming constant volatility introduces the largest bias, this share is 98%, compared with 88% under the classical procedure." [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.1]

> "On held-out snapshots of 524, 1,252 and 5,426 options in Figure 9, it takes 0.07, 0.10 and 0.68 s, against 2.0, 3.0 and 10.7 s for classical de-Americanisation on the same CPU." [Source: arxiv-2612.37692-neural-de-americanisation-for-implied-volatility.pdf p.32]
