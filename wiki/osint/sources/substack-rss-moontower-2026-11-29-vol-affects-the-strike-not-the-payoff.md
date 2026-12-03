---
title: "Moontower Meta — vol affects the strike, not the payoff"
type: source
related:
  - concepts/vertical-spread-1sd-payout-invariance.md
  - concepts/option-surface-vs-stock-price.md
  - sources/substack-rss-moontower-2026-11-29-moontower-338.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | vol affects the strike, not the payoff |
| Author | Kris Abdelmessih (Moontower) |
| Type | Substack, RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-11-29-vol-affects-the-strike-not-the-payoff.md` |
| Retrieved | 2026-11-29 |
| Published | 2026-11-29 |
| Read status | read |

## Narrative

### The question

If volatility rises, does a vertical spread set 1 standard deviation out of the money pay higher odds? Answer: no. Volatility sets where the 1-SD strike is. A higher vol puts the 1-SD move further away in dollar space, but the payoff and its probability do not change in theory. [Source: substack-rss-moontower-2026-11-29-vol-affects-the-strike-not-the-payoff.md]

### The arithmetic

For a 30-day option, 1 SD is about a 4.8 percent move at 17 vol and about a 25 percent move at 86 vol. With no skew, the chance of finishing beyond the 1-SD point is 15.9 percent at any vol. So a spread sitting on the 1-SD line pays `84.1 / 15.9 = 5.3 to 1` at any vol. [Source: substack-rss-moontower-2026-11-29-vol-affects-the-strike-not-the-payoff.md]

### What moves the payout

Only implied skew moves the payout off 5.3. Implied skew is the market's adjustment away from the Black-Scholes Gaussian assumption. In the data (55,000 spreads on 1,600 names since 2022, from the Options Almanac), the 1-SD move grows about 5x from the lowest to the highest vol bucket, but call payouts barely move. Put payouts move a little: low-vol names, mostly indexes and big caps, carry the steepest put skew, which makes the bought put cheap relative to the sold put, so the spread is cheap and pays more. As vol rises, skew tends to flatten, so the spreads are worth more and pay less. [Source: substack-rss-moontower-2026-11-29-vol-affects-the-strike-not-the-payoff.md]

### Read for the workflow

This corrects a common intuition in the Moontower Verticals Workflow. The practical rule: do not expect higher vol to raise 1-SD spread odds; the change comes from skew, not from vol.
