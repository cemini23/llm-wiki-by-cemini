---
title: "An Explicit Distributional Representation for the SABR Model via Explosive Diffusions (2611.40813)"
type: source
related:
  - concepts/sabr-explosive-diffusion-representation.md
  - concepts/options-derivatives.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | An Explicit Distributional Representation for the SABR Model via Explosive Diffusions |
| Author | Michal Barski, Bartlomiej Polaczyk, Maciej Wisniewolski (University of Warsaw) |
| Type | arXiv preprint, q-fin.MF |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2611.40813-an-explicit-distributional-representation-for-th.pdf` |
| arXiv | 2611.40813v1, submitted 30 November 2026 |
| Pages | 28 |
| Read status | read |

## Narrative

### The problem

SABR is one of the most used stochastic-volatility models. Its two SDEs are simple:

- `dS_t = S_t^beta * Y_t dW_t`
- `dY_t = alpha * Y_t dZ_t`, with `corr(W,Z) = rho`

But an explicit distribution for the asset price exists only in special regimes. Hagan's asymptotic implied-volatility formula can lose accuracy at low strikes and can break positivity of the implied density. Exact results exist only for `rho = 0` and, later, for the lognormal case with `beta = 1` and `rho < 0`. [Source: arxiv-2611.40813 p.2]

### What the paper does

It reduces the SABR system to an auxiliary one-dimensional diffusion that may explode. It then applies the Karatzas-Ruf theory of explosion times for one-dimensional diffusions. From that it gets:

1. **Explicit power-transform formulas.** For every `p > 0`, `E[S_t^((1-beta)p)]` is written as a Feynman-Kac-type expectation over the auxiliary process. [Source: arxiv-2611.40813 Thm 3.4]
2. **An exact distributional representation.** The asset price distribution becomes an explicit functional of two independent Brownian motions.
3. **A Black-Scholes mixture.** European call prices are a mixture of Black-Scholes prices, which gives a probabilistic reading of SABR.
4. **A Rao-Blackwellized Monte Carlo.** Simulation needs only the one-dimensional diffusion, not the two-dimensional `(S, Y)` system.
5. **Explosion-time and survival probabilities.** Closed form in the uncorrelated case. The paper proves the auxiliary process explodes with probability one under stated conditions and computes the associated survival probabilities.

### Why it matters for this workspace

The practical gain is numerical. Simulating SABR directly is fragile near zero because `x -> x^beta` is not Lipschitz at zero for `beta` in `(0,1)`. A one-dimensional Rao-Blackwellized scheme removes that source of bias. That is relevant to any vol-surface or options workflow on this desk. It does not give a trading signal. [TENTATIVE - single source, not benchmarked here]

### Limits the paper states

- The uncorrelated case gets the cleanest formulas. The correlated case uses a change of measure and a killed Brownian motion, with extra terms.
- No empirical calibration or comparison to Hagan accuracy is reported in the opening and conclusion.
- The representation is exact in law. Turning it into a fast pricer still needs implementation and testing. [OPEN QUESTION 2026-12-06]
