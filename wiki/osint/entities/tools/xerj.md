---
title: xerj — local Elasticsearch-compatible passage indexer
type: entity
tags: [tools, retrieval, search, k292]
keywords: [xerj, elasticsearch-compatible, passage-indexer, rust, pdf, log-search, token-reduction]
related:
  - sources/eval-url-multi-wiki-repository-2026-10-16.md
  - sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md
  - concepts/agent-link-evaluation-gates-v1013.md
maturity: draft
created: 2026-10-16
updated: 2026-11-29
wire_status: extract_only
---

## Raw Concept

**What prompted this page:** K292 tool eval (2026-10-16). Phase-0 licence read via `gh api`; shallow-cloned to `.local/adopts/k292/` as REFERENCE. **No install. 0 Integrate GO.**

## Narrative

A **Rust local passage indexer** that speaks the **Elasticsearch-compatible** API over code, PDFs and logs. The eval's stated payoff is a **2.7× to 5× reduction in agent output tokens** — retrieval returns passages rather than whole files.

**Licence:** **Apache-2.0** — `[CONFIRMED]` by `gh api` on 2026-10-16 (the docx agreed).

**Docx tier: Extract.** Cloned; 209,008 KB after the 2026-10-16 prune of `.git` — the largest clone kept.

**Why it is the most directly useful Extract of the batch:** it addresses retrieval over exactly this workspace's material — PDFs and logs — and the local-indexing shape matches the K292 Librarian Agents finding that **anticipatory retrieval beats fetching whole documents**. The Elasticsearch compatibility also means an existing client works against it.

### Re-evaluated 2026-11-29 — Extract again, now routed to Atto

The v10.14 batch graded `xerj` **Extract** for a second time, now with **Atto** as the
target. Repository state on 2026-11-29: **22.7k stars**, pushed that day, Apache-2.0
re-confirmed. [CONFIRMED — GitHub API]

The new detail is the result contract, and it is the reason Atto is the better home than
the wiki itself. A query returns **`CONFLICT` and `UNKNOWN` as first-class outcomes**,
not only an answer.

That matters because Atto's core invariant is human-gate truth. A retrieval layer that
always answers manufactures confidence where the record is silent or contradictory. One
that can report "these two sources disagree" and "no source covers this" feeds the gate
instead of bypassing it — the same three-outcome shape Collectibles already enforces in
its match gate.

The gap is real: Atto has archive connectors and FIND deep-links to external portals,
but **no index over its own vault**. Contradictions across multi-generational dossiers
are found today by a person remembering both records.

See @sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md.
