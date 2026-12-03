---
title: "eval v10.14 URL 16 — deepset-ai/haystack (typed RAG DAG pipelines)"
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
| Title | deepset-ai/haystack |
| Source URL | https://github.com/deepset-ai/haystack |
| Type | GitHub repository — Python RAG framework |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-16-haystack.md` |

## Narrative

### What it is

An open-source Python framework for building explicit, typed, testable DAG pipelines for production RAG, hybrid search, and agentic applications.

Metrics: 27,120 stars (per XERJ citing the GitHub API as of Nov 27, 2026). Last release v3.5.0 on Nov 10, 2026; exact latest commit NOT FOUND. Open issues NOT FOUND.

License: NOT FOUND. Described as open source and free in XERJ's Nov 27, 2026 comparison, but the exact SPDX identifier was not printed.

### Revenue lens

- Revenue hypothesis: none. The active Python pipelines are intentionally lean and deterministic: a stdlib-only Collectibles core, SQLite seo-pulse, and a lean GuruWatcher claim ledger. They do not need a general-purpose RAG DAG framework.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a reference benchmark for typed, unit-testable search and RAG pipeline design, compared with LangChain and LlamaIndex.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: Haystack v3.5.0 is a respected Python framework for explicit, typed RAG pipelines. None of the shipped Priority #1–#3 stacks has a production-RAG gap that justifies an orchestration framework over lean stdlib, SQLite, or MCP code. It belongs in the CCC wiki as Context reference intel.

### Implementation notes

- License and local-first gate: N/A.
- Business risk: unnecessary dependency bloat if introduced into lean stdlib or static-first repositories.
- [NEEDS VERIFICATION 2026-12-03]: confirm the SPDX license directly from the repository LICENSE file. Current open issue count.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.
