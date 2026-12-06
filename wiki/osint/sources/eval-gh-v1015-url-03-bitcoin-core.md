---
title: "bitcoin/bitcoin — Bitcoin Core reference node (Pass, Dead End)"
type: source
related:
  - concepts/bitcoin-mining-economics-2026.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | bitcoin/bitcoin |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki GitHub Repo Evaluation (batch 2026-12-06) |
| URL | https://github.com/bitcoin/bitcoin |
| License | MIT |
| Stars / commits / issues | 91.6k stars (39.7k forks); last commit within 17h of the Dec 2026 snapshot; 38,716 open issues |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

Bitcoin Core is the reference full node for Bitcoin. It is written in C++. It contains the consensus validation engine, the P2P network layer, a wallet, and an optional Qt GUI. The functional tests are Python.

The evaluation grades the item Pass. It scores zero on product fit and zero on harness leverage. None of the priority projects operate a Bitcoin node or take cryptocurrency payments. The shipped-stack gap beaten is "none — already covered". The brief action is `WIKI_ONLY_NO_BRIEF`.

The page exists so the repository has a recorded verdict. Read `@concepts/bitcoin-mining-economics-2026.md` for the Bitcoin research lane, which uses mining metrics, not node operation.

## Dead Ends

Do not raise Bitcoin Core again as an integration candidate. There is no node-operation lane and no payment-rail lane in the portfolio. For Bitcoin market context, use the existing market-data research. Do not read this as a rejection of Bitcoin as a research subject.
