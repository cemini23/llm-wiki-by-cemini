---
title: "Moontower Meta — shuffling open interest (2026-12-13)"
type: source
related:
  - concepts/dealer-gamma-open-interest-shuffling.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-12-13-shuffling-open-interest.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | shuffling open interest |
| Author | Moontower Meta (Kris Abdelmessih) |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-12-13-shuffling-open-interest.md` |
| URL | https://moontowermeta.com/shuffling-open-interest/ |
| Published | 2026-12-13 |
| Read status | read |

## Narrative

### The Moonbot example

The post shows an example from **Moonbot**, the options-trading agent in `moontowerai`, tuned with the author's evals. The prompt asks Moonbot to explain a trade in the Notable OI Changes tool for the **KWEB** ETF, given volume and change in open interest, and to report how strike vols changed the previous day.

The author highlights the tuned behaviours:

- **Admits limits:** "Buyer or seller is unknown. OI changes can't show which side initiated."
- **Uses the right vols:** for strikes where calls are deeply in the money, it reads the put IV on the same strike because call IVs are noisy.
- **Flags quote-width noise:** the Jan 20C quote is 1.72–2.38, and mid-price IVs move a lot on wide quotes.
- **States what it skipped:** it did not answer the IV-timing question and says the table is not exactly the period asked about.

### The open-interest puzzle

The author's commentary: the full size of OI traded suggests the whole position was rolled, but the original OI fell only by **half**.

His explanation:

1. A customer trades with MarketMakerA.
2. MarketMakerA unloads half the position to MarketMakerB.
3. When the customer closes the position, they trade only with MarketMakerA.
4. The residual OI is now MarketMakerA and MarketMakerB facing each other with opposite positions.
5. When they first shared the original trade, both were on the same side.
6. Dealer hedging on that strike could go from about **17k worth of options** to a **net effect of zero** if they cancel out.

He adds the scaling caveat: KWEB is a China internet ETF and does not represent all outstanding greeks. FXI has more option interest, and KWEB's largest holdings such as PDD and BABA have optionable ADRs. Dealer-gamma measures must be kept proportional to total liquidity in the underlying options reference. His example: dealer gamma in GLD is misleading because futures options and OTC liquidity are much larger — unless the gold arb window between London (GLD) and CME (NY) is severed, as in the 2020 transport shutdowns.

### Where it belongs

New concept `concepts/dealer-gamma-open-interest-shuffling.md`. Useful as a caution for any OI-based options or market-structure tool.

### Limits

- One illustrative example, not a study. The OI interpretation is the author's. `[TENTATIVE]`
- Moonbot's full response is an image in the capture and is not readable; only the quoted lines are available.
- No direct CeminiSuite parameter. The Moonbot reference is external.

## Snippets

> "Buyer or seller is unknown. OI changes can’t show which side initiated." [Source: substack-rss-moontower-2026-12-13-shuffling-open-interest.md]

> "It looks like the full size of the OI traded, meaning the whole position was rolled… but the original OI only fell by half" [Source: substack-rss-moontower-2026-12-13-shuffling-open-interest.md]

> "The residual OI is now MarketMakerA and MarketMakerB facing each other as counterparties with opposite positions." [Source: substack-rss-moontower-2026-12-13-shuffling-open-interest.md]

## Dead Ends

- No GuruWatcher or CeminiSuite parameter. Watch item for options OI interpretation.
