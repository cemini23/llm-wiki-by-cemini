---
title: Geometric centering in binomial trees — sawtooth convergence, phase-gap identity, digital atoms
type: concept
maturity: draft
related:
  - sources/arxiv-geometric-centering-gcrr-2612.02489.md
  - concepts/options-derivatives.md
updated: 2026-12-06
---

## Raw Concept

Question this page answers: why do binomial option prices converge with a sawtooth error, and how do you fix it without losing extrapolation?

From one arXiv preprint (Chen and Davila, 2612.02489, 29 November 2026).

## Narrative

### The mechanism

In a binomial tree the terminal distribution is atomic. The strike is fixed while the grid moves as `n` grows. So the strike sits on a node at one refinement and mid-gap at the next. That fractional distance is not noise; it enters the leading error term. The result is an error that oscillates rather than decays smoothly, which breaks naive Richardson extrapolation.

### The fix

A generalized CRR (GCRR) tree adds a stretch parameter that shifts terminal geometry without changing the two-state replication. Impose one parity-free condition:

- `K^2 = S_low * S_high`, the two central terminal stock prices.
- Even `n`: `K` lands exactly on the central node.
- Odd `n`: `K` lands at the geometric midpoint of the two central nodes.

Both phases then start the strict exercise region at the same integer threshold. The stretch has a unique closed form and tends to one as `n` grows, so the tree stays close to plain CRR.

### The result that makes it auditable

European calls split into a stock-numeraire tail and a money-market-numeraire tail. Each phase has a stable first-order coefficient. The difference between the two phase coefficients is exact:

```
A1 - A0 = (1/2) * S0 * phi(d1) * sigma * sqrt(T)
        = (1/2) * K * exp(-rT) * phi(d2) * sigma * sqrt(T)
```

That identity is a unit test. A pricer can return plausible prices while mishandling the exercise endpoint or the strike atom. This formula catches that class of bug.

### Extrapolation rule

- Same-phase sequences: Richardson extrapolation reaches `O(n^-2)`.
- Mixed-parity sequences: do not extrapolate across `n` and `n+1`. The limit is wrong by the phase gap.

### Digital options

Cash-or-nothing digitals expose the atom plainly. In the even phase the terminal atom at `S_T = K` contributes a leading `O(n^-1/2)` error; the odd phase has no equality atom. A half-node convention (assign half the atom to the upper tail) restores `O(n^-1)` in both phases. It does not equalise the `n^-1` coefficients.

### Practical value here

If any lattice pricer is in use for desk options, two cheap upgrades apply: center the strike by parity, and extrapolate within parity only. Both are testable with the phase-gap identity. The gain is smooth, auditable convergence, not necessarily a lower raw error.

### Caveats

- The authors report a small unexplained 0.2-0.3 percent gap against published GCRR-XPC numbers, and an even-phase `K = 95` difference of about `0.0046/n`.
- Code: `github.com/daviddavilad/geometric-centering-gcrr`.
- Results are for European options on a lognormal tree. American exercise, discrete dividends and non-lognormal lattices need separate checks.

`[TENTATIVE]` — one preprint, not yet peer-reviewed.
