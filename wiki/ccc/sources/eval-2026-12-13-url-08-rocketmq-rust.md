---
title: "eval 2026-12-13 URL 8 — mxsm/rocketmq-rust (Pass, Dead End)"
type: source
related:
  - concepts/tools-we-dont-use.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | mxsm/rocketmq-rust |
| Source type | URL — GitHub repository. URL 8 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/mxsm/rocketmq-rust |
| Licence | **Apache-2.0 OR MIT** |
| Stars / commits / issues | About 1.5k–1.56k stars. Active in December 2026; indexed 2026-12-04; about +350 stars per week. PR and issue numbers exceed #13449 |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

A Rust reimplementation of the Apache RocketMQ distributed messaging and streaming broker. It ships on crates.io and as Docker images.

The licence is permissive. The shape is wrong. Distributed message-queue middleware is over-engineering for this stack:

- FlavorOrigins is a static site generator.
- Atto, Collectibles, seo-pulse, CeminiDFS and CeminiParlays use local SQLite, a vault, or a CLI.
- Game-Time is a single-player browser game.
- GuruWatcher is a lightweight 15-minute poller.

No project needs a broker. The repository adds operational load with no named gap.

**Verdict: Pass.** No brief. Wiki only.

## Dead Ends

Do not re-evaluate rocketmq-rust on its star growth or its permissive licence. The grade fails on architecture fit. A message broker has no place in a local-first, single-binary, SQLite stack. Record it here and move on.

Routing: wiki-only; no brief. No cross-wiki route.
