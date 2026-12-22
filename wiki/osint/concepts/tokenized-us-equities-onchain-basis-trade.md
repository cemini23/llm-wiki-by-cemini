---
title: Tokenized US equities — onchain basis trade for crypto natives
type: concept
tags: [concept, crypto, equities, basis-trade, tokenization, k67]
keywords: [tokenized-stocks, basis-trade, truenorth, onchain-equities, 1b-tvl]
related:
  - sources/trading-posts-compilation-38-2026-05-26.md
  - concepts/tokenized-fixed-income-price-discovery.md
  - sources/arxiv-tokenized-fixed-income-admissibility-2606.13822-2026-06-16.md
  - sources/substack-rss-wublock-2026-11-26-cz-qa-bnbs-rocky-debut-startup-lessons-and-web3s.md
  - sources/substack-rss-wublock-2026-11-28-weekly-project-updates-layerzero-launches-mainne.md
  - sources/substack-rss-wublock-2026-11-27-wublockchain-weekly-uk-plans-to-bar-cex-executed.md
  - sources/substack-rss-wublock-2026-12-02-yi-he-binances-biggest-threat-always-comes-from.md
  - sources/substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md
maturity: draft
created: 2026-05-26
updated: 2026-12-22
---

## Relations

- @sources/trading-posts-compilation-38-2026-05-26.md — Post 23 (@get_truenorth)
- @concepts/tokenized-fixed-income-price-discovery.md — K118: Treasury wrapper admissibility + reconciliation discipline
- @sources/arxiv-tokenized-fixed-income-admissibility-2606.13822-2026-06-16.md — K118 source

## Raw Concept

K67 Post 23: tokenized US stocks crossed **~$1B TVL** in ~8 months (2026 claim [TENTATIVE]). For crypto-native traders, edge may sit in **onchain basis** (spot token vs perp / borrow / bridge arb) rather than directional stock picking.

## Narrative

K67 Post 23 is a promotional flag, not a venue notebook: **~$1B TVL** in tokenized US stocks (~8 months) remains `[TENTATIVE]` single-thread. The steal is the *trade class* — onchain basis (token vs perp / borrow / bridge) for crypto-native flow — not directional equity picking on CeminiSuite.

Do not treat a tokenized-stock “discount to the tape” as a yield or alpha signal until the K118 pipeline is applied: (1) **measurement reconciliation** (day-count, fees, NAV lag, maturity mismatch can be tens of bps by themselves), then (2) **price-discovery admissibility** (serial dependence + idiosyncratic dispersion — not obviously an accounting republish). Tokenized Treasuries: of four products with history, **exactly one** passed admissibility. Equities wrappers inherit the same failure mode.

WuBlock Q2 leftover (2026-08-20, wiki-only): RWA/equity **perps** printed ~$22.3B/day on sampled days (SanDisk ~$6.4B + SK hynix ~$4B). That is a derivatives tape on memory names, not proof the spot token TVL figure is clean. **No xsp scp.** No prod tokenized-equity feed.

Cemini posture: **monitor / REFERENCE**. Cross-asset desk only if a reconciled, admissible feed actually lands.

### OKXICE day-one tape — thin, and one-wallet concentrated (2026-11-28)

OKX and ICE launched a tokenized-stock venue, OKXICE, on 23 November. First-day volume through the US close was about **$1.64 million**, with tokenized stocks from Circle, Strategy, Robinhood and Coinbase at about **99 percent** of it. One wallet, suspected to belong to the platform's liquidity provider, generated **93 percent** of volume. 113 assets are to list in phases. Separately, on debut 56 of 62 listed companies objected, and Nasdaq plans an issuer-centric tokenized-stock model for Q2 2027.

The measurement point matters more than the volume. A single wallet at 93 percent of a day-one tape means the print is a market-maker book, not price discovery. That is the same admissibility failure the K118 pipeline checks for: do not read a thin, single-venue, one-counterparty tape as a stock price signal. [Sources: @sources/substack-rss-wublock-2026-11-28-weekly-project-updates-layerzero-launches-mainne.md, @sources/substack-rss-wublock-2026-11-27-wublockchain-weekly-uk-plans-to-bar-cex-executed.md]

## Snippets

> "For crypto natives, the real alpha lives in onchain basis trade." [Source: Posts.docx K67 Post 23, @get_truenorth — TENTATIVE]
