---
title: Moontower Meta — on rebalancing
type: source
related:
  - sources/substack-rss-moontower-2026-12-06-moontower-339.md
  - concepts/rebalancing-and-volatility-drag.md
updated: 2026-12-06
read_status: deep-read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | on rebalancing |
| Author | Kris Abdelmessih (Party at the Moontower) |
| Publisher | Moontower Meta (Substack RSS) |
| Published | 2026-12-06 |
| File | `substack-rss-moontower-2026-12-06-on-rebalancing.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-12-06-on-rebalancing.md` |
| URL | https://moontowermeta.com/on-rebalancing/ |
| Read status | deep-read |

## Narrative

This is the one piece in the wave with real quantitative content. It answers a narrow question: does rebalancing create return? The answer is no, but it does lift the median outcome.

### The simulation

The author cites a simulation of 300,000 ten-year monthly paths. The asset has zero expected arithmetic return and 20% annualized volatility. It compares three strategies:

| Strategy | Mean ending value | Median |
|---|---|---|
| $100 in cash | $100 | $100 |
| $50/$50, rebalanced monthly | $100 | negative, better than buy-and-hold |
| $50/$50, buy-and-hold | $100 | negative, worse |

The mean of both risky strategies is $100. Rebalancing cannot turn a zero expected return into a positive one.

The median is where the strategies differ. Buy-and-hold lets the weight drift to 67/33 or 33/67. That drift skews the outcome distribution. Repeated rebalancing back to 50/50 limits the chance of a large lucky run, and so raises the return of the likely outcome.

### The arithmetic

The identity:

`Geometric return = Arithmetic return − σ²/2`

With σ = 15%, the drag term is about 1.125%.

### Worked example

A stock goes up 20% or down 10% with equal probability each period. The expected arithmetic return is +5%.

| Case | Arithmetic return | Typical compounded path | Per-period result |
|---|---|---|---|
| 100% stock | +5% | 1.2 × 0.9 = 1.08 | √1.08 − 1 ≈ 3.92%, drag ≈ 1.08% |
| 50% stock / 50% cash, rebalanced | +2.5% | 1.10 × 0.95 = 1.045 | √1.045 − 1 ≈ 2.23%, drag ≈ 0.27% |

The drag falls by nearly a factor of four because σ halves to 7.5% and drag scales with σ². The return also falls, by a factor of two.

On the same up-then-down path, starting at $100:

- **Unrebalanced:** $50 stock rises to $60, then falls to $54; plus $50 cash → $104.
- **Rebalanced:** after the up move, sell $5 of stock to return to $55/$55; the $55 stock falls to $49.50; plus $55 cash → $104.50.

The extra $0.50 is the $5 trimmed after the up move, which dodged the 10% fall. If the path is down first, topping up earns the same $0.50 on the bounce. Rebalancing sells what just rose and buys what just fell.

### The warning

Rebalancing underperforms if one asset trends relentlessly. It trims a persistent winner or adds to a loser on its way to zero. It does better when the market mean-reverts. The author pairs it with long-trend or long-volatility strategies, as a risk-management layer.

The simulation figures are one secondary account of another author's work, so tag them `[TENTATIVE]`. The identity is standard. Nothing in this post changes a live project, but it is a clean reference for sizing and rebalancing behaviour.

## Snippets

> "Rebalancing pulls your compounded return, the thing you actually care about, up toward the expected arithmetic return. The arithmetic return is a ceiling. You can't turn a zero or negative arithmetic return into a positive compounded return." — [Source: substack-rss-moontower-2026-12-06-on-rebalancing.md]

> "Geometric return = Arithmetic return – σ²/2" — [Source: same]
