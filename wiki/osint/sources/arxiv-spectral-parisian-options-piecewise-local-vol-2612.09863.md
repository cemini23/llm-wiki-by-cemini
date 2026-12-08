---
title: "Spectral pricing of Parisian options under piecewise-constant local volatility (2612.09863)"
type: source
related:
  - concepts/parisian-options-occupation-time.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Spectral pricing of Parisian options under piecewise-constant local volatility |
| Author | Andrey Itkin (FRE Department, Tandon School of Engineering, NYU) |
| Type | arXiv preprint, q-fin.PR |
| arXiv | 2612.09863v1, 6 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.09863-spectral-pricing-of-parisian-options-under-piece.pdf` |
| Pages | 54 |
| Read status | read |

## Narrative

A Parisian option knocks in or out only after the asset spends a set time on one side of a barrier. A short crossing does not trigger it. The paper prices both conventions under local volatility that is piecewise constant in price and time.

### The two conventions

| Convention | What it records | Reset behaviour |
|---|---|---|
| Consecutive | the length of the current unbroken excursion | the clock resets at each return to the barrier |
| Cumulative (Parasian) | total time spent beyond the barrier | the clock keeps counting across returns |

The difference is real for hedging. A path that crosses the barrier many times can trigger the cumulative contract and never trigger the consecutive one.

### The two methods

**Cumulative contracts.** Fourier transform in occupation time, then multi-domain Chebyshev approximation. This reduces the problem to a family of one-dimensional problems with banded spatial systems.

**Consecutive contracts.** Spectral representations of first-passage probabilities give a scalar Volterra equation for the barrier value. The paper proves a comparison principle, and for zero drift proves well-posedness and identifies the unique solution with the probabilistic barrier value. It characterises the leading square-root term at the onset of a possible knockout.

### Results

The Volterra scheme treats the weakly singular kernel and shows approximately second-order temporal convergence. Both constructions handle nonzero drift and allow computational reuse across strikes, Parisian durations and maturities. Against finite-difference and continuous-time Markov chain (CTMC) implementations, the cumulative method is competitive, and the consecutive method has a substantial speed advantage at comparable accuracy.

### Why it matters here

The wiki already holds a spectral method for American futures options under stochastic volatility and jumps (`@concepts/fourier-block-ctmc-american-option-pricing.md`). This paper is the same family of idea applied to a path-dependent payoff: do not discretise the extra state, transform it away, or reduce it to a scalar equation.

The piecewise-constant local-volatility assumption is a calibration convenience, not a market model. A real surface is continuous. The paper is a pricing building block, not a ready pricer.

The author, Andrey Itkin, is cited inside this paper for range-accrual work in 2026. So the method extends his own line, and the recycling of the layered-diffusion structure is deliberate.

[OPEN QUESTION 2026-12-08] No benchmark on this wiki measures Parisian contracts. The relevance is structural, not measured.

## Snippets

> "For cumulative contracts, Fourier transformation in occupation time combined with multi-domain Chebyshev approximation reduces the pricing problem to a family of one-dimensional problems with banded spatial systems." — [Source: arxiv-2612.09863-spectral-pricing-of-parisian-options-under-piece.pdf p.1]

> "A numerical scheme treating the weakly singular kernel exhibits approximately second-order temporal convergence." — [Source: same, p.1]

> "A price path that crosses the barrier repeatedly may trigger the cumulative contract without ever triggering the consecutive contract." — [Source: same, p.1]
