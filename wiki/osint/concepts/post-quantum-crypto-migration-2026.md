---
title: Post-quantum migration in crypto, November 2026
type: concept
maturity: draft
related:
  - sources/substack-rss-wublock-2026-11-28-weekly-project-updates-layerzero-launches-mainne.md
  - sources/substack-rss-wublock-2026-12-01-cz-and-yi-he-in-bangkok-how-can-crypto-rebuild-c.md
  - concepts/crypto-incident-disclosure-and-security-alliance.md
  - sources/substack-rss-wublock-2026-12-04-wublockchain-weekly-ai-break-risk-triggers-bitco.md
  - sources/substack-rss-wublock-2026-12-05-weekly-project-updates-solana-sets-quantum-resis.md
updated: 2026-12-06
---

## Raw Concept

Question this page answers: are major crypto venues moving on post-quantum security, and how far along is each?

From one Wu Blockchain weekly issue (2026-11-28).

## Narrative

Three independent venues moved on the same axis in one week, which turns a single claim into a trend signal.

- **Base** makes post-quantum security a 2027 priority. The Everest upgrade adds an EIP-8430 transaction type that lets wallets change authentication without changing addresses, but it is not yet quantum-resistant.
- **Stellar** added post-quantum ML-DSA signature verification in the Protocol 30 upgrade, applied to smart contracts only.
- **Ethereum Foundation** now ranks AI security threats above quantum risk, because AI finds vulnerabilities faster than manual review, and doubled its protocol security team.

[Source: substack-rss-wublock-2026-11-28-weekly-project-updates-layerzero-launches-mainne.md]

### Why it matters for a bot or wallet operator

Address stability during a cryptography change reduces migration risk: a wallet can adopt new signatures without users moving funds. The Ethereum Foundation's ranking of AI risk above quantum risk is the more important signal, because it says the nearer threat is automated vulnerability discovery, not a future quantum machine.

### Limits

All three are roadmap or partial steps, not complete post-quantum upgrades. Treat timelines as `[TENTATIVE]`.

### Six-venue schedules and a market reaction (2026-12-04 to 12-05)

Four weeks later the picture is much more concrete. Six venues now publish dates. [Source: substack-rss-wublock-2026-12-05-weekly-project-updates-solana-sets-quantum-resis.md]

| Venue | Nearest dated milestone |
|---|---|
| Solana | On-chain asset protection on mainnet by 31 March 2027; PQ consensus by year-end 2027 |
| Ethereum | pq-devnet-2 with 65,536 validators, 8 December 2026 |
| BNB Chain | BEP-713 PQ testnet around January 2027 |
| Polygon | PQ signature verification already live on devnet |
| Sui | ML-DSA-65 testnet since November 2026; account auth mainnet Q1 2027 |
| Google (infrastructure) | Post-quantum transition timetable pulled forward to 2029 |

Two design patterns recur: keep addresses stable (key rotation, not asset migration), and let users pre-register several algorithms so a compromised scheme can be swapped.

**The same week, the risk premium showed up in price.** On 4 December, unpublished cryptographic findings from OpenAI and Anthropic triggered an NSA warning. RSA-2048 was not broken. BTC fell 7.8 percent in 24 hours and touched the realized-price band at about $52,860 for the first time since March 2023. Long BTC liquidations reached $1.287 billion, the second-largest since 2021. [Source: substack-rss-wublock-2026-12-04-wublockchain-weekly-ai-break-risk-triggers-bitco.md]

That is the first documented case in this wiki of a cryptography headline moving crypto price at scale. The causal link is asserted, not proven: the same day carried other macro pressure, and two community figures admitted their sales could be wasted money. `[TENTATIVE]`

### Routing update

The trend is now a calendar, not a possibility. GuruWatcher remains the right lane if a crypto-infrastructure watch exists. No trading link; the price move is context, not a signal.

### Routing

GuruWatcher candidate if a crypto-infrastructure risk watch is opened. No CeminiSuite trading link.
