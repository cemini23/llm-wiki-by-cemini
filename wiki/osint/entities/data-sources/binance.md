---
title: Binance — spot and USD-M futures market data
type: entity
tags: [data-source, crypto, exchange]
keywords: [binance, websocket, cvd, order-book, usd-m-futures]
related:
  - concepts/polymarket-binance-oracle-latency-fusion.md
  - concepts/crypto-pair-trading-drl-shielded-execution.md
  - sources/arxiv-crypto-pair-trading-drl-shielded-2606-04574-2026-06-04.md
  - sources/trading-posts-compilation-18-2026-06-04.md
  - concepts/perp-dex-price-discovery-lead-lag.md
  - entities/tools/lighter-xyz.md
  - sources/substack-rss-wublock-2026-11-25-binance-co-ceos-address-634b-hack-fake-job-inter.md
  - concepts/crypto-custody-single-point-of-failure.md
  - sources/substack-rss-wublock-2026-12-01-cz-and-yi-he-in-bangkok-how-can-crypto-rebuild-c.md
  - sources/substack-rss-wublock-2026-12-02-yi-he-binances-biggest-threat-always-comes-from.md
  - sources/substack-rss-wublock-2026-12-03-cz-reflects-in-bangkok-on-binances-63-billion-ha.md
  - concepts/crypto-incident-disclosure-and-security-alliance.md
  - sources/substack-rss-wublock-2026-12-13-exclusive-inside-binances-2019-7000-btc-hack---h.md
maturity: draft
created: 2026-06-04
updated: 2026-12-22
---

## Relations

- @concepts/polymarket-binance-oracle-latency-fusion.md — K98 CVD/OBI leading signal for PM up/down
- @concepts/perp-dex-price-discovery-lead-lag.md — K108 Arrakis: Binance leads HL ~700 ms on perp fills [TENTATIVE]
- @sources/arxiv-crypto-pair-trading-drl-shielded-2606-04574-2026-06-04.md — USD-M futures 1h backtest venue

## Raw Concept

Canonical **crypto price + flow** feed referenced in PM latency-arbitrage operator posts and academic crypto pair-trading work (K98).

## Narrative

Public APIs: spot WebSocket (`stream.binance.com`), USD-M futures REST/WS for quant backtests. Cemini PM stack may consume spot ticks for BTC/ETH up/down fusion — wire per prod brief `2026-06-04_k98-pm-latency-fusion-queue-telemetry-cemini-prod.md` [OPEN QUESTION 2026-06-04] for which endpoints are already in `/opt/cemini`.

## Dec 2026 — the $6 billion incident and what it changes

Binance suffered a large security incident in late 2026. CZ describes a social-engineered, lateral attack: fake job interviews, a Trojan disguised as a Zoom update, lateral movement to engineers who could deploy to production, source-code theft analysed with AI, and a falsified signing workflow exploiting Ethereum's EIP-7702. Hot wallets were not breached directly. Binance used roughly half of its SAFU fund and roughly half of its futures insurance fund, and plans to replenish both. [Source: substack-rss-wublock-2026-12-03-cz-reflects-in-bangkok-on-binances-63-billion-ha.md]

Yi He adds the operational lesson: the failure was excessive AI permissions, not only a perimeter breach. Fixes in place are least-privilege access, data minimisation, sandbox detection and AI auditing with independent permissions. See @concepts/crypto-incident-disclosure-and-security-alliance.md.

For a data consumer, the exposure is availability and integrity of the spot and futures feeds during an incident, not custody. No evidence in this batch of a feed disruption.


> "Binance websocket for real-time spot price, order flow and cumulative volume delta."

[Source: Posts.docx K98 Post 2, retrieved 2026-06-04]
