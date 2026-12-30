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
  - sources/substack-rss-wublock-2026-12-11-wublockchain-weekly-anthropicopenai-uncover-ecc.md
  - sources/substack-rss-wublock-2026-12-12-weekly-project-updates-ondo-founders-death-spark.md
  - sources/substack-rss-wublock-2026-12-18-wublockchain-weekly-over-30b-in-btc-exits-quantu.md
  - sources/substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md
  - sources/substack-rss-wublock-2026-12-25-wublockchain-weekly-us-finalizes-state-stablecoi.md
  - sources/substack-rss-wublock-2026-12-26-weekly-project-updates-ethereum-picks-pq-orbit-u.md
updated: 2026-12-30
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

### The nearer threat and the bank deadline (2026-12-11 to 12-12)

Two Wu Blockchain issues add the non-quantum threat and the institutional deadline.

**The ECC report.** One issue says Anthropic's AI model found an ECC vulnerability in October 2026 and OpenAI reproduced it in November. It says the flaw may be exploitable without a quantum computer and may affect only weaker ECC variants. Severity is undetermined. The claims are anonymous-source and unconfirmed on 2026-12-12. `[NEEDS VERIFICATION 2026-12-12]` If true, it supports the earlier Ethereum Foundation line in this page: the nearer risk is automated vulnerability discovery, not a quantum machine. [Source: sources/substack-rss-wublock-2026-12-11-wublockchain-weekly-anthropicopenai-uncover-ecc.md]

**The bank deadline.** The ECB is preparing a letter to major euro-area banks to speed post-quantum migration. BCG puts an accelerated migration at about $25bn, against $12bn for an orderly one. An EBA survey of 85 banks found only 8% with an actionable roadmap. The sector target is 2035. [Source: sources/substack-rss-wublock-2026-12-11-wublockchain-weekly-anthropicopenai-uncover-ecc.md]

**Ethereum design detail.** Core developers agreed to strip noncritical EIPs from the H\* upgrade to clear the way for PQAI consensus. The proposed PQ-Orbit splits validator duties: high-balance validators attest every block; smaller stakers attest when selected. The per-block signature cap is about 500 kB. Specification and devnet work have started. [Source: sources/substack-rss-wublock-2026-12-12-weekly-project-updates-ondo-founders-death-spark.md]

**Sui and Zcash add detail.** Sui now supports optional ML-DSA-65 signatures on mainnet, with a 2027 schedule for wallet defaults, zkLogin and ML-DSA-44 consensus. Zcash holders voted more than 99.8% for three measures: SPHINCS+ signatures, a conditional halt if the Ironwood pool is exploitable, and a stop to Sapling deposits. [Source: sources/substack-rss-wublock-2026-12-12-weekly-project-updates-ondo-founders-death-spark.md]

### Routing update

The trend is now a calendar, not a possibility. GuruWatcher remains the right lane if a crypto-infrastructure watch exists. No trading link; the price move is context, not a signal.

### Routing

GuruWatcher candidate if a crypto-infrastructure risk watch is opened. No CeminiSuite trading link.
