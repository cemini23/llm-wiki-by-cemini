---
title: Fourier-block CTMC pricing of American futures options
type: concept
maturity: draft
related:
  - sources/arxiv-fourier-block-ctmc-american-futures-options-2611.35557.md
  - concepts/options-derivatives.md
  - concepts/parisian-options-occupation-time.md
  - concepts/american-option-pide-numerical-methods.md
updated: 2026-12-08
---

## Raw Concept

Question this page answers: how can a joint price-variance Markov chain price American futures options without directional splitting, and why does the Fourier step help?

Source: `@sources/arxiv-fourier-block-ctmc-american-futures-options-2611.35557.md`.

## Narrative

### The bottleneck

American futures-option pricing under stochastic volatility and jumps discretizes a joint grid of `Nx` price nodes and `Nv` variance nodes. The generator `Q` is `Nx*Nv` square. Between exercise dates, the method applies `exp(dt*Q)` to the value surface. That matrix exponential, repeated across exercise dates, strikes and calibration candidates, is the cost.

### The reduction

On a uniform periodic price grid, the transformed price is conditionally translation-invariant given variance. A discrete Fourier transform in the price coordinate therefore diagonalizes the circulant price blocks and leaves `Nx` independent blocks of size `Nv x Nv`. The reduction `exp(dt*Q) -> Nx blocks of exp(dt*Qk)` is exact for the periodic chain.

The key property: each block keeps all variance states and their coupling. That makes the method an unsplit alternative to operator splitting, which approximates the joint semigroup by successive lower-dimensional steps.

### Why it is stable

The generator is conservative. That gives positivity, probability conservation and contraction of the exact discrete semigroup, which carries into the Bermudan stopping recursion.

### Reuse

Block propagators can be cached by exercise interval. Strike normalization lets compatible strikes share one propagator. So one calibration serves many contracts.

### When to use it

Use it when the desk prices many American-style options on futures under Heston-with-jumps against one calibration. The saving scales with the number of exercise dates and strikes. A local prototype against a PROJ baseline is `[OPEN QUESTION 2026-12-03]`.

### Relation to other pricing work

It sits in the same family as Fourier space time-stepping and CTMC-PROJ, but ties the frequency symbol to a conservative generator rather than a projected density. See `@concepts/options-derivatives.md`.
