---
title: "Wu Blockchain — Weekly Project Updates: Ethereum Glamsterdam May Triple Gas Limit, Uniswap Approves 150% Fee Hike for Some v4 Pools, Lido Pauses Direct Staking After Chainlink Fee Change, etc (2026-12-19)"
type: source
related:
  - concepts/post-quantum-crypto-migration-2026.md
  - concepts/prediction-market-state-litigation-2026-11.md
  - concepts/tokenized-us-equities-onchain-basis-trade.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Weekly Project Updates: Ethereum Glamsterdam May Triple Gas Limit, Uniswap Approves 150% Fee Hike for Some v4 Pools, Lido Pauses Direct Staking After Chainlink Fee Change, etc |
| Author | WuBlockchain |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md` |
| URL | https://wublock.substack.com/p/weekly-project-updates-ethereum-glamsterdam-5c9 |
| Published | 2026-12-19 |
| Read status | read |

## Narrative

### 1. Ethereum Glamsterdam

Developer Terence says Glamsterdam is finalized on Hoodi, the final testnet, with mainnet targeted for **January 2027**. Vitalik Buterin says the upgrade supports raising the gas limit to **roughly 3 times** current, to absorb PQAI signature overhead. The overhead is temporary and should ease with EIP-8288 / leanPCS.

### 2. Solana moves post-quantum upgrade to February 2027

Solana moves its PQC upgrade forward to **February 2027** (one month early) and adds post-quantum consensus security and finality in the same upgrade, nine months early. Anza tested Falcon-512, ML-DSA-44, and SLH-DSA-128s on a PQ test cluster. Post-quantum multisig for ML-DSA-44 and Falcon-512 launched on mainnet in December 2026; PQ signatures start with ML-DSA-44 in February 2027.

### 3. Lido pauses direct staking on four L2s

On 14 December Lido suspended direct staking on Arbitrum, Base, Linea, and Optimism. Chainlink had replaced a fixed cross-chain fee with a **0.05% deduction** from the transfer amount; a Base transfer failed a security check when the received amount was short, leaving about **8.84 WETH** stranded. Chainlink restored the original fee; mainnet staking and wstETH cross-chain services were unaffected. Lido plans to resume after checks and a DAO recovery vote.

### 4. Polygon Salvador hard fork recovers POL

Polygon PoS completed the Salvador hard fork on 14 December and moved about **70.49M POL** on 17 December: about **23.86M POL** to a Polymarket-designated wallet and **46.63M POL** to a Binance-designated wallet. The 5 addresses were blacklisted after October security incidents. Sweeper contracts move native POL without the original private keys; other addresses would need a separate hard fork.

### 5. Uniswap v4 fee upgrade

Proposal 104 passed with about **53.28M votes for and 0 against**. It upgrades the v4 protocol fee system across 8 chains. For some early-version aggregator Hook pools, volatile-pair protocol fees rise from **0.04% to 0.10%** and stablecoin-pair fees from **0.012% to 0.03%** — a 150% increase. Most existing pools are unchanged; deprecated Hook pools are exempt. Proposal 105 would extend fees to Celo, Soneium, X Layer, World Chain, and Zora.

### 6. xStocks launches 88 Hong Kong-listed tokenized stocks

Kraken-owned xStocks launched **88 tokenized stocks** of Hong Kong-listed companies, including Tencent, Xiaomi, and Pop Mart, after adding 200+ UK and European stocks. Each xStock is backed 1:1 by shares held by a regulated custodian but gives economic exposure only. Trading occurs during Hong Kong hours via Kraken and partner platforms on Ethereum, Solana, Arbitrum, BSC, HyperEVM, Ink, Mantle, Optimism, and X Layer.

### 7. Nebraska sues OG.com and Underdog

Nebraska Attorney General Mike Hilgers sued OG.com (Crypto.com-owned prediction market) and Underdog, seeking injunctions against wagering on sports, elections, and awards. Nebraska also sued Kalshi on 11 December. The suits exclude lawful commercial event contracts.

### 8. Conflux PoW reuse and finality stall

A report says that on 13 December around 06:30 (UTC+8) the Conflux mainnet had large-scale PoW reuse because the Octopus PoW algorithm and mainnet validation rules disagreed on value ranges. An emergency v3.2.0 hard fork restricted PoW nonce to 64 bits from block height 162236200, triggering a reorg from epoch 162235927. Finality stalled about **30 hours** and resumed around 17:19 on 14 December; no user assets were lost.

### 9. Initia MoveVM exploit

Initia's L1 stopped producing blocks at 20:56:45 (UTC+8) on 16 December. An attacker exploited a MoveVM vulnerability to impersonate any on-chain address, stole about **3.5M USDC**, and impersonated a governance address to lift a cross-chain USDC outflow limit. Funds went to Ethereum and were swapped for DAI. Upbit and Bithumb suspended INIT withdrawals. The code had passed an audit and was unchanged since genesis.

### 10. BOB token and DAO migration

BOB will focus on BOB Gateway (over **$100M** cumulative volume) and migrate the BOB token and DAO to Ethereum. It will stop BOB Chain operations on **20 March 2027**. EOA-held BOB migrates automatically; staked, multisig, smart-contract, and exchange-held tokens need action.

### Where it belongs

Feeds `concepts/post-quantum-crypto-migration-2026.md` (Ethereum, Solana), `concepts/prediction-market-state-litigation-2026-11.md` (Nebraska), and `concepts/tokenized-us-equities-onchain-basis-trade.md` (xStocks).

### Limits

- Weekly project-update roundup; items are summaries of project statements. `[TENTATIVE]`
- No trading parameter or alert level.

## Snippets

> "Vitalik Buterin said the upgrade will support raising the Gas Limit to roughly 3 times its current level, helping Ethereum accommodate a significant increase in the size and cost of PQAI signatures." [Source: substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md]

> "Solana announced that it will bring its post-quantum cryptography (PQC) upgrade forward to February 2027, one month ahead of the original plan" [Source: substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md]

> "Nebraska Attorney General Mike Hilgers announced lawsuits against OG.com, the Crypto.com-owned prediction market, and Underdog, accusing the platforms of providing illegal online gambling services." [Source: substack-rss-wublock-2026-12-19-weekly-project-updates-ethereum-glamsterdam-may.md]

## Dead Ends

- No GuruWatcher level and no CeminiSuite parameter. Project/policy context.
