---
title: "Rebalancing and volatility drag — lift the median, not the mean"
type: concept
related:
  - sources/substack-rss-moontower-2026-12-06-on-rebalancing.md
  - concepts/compounding-through-risk-not-return.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: does periodic rebalancing add return, and if so, how?

Source: @sources/substack-rss-moontower-2026-12-06-on-rebalancing.md (Kris Abdelmessih, Moontower Meta, 2026-12-06). One secondary account of another author's simulation, so treat the simulation numbers as `[TENTATIVE]`. The identity is standard.

## Narrative

### The identity

Compounded (geometric) return equals arithmetic return minus half the variance:

`Geometric return = Arithmetic return − σ²/2`

The drag term scales with σ². At σ = 15%, the drag is about 1.125% a year.

This is the arithmetic form of the tail-first doctrine on @concepts/compounding-through-risk-not-return.md: risk is the tractable lever. Here the lever has an explicit coefficient.

### What rebalancing does and does not do

Rebalancing cannot create expected return. It moves the compounded return up toward the arithmetic return, which is a ceiling.

In the cited simulation — 300,000 ten-year monthly paths, zero expected arithmetic return, 20% annualized volatility — both the rebalanced and the buy-and-hold 50/50 strategies have a mean ending value of $100. Both have a negative median, and buy-and-hold is worse.

So the gain is in the shape of the distribution, not the mean:

- Buy-and-hold lets the weight drift to 67/33 or 33/67. This skews the outcomes.
- Repeated rebalancing holds the intended size. That limits the chance of a large lucky run and raises the return of the likely outcome.

### The size tradeoff

Halving σ cuts the drag by about four times (σ²) but cuts the return by two times (σ). The worked example:

| Allocation | Arithmetic return | Typical compounded return | Drag |
|---|---|---|---|
| 100% risky asset | +5.0% | ≈ 3.92% | ≈ 1.08% |
| 50% risky / 50% cash, rebalanced | +2.5% | ≈ 2.23% | ≈ 0.27% |

Cash has no expected return, so this tradeoff is pure risk reduction. The author's note follows: a diversifier with a positive expected return is much more valuable, because it lowers σ² without halving the return.

### Where rebalancing loses

Rebalancing underperforms when one asset trends without a reversal. It trims a persistent winner, or adds to a loser on its way to zero. It does better when the market mean-reverts. Use it as a risk-management layer next to trend or long-volatility strategies, not as a return source.

### Use in this workspace

No project change is needed. Two uses:

- A clean reference for any sizing or rebalancing rule in the PM/Kalshi retail bots.
- A reminder that a backtested "rebalancing bonus" on a mean-reverting sample may be a property of the sample, not of the rule.

[OPEN QUESTION 2026-12-06] No workspace return series was tested against the σ²/2 identity. A quick check on the XSP lane would settle whether realised drag matches the formula.

## Snippets

> "Rebalancing pulls your compounded return, the thing you actually care about, up toward the expected arithmetic return. The arithmetic return is a ceiling." — [Source: substack-rss-moontower-2026-12-06-on-rebalancing.md]
