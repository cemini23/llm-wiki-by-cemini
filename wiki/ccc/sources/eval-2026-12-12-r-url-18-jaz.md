---
title: "eval 2026-12-12 second batch URL 18 — jaz-lang/jaz (minimalist agent framework, HARNESS_WATCH)"
type: source
related:
  - sources/eval-2026-12-10-url-18-jaz.md
  - sources/eval-2026-12-12-r-url-01-magnitude.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | jaz-lang/jaz |
| Source type | URL — GitHub repository. Section "URL 18" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/jaz-lang/jaz |
| License | **Apache-2.0** |
| Stars / commits / issues | 80 stars, 11 forks. Updated about three weeks before the snapshot. 1 open issue: #4, LiteLLM v1.107.0 supply-chain compromise |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** — no brief staged |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

### What it is

A Python framework for object-oriented LLM agents built on one primitive: `invoke`, which runs inside a sandboxed Python REPL. Agents pass native Python objects, not JSON schemas. It supports recursive sub-agent delegation, meta-agent prompt tuning, and composable hooks for iteration limits, recursion limits, shared cost budgets, log replay and context-window warnings. The design paper is arXiv:2609.26891.

### The one fact worth keeping

The companion `jaz-evals` repository benchmarks 10 arms across AppWorld and StuLife. It records that prompt-cache hit rates drop sharply at parallelism of 5 or more, against parallelism of 3. That is an empirical number for any fan-out harness, independent of this framework.

### Why it stops at WATCH

- **Maturity:** 80 stars, a young 2026 research codebase.
- **Supply chain:** open issue #4 reports a LiteLLM compromise window on 2026-10-21. The dependency is not pinned or replaced.
- **Track A:** no product lane. Priority #1 stacks avoid metered agent frameworks in runtime loops.

Reopen only after issue #4 is resolved, adoption passes 500 stars or v1.0, and a bake-off beats the current `/route` plus JEV setup on cost or accuracy.

### Open questions

- `[OPEN QUESTION 2026-12-12]` Sandbox isolation boundaries of the Python REPL. Unmeasured.
- `[NEEDS VERIFICATION 2026-12-12]` Whether issue #4 is closed at the time of any future pilot.
