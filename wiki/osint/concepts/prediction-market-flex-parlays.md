---
title: Flex parlays — accepting losing legs for a smaller payout
type: concept
maturity: draft
related:
  - sources/substack-rss-event-horizon-2026-12-02-kalshi-is-preparing-to-offer-flex-parlays-that-a.md
  - entities/platforms/kalshi.md
  - concepts/parlay-market-making.md
  - concepts/prediction-market-venue-competition-2026.md
updated: 2026-12-03
---

## Raw Concept

Question this page answers: what is a flex parlay, who offers it, and what does it mean for a market maker?

Source: `@sources/substack-rss-event-horizon-2026-12-02-kalshi-is-preparing-to-offer-flex-parlays-that-a.md`.

## Narrative

### Definition

A flex parlay pays out even if some legs lose. A user builds a parlay with "x" legs and the product still pays if only "y" of the x hit, at a reduced payout. It is a partial-credit structure on a multi-leg bet.

### Kalshi's move

A Kalshi CFTC filing would allow "flexible" combos. Combo products were already about 70 percent of Kalshi's notional volume over the trailing 30 days, so flex is an extension of the dominant product.

### Comps

Progressive parlays (DraftKings), flex parlays (Caesars, Hard Rock Bet), flexed payouts (Underdog) and Flex Plays (PrizePicks). The structure is standard in sports betting and pick'em.

### Market-making implication

A flex parlay is a basket of correlated binary legs with a payout that is a step function of the number of correct legs. Pricing it needs the joint distribution across legs, not a product of independent probabilities. Correlation and same-game legs matter more than in a standard parlay, because the payout no longer requires all legs. See `@concepts/parlay-market-making.md`.

### The hedging tension

The newsletter notes the gap between flex as entertainment and combos as an economic or hedging tool. Flex widens that gap, because it is further from a hedge and closer to a lottery ticket with partial refunds. `[TENTATIVE]`
