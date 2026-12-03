---
title: Volatility sets the 1-SD strike, not the spread payoff
type: concept
maturity: draft
related:
  - sources/substack-rss-moontower-2026-11-29-vol-affects-the-strike-not-the-payoff.md
  - sources/substack-rss-moontower-2026-11-29-moontower-338.md
  - concepts/option-surface-vs-stock-price.md
updated: 2026-12-03
---

## Raw Concept

Question this page answers: if volatility rises, does a vertical spread set one standard deviation out of the money pay better odds?

Source: `@sources/substack-rss-moontower-2026-11-29-vol-affects-the-strike-not-the-payoff.md`.

## Narrative

### The answer

No. Volatility sets where the 1-SD strike sits. Higher vol pushes that strike further away in dollar space, by exactly enough to keep the probability of finishing beyond it the same. With no skew, the chance of finishing beyond the 1-SD point is 15.9 percent at any vol, so a spread on the 1-SD line pays `84.1 / 15.9 = 5.3 to 1` at any vol.

For reference, a 30-day 1-SD move is about 4.8 percent at 17 vol and about 25 percent at 86 vol.

### What actually moves the payout

Implied skew. Implied skew is the market's adjustment away from the Black-Scholes Gaussian distribution. When the strikes do not trade at the at-the-forward vol, the spread price moves, and so does the payout.

### The empirical pattern

In 55,000 spreads on 1,600 names since 2022 (Options Almanac), the 1-SD move grows about 5x from the lowest to the highest vol bucket, but call payouts barely move. Put payouts move a little. Low-vol names, mostly indexes and large caps, carry the steepest put skew; a steep skew makes the sold put expensive relative to the bought put, so the spread is cheap and pays more. As vol rises, skew tends to flatten, so spreads cost more and pay less.

### Practical rule

Do not size a 1-SD vertical on the belief that higher vol raises its odds. Attribute any payout change to skew, and check the skew at the strikes you trade. See `@concepts/option-surface-vs-stock-price.md` for why the option surface carries the distribution the stock price hides.
