---
title: "Robust hedging of variance-budget claims with fixed-date variance options (arXiv 2612.26659)"
type: source
related:
  - concepts/timer-options-variance-budget-hedging.md
  - concepts/robust-superhedging-conditional-return-supports.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Robust hedging of variance-budget claims with fixed-date variance options |
| Authors | Wenqing Zhang (China Three Gorges University) |
| Type | Preprint, arXiv 2612.26659v1 [q-fin.MF] |
| arXiv | 2612.26659, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf` |
| URL | https://arxiv.org/abs/2612.26659 |
| Pages | 54 |
| Read status | read |

## Narrative

The paper studies robust hedging of a timer-style equity claim that pays when accumulated variance reaches a budget B. Stock trading stops when the budget is reached, but variance options settle on fixed calendar dates. Under speed bounds α ≤ variance rate ≤ β, the author characterizes attainable joint laws of timer maturity R and terminal stock price, and gives an exact recursion on consecutive date intervals. [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf pp.1-2]

**Variance-option quotes.** With variance options trading at bid and ask, the paper characterizes which maturity marginals fit the quotes when options settle at or after the latest possible maturity, and extends every admissible stock-and-clock model to fit them. Under an interior condition on attainable quote vectors, calibrated expectations converge. Sampled variance-option portfolios give no reduction in superhedging prices on sufficiently fine grids; for a single straddle with enough slack at its ask, stock and cash alone give the superhedging price on every fine grid. [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf pp.1-3]

**Sharp example.** In a two-date example, the continuous-monitoring price is one half and the sampled superhedging price is one, while the upper calibrated expectation still converges to one half. The historical SPX straddle quotes reported by Carr et al. (2011) illustrate how constraints affect an equity coupon. [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf pp.2-3]

**Why it matters.** It is a theory paper on model-free hedging boundaries for timer/variance-budget claims; useful for understanding where discrete variance settlement breaks continuous-time hedges. It gives no empirical trading strategy or live signal. [TENTATIVE] Analytical results are proved; the numerical SPX illustration is a single historical quote set. [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf p.2]

**Fit.** New concept `@concepts/timer-options-variance-budget-hedging.md`; also adjacent to `@concepts/robust-superhedging-conditional-return-supports.md`.

## Snippets

> "An equity claim pays when accumulated variance reaches a budget. Stock trading then ends, but variance options settle on fixed dates." [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf p.1]

> "In a two-date example the continuous-monitoring price is one half and the sampled superhedging price is one." [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf p.2]

> "Under an interior condition on attainable quote vectors, calibrated expectations converge, whereas sampled variance-option portfolios give no reduction in superhedging prices on sufficiently fine grids." [Source: arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.pdf p.1]
