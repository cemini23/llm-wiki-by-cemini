---
title: "Lossless Is Not a Benchmark Score: An Occurrence Contract and Storage Audit for Agent Memory (arXiv 2612.25039)"
type: source
related:
  - concepts/reconstructive-agent-memory-vs-verbatim-replay.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.25039-lossless-is-not-a-benchmark-score-an-occurrence.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Lossless Is Not a Benchmark Score: An Occurrence Contract and Storage Audit for Agent Memory |
| Authors | Andrew Ryan |
| Affiliation | ElectricSheep |
| Type | Preprint, arXiv:2612.25039v1 [cs.CL] |
| arXiv | 2612.25039, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.25039-lossless-is-not-a-benchmark-score-an-occurrence.pdf` |
| URL | https://arxiv.org/abs/2612.25039 |
| Pages | 42 |
| Read status | read |

## Narrative

### What the paper is

This report asks what it takes to show that a memory plugin inside another agent's harness loses no message and stores no silent copy [Source: arxiv-2612.25039-lossless-is-not-a-benchmark-score-an-occurrence.pdf p.1]. It gives an **occurrence contract** and a **storage audit** for LCM-X, the Lossless Context Management plugin for Hermes Agent, through v0.30.4.

### Method

- The occurrence contract states: each occurrence in the host transcript is stored, a replay creates none, and doubt favours a marked copy.
- The audit compares the plugin store against the host's transcript.
- Evidence classes include contract traces, seed-regression tests, property-based state machines, release procedures and storage audits.

### Key findings

- Against a stub host, v0.30.4 reproduced one known shipped loss: a reply that changed and arrived without a timestamp was not stored (#7) [p.1].
- In twelve scripted text chats on a real Hermes gateway, every final-transcript row had a stored match (124 of 128 final host rows matched by role, text and timestamp; four outside deliveries matched inside joined rows). Seven of the nine chats with a retry, undo or outside delivery held visible second copies [p.1, p.23].
- A storage audit of v0.30.4 and v0.30.3 printed **FAIL on 3 and 2 pairs of rows**. A hand check explained all five: the host appended its own text to a paste that the store holds once. A log check found a distinct stored match for each of the **932 prompts sent per version in 938 calls** [p.1]. For 447 prompts per version the check cannot exclude substitution by an earlier identical text.
- Historical leaderboard rows (v0.28.0 era) ran **no compaction and no host ingest path**. They tested full-text plus vector retrieval over raw messages and a 1,200-character prefix of each session, not LCM [p.1].
- Among reproduced scores: second of 13 on LongMemEval (also used in development); led OmniMemEval BEAM by 1.08 and 3.57 points; fifth to eighth on three others; fourth of 20 and 65th of 89 on two AML Cycle 2 boards [p.1].
- A text matcher found none of one PersonaMem-v2 category's 509 dev gold turns in the delivered context; only one is verbatim in the ingested 32k histories [p.1].

### Why it matters and where it belongs

This is a ccc memory-audit source for @concepts/reconstructive-agent-memory-vs-verbatim-replay.md. It shows that "lossless" is a contract that needs an audit against host replay semantics, and that leaderboard scores from an adapter can test a different system than the plugin.

### Limits

The author maintains the system under test. There were no no-memory or matched-budget baselines; only one host build, one model and one counted run per arm. Several benchmarks were used in development [p.21]. Author-only numbers are [TENTATIVE].

## Snippets

> "A storage audit of v0.30.4 and v0.30.3 printed FAIL on 3 and 2 pairs of rows; a later hand check explained all five, and a log check found a distinct stored match for each of the 932 prompts sent per version in 938 calls." [Source: arxiv-2612.25039-lossless-is-not-a-benchmark-score-an-occurrence.pdf p.1]

> "these v0.28.0-era rows ran no compaction and no host ingest path, and test full-text plus vector retrieval over raw messages and a 1,200-character prefix of each session, not LCM." [Source: ... p.1]

> "a text matcher found none of one PersonaMem-v2 category's 509 dev gold turns in the delivered context, and only one is verbatim in the ingested 32k histories." [Source: ... p.1]
