---
title: Numerical methods for American options under stochastic volatility and jumps
type: concept
related:
  - sources/arxiv-high-order-compact-adi-imex-american-put-bates-2612.10106.md
  - sources/arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.md
  - sources/arxiv-2612.23744-payoff-lifted-physics-informed-deep-operator-net.md
  - concepts/fourier-block-ctmc-american-option-pricing.md
  - concepts/parisian-options-occupation-time.md
  - concepts/options-derivatives.md
  - concepts/neural-de-americanisation.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

Question this page answers: what are the competing ways to solve an American-option problem with stochastic volatility and jumps, and how should a reader choose between them?

Built from Renani and Ševčovič (arXiv 2612.10106, 2026-12-06), compared against the Fourier-block CTMC method already on this wiki.

## Narrative

### The problem

An American put under a jump-diffusion with stochastic volatility has three hard features at once:

- a free boundary from early exercise,
- a nonlocal jump integral,
- a two-dimensional state space (price and variance) with mixed derivatives and a degenerate boundary.

No method handles all three cleanly. Each family picks a different compromise.

### The three families on this wiki

| Family | Idea | Strength | Weakness |
|---|---|---|---|
| Finite difference plus operator splitting plus penalty | discretise both state axes, split the differential operator, penalise the obstacle | direct, handles the free boundary | the jump term stays explicit; convergence is hard to prove |
| Continuous-time Markov chain with Fourier blocks | build a joint price-variance chain, diagonalise price blocks by transform | exact for the periodic chain; preserves variance coupling | needs a uniform periodic price grid |
| Spectral plus Volterra reduction | remove a state variable by transform or reduce to a scalar equation | cost drops by a dimension | needs special structure |

### The finite-difference result, judged

Renani and Ševčovič combine a fourth-order compact spatial operator, a Douglas ADI split, explicit jump treatment, and a Moreau–Yosida penalty. The elements are all known. The combination is the contribution.

Their theory is narrow. They prove conditional ε-convergence for an auxiliary one-step penalised problem under an M-matrix assumption. They state plainly that this does not establish a convergence order for the full recursive scheme. Their numbers show grid sensitivity in the out-of-the-money region and small obstacle violations.

So the correct grade is: a reference implementation pattern, not a validated pricer. Do not quote an accuracy figure from it.

### The comparison that matters

The CTMC-plus-Fourier method on `@concepts/fourier-block-ctmc-american-option-pricing.md` makes a stronger claim: the reduction is exact for the periodic chain, and the generator is conservative, so positivity and probability conservation carry into the Bermudan recursion. That is provable, not empirical.

The trade is different. The CTMC method needs a uniform grid, so it fits futures options and regular strike sets well. The finite-difference method accepts non-uniform grids and local refinement. Pick by grid shape first, then by whether a proof exists.

### The general rule

When a numerical paper reports "reasonable agreement with refined-grid reference values", treat the number as a consistency check and not as validation. Three things move confidence: a stated convergence order, an independent benchmark, and a sensitivity study. The ADI-IMEX paper has the second and third and not the first.

## Snippets

> "At the theoretical level, we establish a conditional ε-convergence result for an auxiliary one-step penalized problem with fixed data, under an explicit M-matrix assumption on the discrete local operator." — [Source: arxiv-2612.10106-a-high-order-compact-adi-imex-penalty-method-for.pdf p.1]

> "they do not, by themselves, establish a general convergence order for the complete Douglas ADI-IMEX penalty scheme" — [Source: same, p.21]
