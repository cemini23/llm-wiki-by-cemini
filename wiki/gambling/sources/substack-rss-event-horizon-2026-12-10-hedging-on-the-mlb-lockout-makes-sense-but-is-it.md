---
title: "Event Horizon — hedging an MLB lockout at 96 cents per dollar of payout (2026-12-10)"
type: source
related:
  - concepts/pm-hedging-cost-and-liquidity.md
  - entities/platforms/kalshi.md
  - sources/substack-rss-event-horizon-2026-12-09-conflicting-defense-bill-texts-raise-questions-a.md
maturity: draft
read_status: read
created: 2026-12-10
updated: 2026-12-10
location: cemini-egress-fi:/opt/cemini-bulk/research/gambling/substack-rss-event-horizon-2026-12-10-hedging-on-the-mlb-lockout-makes-sense-but-is-it.md
verdict: REFERENCE — hedging arithmetic on a thin book; the lockout itself is unresolved
---

## Raw Concept

| Field | Value |
|---|---|
| **Title** | Hedging On The MLB Lockout Makes Sense. But Is It Practical? |
| **Publisher** | Event Horizon (nexteventhorizon.substack.com) |
| **Published** | 2026-12-10T12:02Z |
| **Tier** | Free RSS teaser (full post readable) |
| **URL** | https://nexteventhorizon.substack.com/p/hedging-on-the-mlb-lockout-makes |
| **Retrieved** | 2026-12-10 |

## Narrative

### The markets

Kalshi lists two main markets on a potential 2027 season disruption: **"When will the season start?"** and **"How many games will be played?"** Polymarket US and Polymarket international list similar markets, but the post reports no trading there yet, or none observed. Polymarket is a partner of MLB, and MLB's own position is not known. [TENTATIVE — single source]

**The event itself is unresolved.** A lockout is a possibility, not a fact, and the season start is unknown. Everything below is a price on a future that has not happened. `[NEEDS VERIFICATION 2026-12-10 — whether a lockout occurs and when the 2027 season starts]`

### The hedging arithmetic, as reported

The post picks one leg: **"NO, the season starts before June 30"** — that is, the trader pays to be paid if the season does **not** start before 30 June. The author describes this as roughly a **50%** market.

| Step | Value |
|---|---|
| Intended stake | 10,000 USD |
| Displayed price | 51 cents |
| Profit if the outcome happens | about **450 USD** |
| Effective cost from thin liquidity | about **96 cents per 1 USD of potential payout** |

The arithmetic is the whole point. At a 51-cent fair price, 10,000 USD of risk should buy about 19,600 USD of payout. At an effective 96 cents per dollar of payout it buys about **10,400 USD**. So a 10,000 USD stake returns roughly 450 USD if the event happens, and loses the stake if it does not.

For a business trying to offset a **10,000 USD** loss, the post states the business "would have to put up more than 10,000 USD in capital at current prices", and if the trade is wrong it "just loses that money". Read plainly: the hedge costs close to the size of the loss it covers, and it still pays only a small fraction of that loss. At a 96-cent effective price the hedge recovers roughly 4.5% of the exposure per dollar of premium, and the premium itself is at risk.

**The second market.** "No games played" in 2027 trades at **26%** YES. The post reports **more liquidity** here, and calls it feasible, but still a long capital lockup if the business holds to settlement. No arithmetic is given for this leg beyond the price.

**What Kalshi says.** Kalshi is adding maker rewards to boost order-book liquidity. For orders larger than the book can handle, it says it connects the business to a market maker and executes a **block trade** at or near current prices. The post grants that as plausible and still argues capital efficiency does not improve enough: "The existence of a market doesn't mean that it's a practical financial instrument for the people and businesses that stand to benefit most from it."

### The judgement the post makes

- **Yes, it is a legitimate use case.** Whether the season happens and when it starts affects many businesses, including prediction markets themselves. Price discovery on that question has real value to fans, players and teams.
- **No, it is not practical yet** for the small businesses most exposed. Two named problems: **liquidity** and **capital efficiency**.
- **Leagues are probably not enthusiastic.** The post names two concerns: fans betting on a labour dispute, and insider trading. It notes the difficulty of believing that leagues welcome trading on their own labour disputes, even with genuine hedging utility.
- **The general lesson:** a market can be economically meaningful and still be unusable as a hedge at its current depth.

### The rest of the issue

- **Defense bill.** Still two versions. The House text has no prediction-market definition that names sports; the Senate text does. Politico reports House Republicans began the process to bring their defense bill to the floor for a vote **as early as Thursday**, that separate vehicles are moving in both chambers, and that the bill is tied to a spending patch needed by **Friday** to avoid a shutdown. No reconciled text. `[NEEDS VERIFICATION 2026-12-10]`
- **Kalshi and CFTC impartial access.** Kalshi told the CFTC in a letter that federal law must override state geofencing orders, and argued for a strict application of a new interpretation of the impartial-access core principle rather than an exemption. A reported reading: Kalshi may be inviting the CFTC to force it back into states where courts banned its contracts.
- **NYC Council.** Kalshi, Polymarket, Coinbase, Novig and Gemini Titan agreed to testify under oath at the **14 December** joint committee hearing on marketing practices.
- **Polymarket v Utah.** Polymarket US filed a First Amendment suit in the US District Court for the District of Utah on 2026-12-08, arguing that its trades are protected speech.
- **Polymarket fundraising.** A 1bn USD round at a valuation above 20bn USD is held up, per the FT, on competition and political-backlash concerns.
- **SGX.** Singapore Exchange is preparing event contracts tied to financial metrics, and is seeking MAS approval under the Securities and Futures Act.
- **Volume, Tuesday 2026-12-08.** Kalshi 3.79B USD; parlays 70.7%, sports 10.1%, crypto 15.9%. Trailing seven-day: Kalshi 29B, Polymarket US 3.9B, DKeX 1.37B, CDNA 1.2B, Underdog 698.9M, Novig 624.2M, Rothera 463.2M, ProphetX 93.9M.

## Snippets

> "If I want to put $10,000 on the season not starting before June 30, I would make only about $450 in profit if that outcome happens. Despite the displayed price of 51 cents, the lack of liquidity results in an effective cost of roughly 96 cents per dollar of potential payout."
[Source: substack 2026-12-10]

> "a business looking to offset $10,000 in losses if the season doesn't start before June 30 would have to put up more than $10,000 in capital at current prices. And if the trade ends up being wrong, the business just loses that money."
[Source: substack 2026-12-10]

> "The existence of a market doesn't mean that it's a practical financial instrument for the people and businesses that stand to benefit most from it."
[Source: substack 2026-12-10]

## Dead Ends

- Treating the displayed price as the cost. On a thin book the effective price is what you pay for the size you need.
- Calling this a hedge without the premium. A 96-cent effective price means the cover costs about what the loss costs.
- Stating a lockout or a season start as fact. Neither has happened on 2026-12-10.
