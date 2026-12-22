---
title: "Payoff-Lifted Physics-Informed Deep Operator Networks for Option Pricing under Jump-Diffusion and Stochastic-Volatility Models (arXiv 2612.23744)"
type: source
related:
  - concepts/derivative-informed-operator-learning.md
  - concepts/american-option-pide-numerical-methods.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Payoff-Lifted Physics-Informed Deep Operator Networks for Option Pricing under Jump-Diffusion and Stochastic-Volatility Models |
| Authors | Alok Kumar, Biswanath Barman, Rajendra K. Ray (Indian Institute of Technology Mandi) |
| Type | Preprint, arXiv 2612.23744v1 [cs.LG] |
| arXiv | 2612.23744, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf` |
| URL | https://arxiv.org/abs/2612.23744 |
| Pages | 35 |
| Read status | read |

## Narrative

The paper adds an analytical payoff lift to a physics-informed DeepONet for option pricing. The solution is written as a known analytical term (which absorbs the payoff kink and meets initial/boundary conditions) plus a learned correction trained on the PIDE residual without labelled solutions. A time-sliced trapezoidal rule evaluates the nonlocal jump integral at about one twentieth of the point-by-point cost. [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf pp.1-2]

**Accuracy.** On six non-smooth benchmarks (Merton, Kou, local-volatility and nonlinear-volatility models), maximum errors are 1.8e-9 to 1.2e-8, against 1.7e-7 for the smooth benchmark. Greek mean squared errors stay below 1e-12 on the six non-smooth cases and below 1e-9 overall. The prior PINN benchmark stalled near 5e-2 on kinked problems; absorbing the kink cuts error by about 10^6 in one step. [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf pp.1,25]

**Cost and reuse.** Against the reproduced PINN on identical GPU hardware, training is 1.4-2.1x faster with less than half the GPU memory. A parametric operand prices unseen volatility/rate/jump-intensity combinations in 8 ms. A Black-Scholes lift reduces errors by factors of 8-31 for homogeneous pricing equations. [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf pp.1,25]

**American Heston.** Extending to American puts under Heston with a European price lift and complementarity loss reduces pricing errors about 7x relative to a recent coupled-PINN approach. [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf pp.1,25]

**Limits.** Errors of 1e-9 are on the discrete problem; against the continuous problem they are about 1e-5 due to the 200-interval trapezoidal rule. A finite-difference grid is cheaper and more accurate for one surface in one or two dimensions on long-dated contracts. The parametric operator is less accurate (1e-3 vs 1e-4), and American Heston error near the exercise boundary at small variance is about 1e-2. [TENTATIVE] Authors' own benchmarks; code linked at github.com/BiswanathB/PI-DeepONet-Finance. [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf p.25]

**Fit.** Update to `@concepts/derivative-informed-operator-learning.md`; also touches `@concepts/american-option-pide-numerical-methods.md`.

## Snippets

> "Experiments on six non-smooth benchmarks involving Merton, Kou, local-volatility, and nonlinear-volatility models yield maximum errors of 1.8 × 10−9–1.2 × 10−8, compared with 1.7 × 10−7 for a smooth benchmark." [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf p.1]

> "PI-DeepONet achieves up to 2.1× speedup with less than half the GPU memory consumption." [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf p.1]

> "when the corner is absorbed into the lift, the network is left with a smooth target, and the error falls by a factor of about 106 in a single step" [Source: arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.pdf p.25]
