---
title: Robust hedging of variance-budget (timer) claims with fixed-date variance options
type: concept
related:
  - sources/arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.md
  - concepts/robust-superhedging-conditional-return-supports.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: when a claim pays on accumulated variance (a timer option) but variance options settle only on fixed dates, what can a desk guarantee when stock trading stops?

From Wenqing Zhang (arXiv 2612.26659, 16 December 2026). Source: `@sources/arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.md`.

## Narrative

A timer claim comes due when the stock accumulates a prescribed variance budget B. The desk can hedge in the stock until that random date and hold variance options on fixed dates. The open question is how much of a later settlement payment can finance the timer claim when stock trading stops at expiry and positions are held to settlement.

The paper bounds the variance accrual rate between α and β. Under these speed bounds it characterizes which joint laws of timer maturity and terminal stock price are attainable, and gives an exact recursion on consecutive date intervals: for possible dates ri and rj, the market must have ruled one out by variance time sij = B - rj - ri over (β - α). For options settling at or after the latest maturity, it characterizes which maturity marginals fit bid-ask quotes and extends every admissible stock-and-clock model to fit them.

The sharp counterintuitive result is settlement risk. Continuous variance earns at least (T - R)/β after the timer. On a finite fixing grid, remaining log returns can be arbitrarily close to zero, so sampled variance-option portfolios give no reduction in superhedging prices on fine grids. In a two-date example the continuous-monitoring price is one half and the sampled superhedging price is one. Under an interior condition on attainable quote vectors, calibrated expectations still converge.

The historical SPX straddle illustration uses quotes from Carr et al. (2011). This is a model-free hedging theory paper with no live strategy.
