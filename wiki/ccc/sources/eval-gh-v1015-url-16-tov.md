---
title: "eval v10.15 URL 16 — richiemcilroy/Tov (TypeScript-shaped language built for coding agents)"
type: source
related:
  - concepts/mcp-developer-error-messages-agent-recovery.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | richiemcilroy/Tov |
| URL | https://github.com/richiemcilroy/Tov |
| License | MIT |
| Stars / commits / issues | 792 stars, 33 forks. Last commit 2 days before the Dec 2026 snapshot (v0.1.0). Open issue count NOT FOUND. |
| Tier | Context |
| Harness verdict | HARNESS_WATCH |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

An early-stage (v0.1.0) TypeScript-shaped programming language built for coding agents. A dependency-free Rust compiler generates C, which links against a C runtime. JavaScriptCore interop covers npm packages.

It removes `any`, `null`, and `==` from the syntax. It exposes `tov check --json`, which returns machine-applicable compiler fixes for agent self-repair. It compiles to small native binaries on macOS arm64 and Linux.

### Why it is Watch

The evaluation does not question the idea. It questions the maturity. Three blockers:

1. **v0.1.0 prototype.** The author states the language changes daily.
2. **No Windows support.**
3. **No class-array support.** Classes cannot go in variables or arrays.

The evaluation sets the watch gate at **v0.5 or later**, with three conditions:

- classes work in arrays and variables
- Windows support exists
- the specification is stable

Then an independent multi-task benchmark must show fewer agent repair turns than `tsc --noEmit` plus Biome or ESLint.

### The pattern worth watching

`tov check --json` is the interesting artefact. A compiler that emits machine-applicable fixes targets the edit-compile-retry loop directly. That is the same lever as developer-facing error text, in the opposite direction: @concepts/mcp-developer-error-messages-agent-recovery.md records that developer-shaped error messages hurt strong agents.

The author reports that Tov beats Node and Bun on all 25 tests on an M4 Max, at about 1.7 MB RAM versus 20–30 MB under Bun. `[TENTATIVE]` The benchmarks are the author's own and are not independently reproduced.

### Instability risk

The bloat delta is net-additive: a non-standard toolchain with an extra Rust/C compile step. Semantic divergence is already visible, such as out-of-bounds array reads that trap instead of returning `undefined`.

Routing: wiki-only; no brief. A game-dev cross-route exists for future native binary compilation. This ingest writes only in `wiki/ccc/`.
