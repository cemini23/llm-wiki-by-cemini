---
title: Post-quantum migration in crypto, November 2026
type: concept
maturity: draft
related:
  - sources/substack-rss-wublock-2026-11-28-weekly-project-updates-layerzero-launches-mainne.md
  - sources/substack-rss-wublock-2026-12-01-cz-and-yi-he-in-bangkok-how-can-crypto-rebuild-c.md
  - concepts/crypto-incident-disclosure-and-security-alliance.md
updated: 2026-12-03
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

### Routing

GuruWatcher candidate if a crypto-infrastructure risk watch is opened. No CeminiSuite trading link.
