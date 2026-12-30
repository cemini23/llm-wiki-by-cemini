---
title: "Wu Blockchain — Coinbase Loses $80 Million in Hack: How Did the 'Most Trusted' Crypto Exchange Fall Victim? (2026-12-29)"
type: source
related:
  - concepts/crypto-incident-disclosure-and-security-alliance.md
  - concepts/crypto-custody-single-point-of-failure.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-29-coinbase-loses-80-million-in-hack-how-did-the-mo.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Coinbase Loses $80 Million in Hack: How Did the "Most Trusted" Crypto Exchange Fall Victim? |
| Author | WuBlockchain (edited) |
| Type | Substack, free RSS (investigation summary) |
| Published | 2026-12-29 |
| URL | https://wublock.substack.com/p/coinbase-loses-80-million-in-hack |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-29-coinbase-loses-80-million-in-hack-how-did-the-mo.md` |
| Read status | read |

## Narrative

On December 25, 2026 Coinbase confirmed that an attacker exploited a **deposit processing bug** to take corporate funds. Customer assets were unaffected, the company said. The Block's analysis of 43 wallets on Ethereum, Base, Arbitrum and Optimism estimated about **$86.4 million** (about 81.4 million USDC and $5 million cbBTC), more than Coinbase's Q3 operating income of **$61.7 million**.

The on-chain researcher r00k found an automated pattern: the script repeatedly withdrew about **99%** of an account's available balance, with fresh credits of $380,000-$400,000 arriving until they stopped. About **72.7 million USDC** left Coinbase on Ethereum in 34 minutes; most was swapped for about 38,000 ETH and 18.7 million DAI. The last withdrawal was $39.75 at 09:29:11 UTC. Some involved wallets received small Coinbase withdrawals for months before the hack; the earliest identified was 2.176 USDC on August 13. Security firm Salus said it coordinated with Bybit to freeze about **604,000 USDC** that moved to Bybit between December 22 and 24.

Coinbase CSO Jeff Lunglhofer said the bug was patched and the company was pursuing those responsible. Coinbase says over 99% of customer assets are in cold storage and customer holdings are recorded separately from corporate assets. As of September 30, 2026 it held about $8.6 billion in cash and equivalents and $2.2 billion in crypto held for investment; total platform assets were $377 billion. The estimated loss is about 1% of cash, and about 140% of Q3 operating income. Q3 net income was about $719 million, including about $715 million of crypto investment gains; the first nine months of 2026 showed a cumulative net loss of about $34.9 million.

The Coinbase stock perpetual on Hyperliquid fell about 5% after confirmation, against a 2% Bitcoin decline, with volume near $30 million on Christmas Day. Chainalysis said the theft brought 2026 crypto stolen from exchanges and service providers to nearly **$9 billion** as of December 25, more than triple all of 2025.

The exchange had not published a full postmortem or final loss figure as of December 27.

[Source: substack-rss-wublock-2026-12-29-coinbase-loses-80-million-in-hack-how-did-the-mo.md]

### Limits

- Estimated loss is from The Block and on-chain researchers, not Coinbase. Coinbase has not confirmed the full amount or whether all withdrawals used the same bug. `[TENTATIVE]`

## Snippets

> "Earlier this morning we detected a deposit processing bug that was exploited to take a small amount of our corporate cash. We've patched the bug." [Source: substack-rss-wublock-2026-12-29-coinbase-loses-80-million-in-hack-how-did-the-mo.md]

> "In just 34 minutes, approximately 72.7 million USDC had been withdrawn from Coinbase on Ethereum." [Source: substack-rss-wublock-2026-12-29-coinbase-loses-80-million-in-hack-how-did-the-mo.md]

> "Coinbase previously disclosed that over 99% of customer assets are held in cold storage and that customer holdings are recorded separately from corporate assets." [Source: substack-rss-wublock-2026-12-29-coinbase-loses-80-million-in-hack-how-did-the-mo.md]
