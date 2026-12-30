---
title: Calibrating local stochastic volatility by fixed-point iteration
type: concept
maturity: draft
related:
  - sources/arxiv-quantum-local-vol-calibration-2611.25344.md
  - concepts/quantum-local-vol-calibration.md
  - concepts/random-feature-option-pricing.md
  - sources/arxiv-local-stochastic-volatility-2611.18214.md
  - concepts/rough-log-normal-volatility.md
  - sources/arxiv-rough-log-normal-stochastic-volatility-quadratic-drift-2611.32791.md
  - concepts/deep-rl-delta-vega-hedging.md
  - sources/arxiv-delta-vega-hedging-deep-rl-2611.32790.md
  - concepts/variance-option-short-maturity-asymptotics.md
  - sources/arxiv-large-deviations-integrated-exponentials-volterra-2611.34567.md
  - concepts/merton-garman-path-integral-pricing.md
  - sources/arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.md
  - concepts/neural-de-americanisation.md
updated: 2026-12-30
---

## Raw Concept

Question this page answers: how do you fit a local stochastic volatility model to a live option surface without a large parameter search?

From Bayer, Belomestny, Hager and Schoenmakers (arXiv 2611.18214).

## Narrative

The structure. An LSV model multiplies a stochastic variance process by a local leverage factor. Gyöngy's Markovian projection gives the calibration identity: the leverage factor times the square root of the conditional expectation of variance given spot must equal Dupire local volatility. That produces a McKean-Vlasov equation of a singular kind, whose general existence and uniqueness remain open.

The practical method. Iterate: simulate with the current leverage factor, regress to approximate the conditional expectation of variance given spot (one regression over time and state, quasi-likelihood loss for positive responses), and update the factor. The output is smooth in time and spot with few coefficients.

Why compactness matters. The factor can be refined directly against option quotes. In the paper's test, holding a two-factor Bergomi calibration from four weeks earlier, five iterations with 63 and 143 coefficients reproduced the surface within a few basis points across quoted strikes — the smaller one except in the left wing. A few regularised Gauss-Newton steps then put 87% and 95% of liquid quotes inside their bid-ask intervals.

The transferable idea is the split: a small global object fitted by iteration, then a local quote-level correction. It avoids re-fitting the stochastic-volatility parameters on every recalibration.

**Local rough volatility lift (2026-12-22).** `@sources/arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.md` (Cheng, Cheng, Liu, arXiv 2612.28139) calibrates LSV with rough Heston as the reference. A finite-factor Markovian lift gives a semimartingale optimal-transport problem with option prices as constraints and deviation from the reference as cost; the dual HJB has an explicit spot-variance feedback. A physics-informed DeepONet learns the dual family offline, so recalibration uses the learned pricing map. On model-generated quotes, anchor IV MAE is 0.011/0.309 basis points for the 3-factor model and 0.024/1.066 bp for the 5-factor model; shifted-target recovered-model IV MAEs rise to 60-136 bp. Single-start online fit averages 0.551 s for local Heston and 0.993 s for local lifted Heston. The authors note that small surrogate error does not guarantee recovered-price accuracy.

[OPEN QUESTION 2026-11-16] Existence and uniqueness of the underlying equation are open in general; the method is validated numerically, not proved.

## Snippets

> "Each iteration simulates the model with the current leverage factor and approximates the conditional expectation of the stochastic variance given the spot by a single regression in time and state."
