---
title: "What is a robust stochastic volatility model? Measure changes, martingality and a common pricing method (arXiv 2612.36323)"
type: source
related:
  - concepts/rough-log-normal-volatility.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | What is a robust stochastic volatility model? Measure changes, martingality and a common pricing method |
| Authors | Artur Sepp (LGT Bank (Schweiz) AG, Zürich), Parviz Rakhmonov (Marex, London) |
| Affiliation | LGT Bank (Schweiz) AG; Marex |
| Type | Preprint, arXiv 2612.36323v1 [q-fin.MF] |
| arXiv | 2612.36323, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf` |
| URL | https://arxiv.org/abs/2612.36323 |
| Pages | 44 |
| Read status | read |

## Narrative

This paper defines what it means for a one-factor stochastic-volatility model to be "robust" for an application, classifies seven standard specifications against the definition, and prices all seven with one method. A specification is robust when four properties hold: (1) its drift family is closed under the measure and numeraire changes of the application, with valid densities; (2) the discounted asset is a true martingale under each pricing measure, including positive return–volatility dependence; (3) the volatility state is positive; (4) the variance is stationary under the pricing measure with a finite second moment. [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf pp.1,4]

**Closure rule.** Girsanov kernels are classified as proportional, deterministic and inverse. Closure of a polynomial drift family reduces to one exponent per kernel type (Propositions 2.3 and 2.6). The seven one-factor specifications tested are signed Gaussian volatility, exponential OU volatility, Heston variance, linear-drift lognormal volatility, GARCH diffusion, the 3/2 variance model, and quadratic-drift lognormal volatility (`A + Bσ − Cσ²` with return loading `β`). Only quadratic-drift lognormal volatility is closed under all three kernel types, and each kernel type moves one drift coefficient. [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf pp.1,2-3]

**Martingality.** For quadratic-drift lognormal volatility the discounted asset is a true martingale if and only if `C ≥ β` (Proposition 4.1). Only the proportional part of a kernel moves `C` (Corollary 4.3). The bound is inactive at historical speeds and binds on 9 of 38 surfaces when speeds are free. [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf pp.1,30]

**Common pricing method.** A spectral semi-analytic method (Chebyshev collocation in one volatility coordinate, exact matrix-exponential time integration, one Fourier integral) prices all seven specifications; the method cannot detect a strict local martingale, so admissibility must be imposed on parameters. Calibrated prices agree with independent references within 10.87×10⁻⁴ volatility points. [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf pp.3,21,30]

**Calibration evidence.** On 38 option surfaces of four asset classes (S&P 500, gold, Treasury bonds, bitcoin; June 2022 to July 2026): among the six specifications with a positive state, quadratic LogSV has the lowest RMSE on 24 surfaces (3/2 model on 6, exponential OU on 5). Signed Gaussian volatility has the lowest RMSE on 16 surfaces, but its state is negative with stationary probability of 28% to 49%. Quadratic LogSV has 38 interior fits at historical speeds, with martingale margin `κ2 − β` at least 3.93. [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf pp.25,30]

**Limits.** Closure makes equivalent measure changes preserve the diffusion loadings. The fitted volatility-of-volatility of quadratic LogSV has a median of 2.79 times the historical estimate; within a one-factor diffusion a risk premium cannot explain this ratio. The authors leave jumps, additional volatility factors, rough and path-dependent volatility to future work. [TENTATIVE] All numbers are author-reported on their own data and calibrations. [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf pp.29,30]

**Fit.** Markov companion to the rough quadratic-drift lognormal volatility paper on `@concepts/rough-log-normal-volatility.md`. Also relates to `@concepts/local-stochastic-volatility-calibration.md` (surface calibration) and `@concepts/stochastic-calculus-foundations.md`.

## Snippets

> "Among seven one-factor specifications of stochastic volatility, only lognormal volatility with the quadratic drift A + Bσ −Cσ2 and return loading β is closed under all three kernel types." [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf p.1]

> "Its asset price is a true martingale under a pricing measure if and only if C ≥β, and only the proportional part of a kernel moves C." [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf p.1]

> "Among the specifications with a positive state, quadratic LogSV has the lowest RMSE on 24 surfaces." [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf p.30]

> "The fitted volatility of volatility of quadratic LogSV has a median of 2.79 times the historical estimate, and within a one-factor diffusion a risk premium cannot explain this ratio." [Source: arxiv-2612.36323-what-is-a-robust-stochastic-volatility-model-mea.pdf p.30]
