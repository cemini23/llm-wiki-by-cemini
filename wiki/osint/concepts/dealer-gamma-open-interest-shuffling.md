---
title: "Shuffling open interest — dealer gamma when market makers share a position"
type: concept
related:
  - sources/substack-rss-moontower-2026-12-13-shuffling-open-interest.md
  - sources/substack-rss-moontower-2026-12-13-moontower-340.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how can open interest fall by only half when a whole option position is rolled, and what does that mean for dealer gamma?

From Moontower Meta, "shuffling open interest" (2026-12-13), with a Moonbot KWEB example.

## Narrative

The post shows a **Moonbot** (moontowerai agent) response to a KWEB prompt. The useful behaviours were: admitting that OI changes cannot show which side initiated; using the OTM put on the same strike when call IVs are noisy; flagging that mid-price IVs move on wide quotes (Jan 20C quoted 1.72–2.38); and stating which part of the question it skipped.

The author then explains an open-interest puzzle: the full traded OI implies a whole position was rolled, yet the original OI fell by only **half**. Mechanism:

1. A customer trades with MarketMakerA.
2. MarketMakerA unloads half the position to MarketMakerB.
3. When the customer closes, they trade only with MarketMakerA.
4. The residual OI is MarketMakerA and MarketMakerB facing each other with **opposite** positions.
5. When they shared the original trade, both were on the **same** side.
6. Dealer hedging on that strike could go from about **17k worth of options** to a **net effect of zero** if the two cancel.

The caveat: KWEB is a China internet ETF and does not hold all outstanding greeks. FXI has more option interest, and PDD and BABA have optionable ADRs. Dealer-gamma measures should be kept proportional to total liquidity in the underlying options reference; GLD is a bad example because futures options and OTC dominate — unless the London/CME gold arb window is severed, as in the 2020 transport shutdowns.

Limits: one illustrative example, not a study. `[TENTATIVE]`. No CeminiSuite parameter; a caution for OI-based tools.

## Snippets

> "The residual OI is now MarketMakerA and MarketMakerB facing each other as counterparties with opposite positions." [Source: substack-rss-moontower-2026-12-13-shuffling-open-interest.md]
