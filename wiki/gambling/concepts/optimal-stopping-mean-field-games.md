---
title: Optimal stopping mean-field games (entropy-regularized, weak-fit shelf)
type: concept
tags: [concept, mean-field-games, optimal-stopping, game-theory, no-fit]
keywords: [optimal stopping, mean-field games, entropy regularization, actor-critic, fictitious play, free boundary]
related:
  - concepts/gambling-wiki-scope.md
  - sources/arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.md
maturity: draft
created: 2026-12-22
updated: 2026-12-22
---

## Raw Concept

The question this page answers: **what is an entropy-regularized mean-field game of optimal stopping, and does it apply to any page in this wiki?** It records a late-arriving math paper that reached the gambling inbox by keyword and has no betting model.

## Narrative

A **mean-field game (MFG) of optimal stopping** models a large population of agents that each choose when to stop a stochastic process. The payoff of one agent depends on the population, for example on the fraction of agents still active. An equilibrium is a stopping rule that is optimal for the flow it generates. [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.1]

The paper by Dianetti, Dumitrescu, Ferrari and Xu adds **entropy regularization** with weight λ > 0. This makes the best-response map Lipschitz with constant at most L/λ, where L is the population coupling strength. It then gives two learning methods, actor–critic and direct boundary learning, and finite-iteration convergence rates. Under L/λ < 1, best-response iteration and fictitious play converge. Under Lasry–Lions monotonicity, fictitious play reaches exploitability O(n^-1) and strategy error O(n^-1/2). [Source: … p.2–3]

**Fit in this wiki: weak.** Gambling-wiki covers sports betting, casino, poker, DFS, best-ball and prediction-market wagering. This paper has no bet, no price, no odds, no platform and no empirical data. Its examples come from energy investment exit and bank runs. The only bridge is the general idea that a crowded market is a population whose payoffs depend on aggregate behaviour. That idea is not tested here. Per `@concepts/gambling-wiki-scope.md`, this page is a shelf item, not a model to wire. It sits next to the MFG survey `@sources/arxiv-2611.01754-mean-field-games-optimization-2026-11-03.md` and the meshfree solver `@sources/arxiv-monotone-meshfree-particle-method-mean-field-games-2611.15132.md`.

## Snippets

> "Many problems in economics, finance, and operations research involve deciding when to stop a stochastic process, under limited model knowledge and competition from other agents." [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.1]

> "Under the contractivity condition L/λ < 1, both exact schemes converge from any initial strategy to the unique regularized equilibrium: geometrically for best-response iteration and polynomially for fictitious play." [Source: … p.2–3]

## Dead Ends

- Treating optimal stopping as a betting edge. The paper studies population timing equilibria, not a wagering product.
- Adding a cross-link to `@osint-wiki`. The result has no direct use for the quant stack.
