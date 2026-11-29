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
wire_status: runtime_wired
---

## Raw Concept

**What prompted this page:** K292 tool eval (2026-10-16). Phase-0 licence read via `gh api`. The 2026-10-16 clone lived in `.local/adopts/k292/` as a REFERENCE copy with no install.

**That state is superseded.** The K292 slot now names Atto's shipped Mandato feature, and `xerj` is wired into the Atto product. Current state per 2026-11-29:

| Field | Value |
|---|---|
| Clone | `~/Projects/atto/.local/adopts/xerj` (gitignored) |
| Commit | `6c5f08f` |
| Licence | Apache-2.0 `[CONFIRMED]` — read from the clone's `LICENSE` file |
| Wired in Atto | commit `1db4e03`, "Add xerj vault index and geo-sleuth locate adapters" |

Its companion adapter, `geo-sleuth`, sits beside it: `~/Projects/atto/.local/adopts/geo-sleuth` at `919f4b3`, **MIT**, wired in the same Atto commit.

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

### Shipped 2026-11-29 — wired into Atto

The Extract landed. Atto commit `1db4e03` adds the xerj vault index adapter and the geo-sleuth locate adapter together. `xerj` is at `6c5f08f` inside `~/Projects/atto/.local/adopts/`, licensed Apache-2.0; `geo-sleuth` is at `919f4b3`, licensed MIT. Both directories are gitignored, so the clones stay local and the Atto repo carries only the wiring.

The earlier page state said "no install, 0 Integrate GO". That is no longer true, and the difference matters: this is now shipped code in a product, not a reference clone.
