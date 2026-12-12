---
title: "WuBlockchain project updates 2026-12-12 — Ondo estate, Hyperliquid revenue, PQAI"
type: source
related:
  - concepts/post-quantum-crypto-migration-2026.md
  - entities/platforms/hyperliquid.md
  - entities/tickers/ondo.md
updated: 2026-12-12
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-12-weekly-project-updates-ondo-founders-death-spark.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Weekly Project Updates: Ondo Founder's Death Sparks Control Battle, Hyperliquid Posts Record $32.8M Weekly Revenue, Ethereum Developers Agree to Remove Noncritical EIPs, etc |
| Author | Wu Blockchain |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-12-weekly-project-updates-ondo-founders-death-spark.md` |
| URL | https://wublock.substack.com/p/weekly-project-updates-ondo-founders |
| Published | 2026-12-12 |
| Read status | read |

## Narrative

### 1. Ethereum PQAI upgrade and PQ-Orbit

Vitalik Buterin says Ethereum core developers agreed at the ACD meeting to remove noncritical EIPs from the **H\*** upgrade. The stated aim is to clear the way for post-quantum and post-AI (PQAI) consensus security.

The constraint chain:

- BLS signatures are not quantum-resistant.
- leanVM's STARK aggregation will not mature until 2027.
- Unaggregated hash signatures would make blocks up to **64 MB**.

The proposed answer is **PQ-Orbit**, a simplified version of the 2024 single-slot-finality proposal Orbit:

- High-balance validators attest to every block and provide economic finality.
- Smaller stakers attest only when randomly selected.
- Both classes keep rewards and stay subject to slashing.
- Per-block signature overhead is capped at about **500 kB** (about 256 signatures per slot).

Specification and devnet work have started. This is a proposal and a work item, not a shipped upgrade. `[TENTATIVE]`

### 2. Solana account-rent cut

Phase three of SIMD-0437 went live at Epoch 1110. The minimum per-byte rent-exempt balance fell from **5,080** lamports to **2,575** lamports. That is about **63%** below the genesis level of **6,960**. It is the largest of five phases. After the last two phases, the figure falls to **696** lamports, **90%** below the start.

### 3. Sui quantum-resistant signatures

Sui mainnet added **ML-DSA-65**, a NIST-standard quantum-resistant signature scheme. The feature is optional. Key-owning teams can rotate authorization keys through the Sui SDK without changing addresses or seed phrases. Schedule:

| Item | Date |
|---|---|
| Slush wallet, developer mode | December 2026 |
| Slush wallet, launch with default PQ addresses | January 2027 |
| zkLogin PQ upgrade | Q1 2027 |
| Mysticeti consensus and checkpoint signatures to ML-DSA-44 | February 2027 |

### 4. Zcash holder votes

Zcash holders voted on three measures. The largest single vote carried about **1.63m ZEC**.

| Measure | Support |
|---|---|
| Adopt SPHINCS-based PQ signatures for transparent transactions | 99.95% |
| Temporarily disable transactions if the Ironwood pool shows an exploitable flaw | 99.86% |
| Halt Sapling pool deposits in a network upgrade | 99.99% |

ZODL, the development team, supported the measures in principle but argued that technical and security decisions should not be decided by a coin vote.

### 5. Optimism staff cut and BN254 delay

An Optimism engineer disclosed that the project cut about **half** its staff, including himself. The proving team had finished ZK proofs for fast withdrawals and deployed them to Sepolia. Activation was set for two days later. A weakness in the **BN254** elliptic curve now blocks launch until the system migrates to **BLS12-381**. `[TENTATIVE — single employee post]`

### 6. Hyperliquid record revenue

| Metric | Value | Window |
|---|---|---|
| Weekly protocol revenue | **$32.8m** (+84% w/w, all-time high) | 2026-11-30 to 12-06 |
| Weekly fees | **$42.9m** (all-time high) | same |
| 30-day protocol revenue | **$95.73m** | as of 2026-12-08 |
| Rank by protocol revenue | 3rd, behind Tether and Circle | as of 2026-12-08 |
| Tokenholder revenue rank | 1st | as of 2026-12-08 |
| Perpetual futures volume rank | 1st, at **$343.4bn** | as of 2026-12-08 |

The revenue and volume figures are the newsletter's own. See `@entities/platforms/hyperliquid.md`.

### 7. TON core developer exit

Core developers Anatoly Makosov and Kirill Emelyanenko said they will end their work at TON. They took over engineering after Telegram was forced to withdraw in 2020. They say Telegram has re-engaged in 2026 and is now the principal driver, with the Gram Foundation, so their personal mission is complete. The TON Core team continues without them.

### 8. Ondo founder's estate and board control

Ondo Finance founder **Nathan Allman** died suddenly on **2026-05-24** at age 32. He left no will.

Court documents put the estate at **no less than $900m**. About **$400m** in taxes is expected to come due on **2027-02-24**.

Control dispute, as reported:

- The founder's mother was appointed administrator and sought to become Ondo Finance CEO.
- A maternal half-sister and an Ondo investor petitioned a Hawaii court to appoint an independent professional trustee to manage the estate's majority control of the board.
- A Delaware court is hearing a related corporate-control dispute.
- The estate side holds a majority of board seats.
- **Ian De Bode** remains interim CEO.
- The next Hawaii hearing is set for **2027-02-04**.

This is one newsletter's summary of court filings. The tax figure is an estimate in the filing, not a settled liability. `[NEEDS VERIFICATION 2026-12-12]` Governance impact is recorded in `@entities/tickers/ondo.md`.

### 9. Yuga Labs restores ApeChain

ApeChain resumed operations after an attack on its native yield mechanism. The attacker minted APE, expanding **1 APE** to about **268m APE**, and unlocked about **138m** genuine APE worth about **$9.87m** from the Ethereum staking contract. Yuga Labs moved **138m APE** from treasury to refill the bridge. The attacker's balance was zeroed by a governance state change. LayerZero and Relay confirmed cross-chain messaging works.

### 10. Tectonic wind-down

Tectonic, a Cronos lending protocol, started a wind-down. It stopped TONIC rewards, lifted the staking lock and asked borrowers to repay before January 2027. The trigger was a **2026-08-30** price-manipulation attack on the low-liquidity TONIC token. Rollbacks recovered about **$111.2m**. About **$9.19m** is unrecoverable. Some suppliers may wait for borrowers to repay before full withdrawal.

### Read for the wiki

Three threads matter beyond the week:

1. **Post-quantum work is now an engineering schedule at Ethereum, Solana, Sui and Zcash.** It moves into `@concepts/post-quantum-crypto-migration-2026.md`.
2. **Hyperliquid revenue is at an all-time high.** It updates `@entities/platforms/hyperliquid.md`.
3. **Ondo has a live governance-control dispute.** It updates `@entities/tickers/ondo.md`.

## Snippets

> "Validators with high balances would continue to attest to every block and provide economic finality, while smaller stakers would attest only when randomly selected." [Source: substack-rss-wublock-2026-12-12]

> "Court documents put the value of his estate at no less than $900 million and show that it faces roughly $400 million in taxes expected to come due on Feb. 24, 2027." [Source: substack-rss-wublock-2026-12-12]
