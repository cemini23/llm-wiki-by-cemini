---
title: "Railway — bare-metal developer cloud with an agent-majority user base"
type: entity
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-12-09-building-a-bare-metal-cloud-provider-with-48-peo.md
  - concepts/model-is-not-a-security-boundary.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-12-the-pulse-what-can-we-learn-from-the-railway-hac.md
updated: 2026-12-10
maturity: draft
---

## Raw Concept

Created while ingesting the Pragmatic Engineer episode with founder Jake Cooper (2026-12-09). Relevant to this wiki because Railway reports that most of its users are now agents, and it ships an MCP server.

## Narrative

### What it is

Railway is a developer cloud founded in 2020. It provisions databases and services over a simple API and dashboard. It reported more than 5 million users and fewer than 50 staff. It designs and runs its own bare-metal racks.

### Agent relevance

| Item | Claim |
|---|---|
| Agent share of users | 70%, up from 5% in January |
| Agent interface | MCP server, plus management through Claude or Cursor |
| Support knowledge | Central Station forum built like Stack Overflow; agents trained on it |
| Distribution effect | Cooper says agents recommend Railway because public answers are good |

All figures are single-interview claims. `[TENTATIVE]`

### Operations

- Double or triple redundancy on network, CPU, power, and storage; no onsite engineers.
- Server payback claimed at 2.5 months, against a conventional four years.
- CPU prices move 20-30% between quote and order.

### Engineering and security

- Prefers Rust; plans to remove Go next year.
- Uses TLA+, Stateright, and Antithesis for verification.
- October breach: public postmortem, credential rotation, and continuous self-testing with abliterated models. See `@sources/newsletter-rss-pragmatic-engineer-2026-11-12-the-pulse-what-can-we-learn-from-the-railway-hac.md`.

### Relevance to Cemini

Railway is a possible host for small services, but nothing here changes the current laptop-first deployment boundary. Its value to this wiki is evidence, not adoption: an agent-readable knowledge base is now a distribution channel.

## Snippets

> "70% of Railway users are AI agents – it was 5% in January." [Source: newsletter-rss-pragmatic-engineer-2026-12-09-building-a-bare-metal-cloud-provider-with-48-peo.md]
