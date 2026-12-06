---
title: "Geometric Centering in Generalized Cox-Ross-Rubinstein Trees (2612.02489)"
type: source
related:
  - concepts/gcrr-geometric-centering.md
  - concepts/options-derivatives.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Geometric Centering in Generalized Cox-Ross-Rubinstein Trees |
| Author | Hsuan-Chi Chen, David Davila (University of New Mexico) |
| Type | arXiv preprint, q-fin.CP |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.02489-geometric-centering-in-generalized-cox-ross-rubi.pdf` |
| arXiv | 2612.02489v1, submitted 29 November 2026 |
| Pages | 34 (plus online appendix) |
| Read status | read |

## Narrative

### The problem

Binomial trees converge to Black-Scholes at first order, but the error can oscillate. The cause is geometric. The terminal distribution is atomic, and the fixed strike drifts between node and mid-gap as the tree is refined. Leisen-Reimer, Tian, Widdicks and Joshi all attacked this by controlling where the strike sits in the final layer. [Source: arxiv-2612.02489 p.1-2]

### The contribution

One parity-free geometric-center condition for generalized CRR (GCRR) trees:

```
K^2 = S_central_low * S_central_high
```

- Even step count: the strike lands exactly on the central terminal node.
- Odd step count: the strike lands at the geometric midpoint of the two central nodes.
- Both phases: the strict exercise region starts at the same integer threshold `j >= N+1`.

The GCRR stretch parameter has a unique closed-form solution and tends to one as `n` grows. So the tree is locally close to plain CRR while exactly controlling the terminal boundary. For even `n`, the construction is exactly the GCRR-XPC tree of Chung and Shih (2007).

### The clean result

The European call price is a weighted difference of two binomial upper-tail probabilities, one under the stock numeraire and one under the money-market numeraire. Each phase has a stable first-order coefficient. The two coefficients need not match, but their difference is explicit:

```
A1 - A0 = (1/2) * S0 * phi(d1) * sigma * sqrt(T)
        = (1/2) * K * exp(-rT) * phi(d2) * sigma * sqrt(T)
```

That phase-gap identity is the paper's most testable claim. It is independent of the less transparent calibration coefficients, so it works as a coefficient-level implementation check.

### Consequences

1. Same-phase Richardson extrapolation reaches `O(n^-2)`. An unadjusted all-`n` sequence does not, because it alternates between two legitimate tracks.
2. **Digital options** are worse in the even phase. The atom at `S_T = K` adds a leading `O(n^-1/2)` term. A half-node convention, which assigns half the equality atom to the upper tail, restores `O(n^-1)` in both phases.
3. Numerical results across moneyness, maturity and volatility confirm stable phase-specific errors.

### Honest caveats in the appendix

- The authors' GCRR-GC errors sit 0.2-0.3 percent above published GCRR-XPC values, and even-phase prices for `K = 95` differ by about `0.0046/n`. They state they have not found the cause.
- Code and reproduction scripts are published at `github.com/daviddavilad/geometric-centering-gcrr`.
- The paper's stated value is controlling error geometry and making errors extrapolatable, not uniformly lowering raw pricing error.

### Why it matters for this workspace

This is a build-quality paper. If any desk option pricer uses a binomial or lattice engine, phase-aware refinement and Richardson extrapolation are a cheap accuracy gain. It is also a good model for how to ship a numerical method: a closed-form identity that doubles as a unit test. No trading signal.
