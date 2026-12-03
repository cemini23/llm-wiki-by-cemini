---
title: "eval v10.14 URL 17 — langgenius/dify (visual LLMOps platform)"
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
| Title | langgenius/dify |
| Source URL | https://github.com/langgenius/dify |
| Type | GitHub repository — full-stack LLM application platform |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-17-dify.md` |

## Narrative

### What it is

A full-stack visual-canvas LLM app, RAG, and LLMOps platform. Components:

- A Flask / Gunicorn Python API.
- A Next.js / React web UI.
- Go isolated code-execution sandboxes (`sandbox` and `local_sandbox`).
- 23+ vector database connectors (Weaviate, Qdrant, PGVector).
- An OpenDAL storage abstraction.
- Docker Compose self-hosting or Dify Cloud.

Metrics: 158,819 stars (per OSSInsight). Last commit Nov 11, 2026 (commit `edf20b` indexed by DeepWiki). Open issues NOT FOUND.

License: the Dify Open Source License, a modified Apache-2.0 with additional commercial and usage conditions. It is non-permissive.

### Revenue lens

- Revenue hypothesis: none. Deploying a multi-container visual low-code LLM platform adds operational overhead and commercial license friction without solving a gap in the code-first shipped products.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: an architectural reference only, for visual LLMOps observability hooks and Go-based workflow sandboxing (`local_sandbox`).

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: Dify is a widely adopted visual workflow and RAG platform. Its multi-container Docker, Next.js, Flask, and vector-DB stack is heavy bloat relative to the lean code-first pipelines (`Projects/atto`, `Projects/collectibles`, `Projects/Atlas101`, `Projects/seo-pulse`). Its modified Apache-2.0 license carries extra commercial conditions, which disqualifies vendor-in under Gate #4 and caps it at Context in the CCC wiki.

The license is the blocking fact. This is not classic copyleft. It is a restricted Apache-2.0.

### Implementation notes

- License and local-first gate: EXTRACT_ONLY_COPYLEFT.
- Business risk: the custom "Apache 2.0 with additional conditions" license (non-permissive commercial restrictions, not classic copyleft) limits multi-tenant and white-label usage. Self-hosting expands the security surface; prior advisory GHSA-hqcx-598m-pjq4 applies.
- [NEEDS VERIFICATION 2026-12-03]: exact current open issue count. The latest commercial exception clauses in the Dify Open Source License.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.
