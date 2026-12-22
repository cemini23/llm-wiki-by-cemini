---
title: Parisian options and the occupation-time state variable
type: concept
related:
  - sources/arxiv-spectral-parisian-options-piecewise-local-vol-2612.09863.md
  - sources/arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.md
  - concepts/american-option-pide-numerical-methods.md
  - concepts/fourier-block-ctmc-american-option-pricing.md
  - concepts/options-derivatives.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how do you price a barrier contract that needs the asset to stay beyond the barrier for a set time, without adding a full grid dimension for the clock?

Built from Itkin (arXiv 2612.09863, 2026-12-06). Source: `@sources/arxiv-spectral-parisian-options-piecewise-local-vol-2612.09863.md`.

## Narrative

### Why the contract exists

A standard barrier option knocks in or out on a single touch. That makes it fragile: one bad print through the barrier triggers it. A Parisian contract requires the price to spend time beyond the barrier. That filters out brief crossings, so the contract is less sensitive to a momentary spike and more sensitive to a sustained move.

### The two clock conventions

| Convention | What it accumulates | Behaviour on return to the barrier |
|---|---|---|
| Consecutive | length of the current unbroken excursion | resets to zero |
| Cumulative (Parasian) | total time beyond the barrier | keeps the accumulated time |

The distinction is not cosmetic. A path that crosses the barrier ten times can trigger the cumulative contract and never trigger the consecutive one. Hedging the two requires different models.

### The modelling problem

The added state variable is the clock. A finite-difference scheme must then add a dimension or a vector of clock states at each price node. That multiplies the cost. The alternatives are to remove the extra state analytically or to reduce it to a scalar.

### The two reductions in this paper

**Cumulative.** Occupation time is additive. Take a Fourier transform in occupation time, and the problem becomes a family of one-dimensional problems with banded matrices. Multi-domain Chebyshev approximation handles the piecewise-constant volatility layers.

**Consecutive.** Use spectral representations of first-passage probabilities. The price becomes a scalar Volterra equation for the barrier value, with a weakly singular kernel. The scheme reaches about second-order temporal convergence.

### What transfers

The design rule is general. **When a payoff needs a new state variable, look for a transform or a scalar equation before you add a grid axis.** The same rule appears in `@concepts/fourier-block-ctmc-american-option-pricing.md`, where a Fourier transform in price removes a block structure instead of a dimension.

### Limits

Piecewise-constant local volatility is a modelling convenience. Real surfaces are continuous. The paper is a pricing building block, not a production pricer, and the wiki holds no measured benchmark for Parisian contracts.

### Extension: arithmetic Asian options (2026-12-22)

`@sources/arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.md` (Itkin and Muravey, arXiv 2612.19691) reuses the same construction for arithmetic Asian options. The running integral of price replaces the corridor indicator in the additive functional, and the Fourier transform propagates bucket by bucket in the tiled-local-volatility eigenbasis. European and double knock-out claims use a cosine expansion; Bermudan claims add a cosine basis in the running integral without time stepping inside a bucket. Against a Gaussian benchmark, the spectral method reaches 2.3e-10 error in 3.9 s at M = 192, against 83 s for a finite-difference error of 4.6e-4. With monthly exercise it is 3-4x faster than FD at moderate grid accuracy and more than 10x faster at fine grid accuracy. This confirms the design rule above: a transform removes the extra state dimension instead of a grid axis.

## Snippets

> "A Parisian option ... require[s] the underlying price to spend a prescribed time on one side of the monitoring barrier." — [Source: arxiv-2612.09863-spectral-pricing-of-parisian-options-under-piece.pdf p.1]

> "Both pricing constructions accommodate nonzero drift and permit computational reuse across strikes, Parisian durations and maturities." — [Source: same, p.1]
