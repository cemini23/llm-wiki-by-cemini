---
title: "Learning Mean-Field Games of Optimal Stopping via Entropy Regularization (arXiv 2612.32501)"
type: source
related:
  - concepts/optimal-stopping-mean-field-games.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/gambling/arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| **Title** | Learning Mean-Field Games of Optimal Stopping via Entropy Regularization |
| **Authors** | Jodi Dianetti (University of Rome Tor Vergata), Roxana Dumitrescu (ENSAE-CREST), Giorgio Ferrari (Bielefeld University), Renyuan Xu (Stanford University) |
| **Type** | Preprint, arXiv 2612.32501v1 [math.OC] |
| **arXiv** | 2612.32501v1, 19 December 2026 (title page dated 22 December 2026) |
| **Location** | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf` |
| **URL** | https://arxiv.org/abs/2612.32501 |
| **Pages** | 40 |
| **Read status** | read |

## Narrative

### What the paper is

A continuous-time **mean-field game (MFG) of optimal stopping** in which many agents choose when to stop a stochastic process, and each agent's payoff depends on the fraction of the population still active. It studies learning equilibria from observed paths and rewards under an **entropy regularization** with weight λ > 0. [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.1]

### Main results

- **Contraction criterion.** The population best-response map is Lipschitz with constant bounded by **L/λ**, where L measures population coupling. This gives the contraction condition **L/λ < 1** and quantifies how individual-response errors propagate through population updates. [Source: … p.2]
- **Two best-response methods.** An actor–critic (AC) method, and a new direct boundary (DB) method that fits the stopping boundary by minimizing the residual of an integral condition. Gradients use Malliavin calculus when coefficients are known; both methods run from observed data when coefficients are unknown. [Source: … p.2]
- **Convergence rates.** Under contractivity (L/λ < 1), best-response iteration converges geometrically at O((L/λ)^n) and fictitious play at O(n^{-(1-L/λ)}). Under Lasry–Lions monotonicity, fictitious play reaches exploitability O(n^-1) and averaged-strategy/best-response error O(n^-1/2) in discounted L2 distance (Theorem 4.6). The authors state these are the first finite-iteration bounds of this kind for continuous-time entropy-regularized stopping MFGs. [Source: … p.2–3]
- **Error propagation.** A uniform payoff loss Δ_k implies ε_k = sqrt(2Δ_k/λ). Under contractivity, a per-iteration error ε_k = O(δ) keeps accumulated error order δ, independent of the number of population updates. [Source: … p.2–3]

### Numerical experiments

Setup: T = 1, ρ = 0.20, λ = 1, entropy term −λY log Y. Two models: a symmetric ten-dimensional Ornstein–Uhlenbeck single-index game (drift −X, diffusion 0.45, 25 time nodes, 10 fictitious-play updates with α_n = 1/n, PDE grid of 121 state × 35 mass nodes), and an asymmetric eight-dimensional game with 20 Euler steps, Δt = 0.05, 8 starting policies, 60-step deviation search. [Source: … p.28–30]

| Setting | AC deviation gain [95% interval] | DB deviation gain [95% interval] |
|---|---|---|
| Known coefficients, FP | 0.00291 [0.00271, 0.00310] | 0.00483 [0.00465, 0.00501] |
| Observed data, FP: 2,400 × 100 | 0.00624 [0.00603, 0.00645] | 0.00617 [0.00592, 0.00641] |
| Observed data, FP: 1,920 × 125 | 0.00604 [0.00583, 0.00625] | 0.00552 [0.00531, 0.00574] |
| Observed data, online: 96,000 | 0.00750 [0.00724, 0.00777] | 0.00597 [0.00576, 0.00619] |

With known coefficients both recover the grid-PDE benchmark and AC has the smaller final gain. With observed data, DB reduces the deviation gain faster than AC. The paper states that the reported gains "do not certify equilibrium" and that the intervals condition on one training run. [Source: … p.28–32]

### Domain fit — weak

**This is a weak fit for gambling-wiki.** The paper is a pure continuous-time stochastic-control and game-theory result. Its motivation is exit and investment timing in energy markets and bank-run models; there is no sportsbook, casino, poker, DFS, best-ball, or prediction-market model, no calibration to betting data, and no market price or line. [Source: … p.1]

The only general bridge is conceptual: a prediction market or a crowded betting strategy is a population of agents whose payoffs depend on aggregate behaviour, which is the MFG setting. That bridge is not tested here. Record this as a shelf item next to the other MFG papers; make **no** cross-link to `@osint-wiki` because the result is not directly useful to the OSINT quant stack. See `@concepts/optimal-stopping-mean-field-games.md`.

## Snippets

> "First, the regularization yields Lipschitz continuity of the best-response map and its contractivity when the interaction is weak relative to the temperature." [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.1]

> "Under Lasry–Lions monotonicity, we obtain, to our knowledge, the first finite-iteration bounds on both exploitability and strategy error for fictitious play in continuous-time, entropy-regularized MFGs of optimal stopping." [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.2]

> "The reported gains concern the alternatives found by these searches and do not certify equilibrium." [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.30]

> "With observed data, DB reduces the measured gains from unilateral deviations faster than AC, possibly because it avoids the additional approximation error introduced by the critic's value-function estimation." [Source: arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.pdf p.3]

## Dead Ends

- Reading the deviation gain as an equilibrium certificate. The authors state the search does not certify equilibrium.
- Using the convergence rates without the structural assumption. The bounds require either L/λ < 1 contractivity or Lasry–Lions monotonicity; under monotonicity alone, best-response iteration has no guaranteed convergence.
- Treating this as a prediction-market or sports-betting model. It is a math-finance result with no market data.
