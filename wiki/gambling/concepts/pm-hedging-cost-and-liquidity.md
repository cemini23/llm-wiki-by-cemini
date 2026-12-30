---
title: "Event-contract hedging — when the premium costs what the loss costs"
type: concept
tags: [concept, prediction-markets, hedging, liquidity, capital-efficiency, kalshi]
keywords: [effective price, displayed price, order-book depth, block trade, basis, capital efficiency, MLB lockout]
related:
  - sources/substack-rss-event-horizon-2026-12-10-hedging-on-the-mlb-lockout-makes-sense-but-is-it.md
  - concepts/pm-federal-state-jurisdiction-2026-12.md
  - entities/platforms/kalshi.md
  - concepts/pm-kalshi-hedging-map-bloomberg-2026-12.md
maturity: draft
created: 2026-12-10
updated: 2026-12-30
---

## Raw Concept

The question this page answers: **when is a prediction-market position an actual hedge, and when is it a lottery ticket with an insurance label?** A 2026-12-10 Event Horizon post on MLB lockout markets gives a worked example with real numbers. This page generalises from it.

## Narrative

### The distinction that decides everything

A hedge transfers a loss you already face. A bet creates a risk you did not have. The Market sells the same instrument either way. What separates them is **price and size**, not intent.

Three numbers decide it:

| Number | Question |
|---|---|
| Displayed price | What does the top of the book say? |
| Effective price at your size | What do you actually pay per 1 USD of payout after walking the book? |
| Premium as share of the exposure | What does the cover cost against the loss it covers? |

If the premium approaches the exposure, it is not a hedge. It is a second position with the same downside.

### The worked example

The market is "the season does not start before 30 June", roughly a 50% event.

| Step | Value |
|---|---|
| Displayed price | 51 cents |
| Intended stake | 10,000 USD |
| Profit if the event happens | about 450 USD |
| Effective price | about 96 cents per 1 USD of payout |

At a 51-cent price the stake should buy about 19,600 USD of payout. At 96 cents it buys about 10,400 USD. The 45-cent gap is the **liquidity cost**, not a fee and not a spread you can see on the screen.

Now ask what happens to a business with a 10,000 USD exposure. It commits about 10,000 USD to receive about 10,400 USD if the loss occurs. The cover is about 4.5% of the exposure, and the premium is itself at risk if the lockout does not happen. So the "hedge" both fails to cover the loss and adds a new one.

The second market in the same post, "no games played in 2027" at **26%**, has more depth and is called feasible. The trade-off moves but does not vanish: the business locks capital for months and holds to settlement.

### Why depth does not solve itself

Kalshi's answer to the post is maker rewards plus **block trades** for orders larger than the book handles. Both improve execution. Neither changes the economics for a small hedger:

- Maker rewards deepen the book over time; they do not subsidise a large immediate taker order.
- A block trade executes at or near the current price. It moves the size problem, not the price problem.
- A business that needs the cover now cannot wait for the book to deepen.

### The general rule

**A market can be economically meaningful and still unusable as a hedge.** Price discovery has value even when the instrument is too thin to transfer risk. Keep the two claims separate:

1. Is the underlying worth a market? (Usually yes: season timing, weather, elections.)
2. Can an exposed party actually buy cover at a price below its expected loss? (Often no.)

### Checklist before calling a position a hedge

- Compute the effective price at your size, not the displayed price.
- Compare the premium with the exposure it covers. If the ratio is near 1, stop.
- Check the capital lockup: when does the contract settle?
- Check whether the cover is partial. A 4.5% cover is a rounding error on a P&L.
- Check basis risk: does the contract settle on the same event that causes your loss? A "season start" contract and lost concession revenue are not the same variable.
- Ask whether the counterparty side exists at all. Thin books fail in the direction you need.

### The operator's own use

For an operator with a real position, the same arithmetic applies in reverse. Selling cover into a thin book is where the 45-cent gap pays. That is a market-making question, not a hedging question, and it carries the usual inventory risk. See @concepts/pm-proper-scoring-clob-profitability.md for the quoting side and @concepts/vig-and-hold.md for the fee comparison against a sportsbook.

## Snippets

> "Despite the displayed price of 51 cents, the lack of liquidity results in an effective cost of roughly 96 cents per dollar of potential payout."
[Source: @sources/substack-rss-event-horizon-2026-12-10-hedging-on-the-mlb-lockout-makes-sense-but-is-it.md]

> "The existence of a market doesn't mean that it's a practical financial instrument for the people and businesses that stand to benefit most from it."
[Source: @sources/substack-rss-event-horizon-2026-12-10-hedging-on-the-mlb-lockout-makes-sense-but-is-it.md]

## Dead Ends

- Quoting the displayed price as the cost of a hedge. Depth is the price for size.
- Assuming a block trade fixes the economics. It fixes the fill, not the premium-to-exposure ratio.
- Treating "there is a market" as "there is cover". The two claims are independent.
