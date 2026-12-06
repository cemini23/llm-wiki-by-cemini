---
title: "Wu Blockchain — weekly project updates, post-quantum roadmaps"
type: source
related:
  - concepts/post-quantum-crypto-migration-2026.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Weekly Project Updates: Solana Sets Quantum-Resistant Upgrade Timeline, Chainlink CCIP Ends Support for 11 Blockchains, BNB Chain Unveils Post-Quantum Security Roadmap, etc |
| Author | Wu Blockchain |
| Type | Substack, RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-05-weekly-project-updates-solana-sets-quantum-resis.md` |
| URL | https://wublock.substack.com/p/weekly-project-updates-solana-sets |
| Published | 2026-12-05 |
| Read status | read |

## Narrative

### Post-quantum migration, by venue

| Venue | Milestone | Date |
|---|---|---|
| Solana | Quantum-resistant protection for on-chain assets on mainnet | by 31 March 2027 |
| Solana | Quantum-resistant consensus | by year-end 2027 |
| BNB Chain (BEP-713) | Post-quantum testnet | about January 2027 |
| Ethereum | pq-devnet-2, 65,536 validators across 182 nodes | 8 December 2026 |
| Polygon | Native PQ signature verification live on devnet | now |
| Sui | ML-DSA-65 testnet; account auth mainnet | November 2026; Q1 2027 |

Details worth keeping:

- **Solana** lets users pre-register recovery keys for multiple PQ signature algorithms, so the network can switch if one is compromised. Anza's Quantumglow would replace BLS12-381 consensus signatures with a hash-based scheme. A test cluster ran PQ signatures at 18,500 TPS in October.
- **BNB Chain** runs four phases: Built-in signature-verification precompile via BEP-736 (ERC-4337 accounts first), client hardening with no hard fork, optional PQ key registration preserving addresses, then consensus/storage-proof/cross-chain replacement.
- **Ethereum** pq-devnet-2 derives PQ keys from mnemonics under ERC-8517, uses the ERC-8519 keystore format, and rotates validator committee size dynamically.
- **Polygon** adopts NIST ML-DSA-65 (lattice) and SLH-DSA-SHA2-128s (hash). Code passed 444 tests and about 357 million fuzz runs. Gas pricing and security review remain.
- **Sui** splits schemes: one for everyday accounts, one for high-value vaults. Migration uses existing mnemonics without changing addresses.

[Source: substack-rss-wublock-2026-12-05-...md]

### Non-quantum items

- **Chainlink CCIP** ended support for 11 chains on 30 November: Corn, Core, Metal, Zora, Abstract, Edge, Lisk, Lens, Merlin, Superseed, B2 Mainnet.
- **Axelar** proposed dropping 23 chains including Celestia, Fantom, Scroll, Sei, Babylon and Terra. Vote closed 6 December; bridges must move assets before 14 January 2027.
- **Cosmos Hub** halted block production about 22:51 UTC on 30 November to patch an unexploited vulnerability. Second halt in three months.
- **Babylon** active BTC staking fell from 41,605 BTC (25 November) to 6,081 BTC on 3 December, about 85 percent, then to 5,401 BTC. Co-founder proposed ending staking and moving to vaults. LlamaRisk proposed a 20 BTC aggregate cap for an Aave V4 BTC-collateral market.
- **Optimism Upgrade 22**: L1 contract migration 14 December; Lagoon hard fork 11 January 2027 for cross-chain messaging; ZK dispute resolution 14 January 2027.
- **Polygon** and **Sui** items are above.

### Read for the wiki

This is the strongest single-week evidence that post-quantum migration has moved from research to published engineering schedules at six venues. It upgrades the trend signal in @concepts/post-quantum-crypto-migration-2026.md. It also shows the tail: cross-chain protocols are pruning low-usage chains, which is a cost-discipline signal.
