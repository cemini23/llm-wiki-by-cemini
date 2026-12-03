---
title: "eval v10.14 URL 15 — run-llama/llama_index (RAG framework, liteparse pointer)"
type: source
related:
  - concepts/multi-agent-framework-landscape-2026-11.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | run-llama/llama_index |
| Source URL | https://github.com/run-llama/llama_index |
| Type | GitHub repository — document ingestion and RAG framework |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-15-llama-index.md` |

## Narrative

### What it is

A Python framework, with a TypeScript version, for document ingestion, indexing, RAG, and agentic workflows. It is `llama-index-core` plus 300+ integrations, supporting local Ollama and HuggingFace or cloud APIs. It sits tightly beside LlamaIndex's cloud LlamaParse enterprise OCR and extraction service and the sibling Apache-2.0 Rust parser `run-llama/liteparse` (13,590 stars).

Metrics: 53,115 stars (8,709 forks). Updated 2 hours before the crawl (v0.14.26 released Nov 13, 2026); exact commit timestamp NOT FOUND. 465 open issues.

License: MIT for the `llama_index` framework. The companion LlamaParse platform is a cloud API service.

### Revenue lens

- Revenue hypothesis: none. No active product requires a heavyweight RAG indexing framework, and cloud LlamaParse violates local-first archival and image constraints.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. `Projects/atto` uses a local Markdown vault and `atto-mcp`. `Projects/collectibles` enforces a Python 3.12 stdlib-only core. `Projects/Atlas101` is a static Astro SSG. `Projects/seo-pulse` uses deterministic SQLite.
- Integration play: wiki-only.
- Improvement: a benchmark reference for the document-parsing and RAG ecosystem, and a pointer to the sibling Apache-2.0 Rust `run-llama/liteparse` if local PDF parsing ever becomes a bottleneck.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: LlamaIndex is a mature MIT-licensed Python document-ingestion and RAG framework. Vendoring it into the portfolio would introduce heavy abstraction bloat without beating a concrete gap in `Projects/atto`, `Projects/collectibles` (stdlib-only core), `Projects/Atlas101`, or `Projects/seo-pulse`. Its cloud LlamaParse OCR service also conflicts with local-first data rules. Context in the CCC wiki is the right destination.

The `liteparse` pointer is the durable item. Keep it as the opt-in local parser if PDF extraction becomes a real bottleneck.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: ecosystem gravity toward paid cloud LlamaParse endpoints, and heavy transitive Python dependency trees.
- [NEEDS VERIFICATION 2026-12-03]: none recorded by the evaluation.

### Routing

Cross-wiki routing: CCC wiki primary. Minor pointer to the OSINT wiki for archival document-parsing benchmarks. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.
