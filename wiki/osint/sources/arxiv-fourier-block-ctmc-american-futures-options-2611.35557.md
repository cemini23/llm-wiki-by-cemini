---
title: "Fourier-Block CTMC pricing of American futures options under jump-diffusion (arXiv 2611.35557)"
type: source
related:
  - concepts/fourier-block-ctmc-american-option-pricing.md
  - concepts/options-derivatives.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Fourier-Block CTMC Pricing of American Futures Options under Jump-Diffusion Models |
| Author | Shunyi Wang, Junyi Zhou, Qiang Niu, Yi Hong |
| Type | arXiv preprint, q-fin.CP |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2611.35557-fourier-block-ctmc-pricing-of-american-futures-o.pdf` |
| Retrieved | 2026-12-03 |
| Pages | 71 |
| Read status | read (abstract, introduction, method frames) |
| arXiv | 2611.35557v1, 26 Nov 2026 |

## Narrative

### Problem

American futures-option pricing under stochastic volatility and jumps needs repeated propagation of option values over a joint price-variance grid. With `Nx` price nodes and `Nv` variance nodes, the generator `Q` has dimension `Nx*Nv`. Between exercise dates the method applies `exp(dt*Q)` to the value surface, discounts, then compares continuation against immediate exercise. That repeated large-matrix exponential is the bottleneck. [Source: arXiv 2611.35557 p.1-2]

### Method

The authors build a periodic continuous-time Markov chain (CTMC) and exploit conditional translation invariance in the transformed price coordinate. On a uniform periodic price grid, a discrete Fourier transform exactly reduces the `(Nx*Nv) x (Nx*Nv)` matrix-exponential problem to `Nx` independent `Nv x Nv` problems. Crucially, each small block keeps all variance states and their coupling, so there is no directional splitting. [Source: arXiv 2611.35557 p.3]

The generator is written as `Qh,per = Qh_V (x) I_Nx + diag_j(Cj) + I_Nv (x) CJ`. The conditional price matrices `Cj` and the jump matrix `CJ` are circulant, while `Qh_V` keeps the full variance coupling. A DFT in the price coordinate then gives the exact finite-state similarity reduction. [Source: arXiv 2611.35557 p.3]

### Why it matters

- **Exact reduction, not an approximation.** The Fourier step is exact for the periodic CTMC; the CTMC itself is the approximation to the continuous model.
- **Unsplit alternative.** It competes with price-variance operator splitting, which approximates the joint semigroup by successive lower-dimensional actions. This method keeps the full variance coupling inside each frequency block.
- **Structural stability.** The conservative generator gives positivity, contractivity and stability of the Bermudan stopping recursion.
- **Reuse.** Block propagators can be cached by exercise interval, and strike normalization lets compatible contracts share a propagator.

### Evidence

The paper verifies the Fourier-block representation against direct matrix-exponential propagation of the identical periodic generator to machine precision. It reports favourable cost-discrepancy performance against endpoint-CTMC, operator-splitting and PROJ implementations in the tested configurations. It proves sequential convergence to the continuous-model American put value under stated Feller, mesh, expanding-domain, jump-winding and exercise-mesh conditions. Empirical calibration uses Shanghai Futures Exchange gold options. [Source: arXiv 2611.35557 p.1]

### Read for the desk

This is a numerical-methods paper, not a strategy. Its relevance is to any pricing or risk engine that values American-style options on futures under Heston-with-jumps. The cost saving scales with the number of exercise dates and strikes priced against one calibration. A Python prototype against a PROJ baseline is `[OPEN QUESTION 2026-12-03]`.
