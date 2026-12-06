---
title: "eval v10.14 URL 8 — itsthecsguy/ratchet (Markdown guardrails to Rust checks)"
type: source
related:
  - "@cybersecurity-wiki/concepts/contextual-authorization-agent-benchmark.md"
  - concepts/agent-harness-tooling-2026-11.md
  - briefs/workstation-harness-queue.md
  - sources/eval-v1015-url-02-ratchet.md
  - concepts/agent-prose-audit-protocol.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | itsthecsguy/ratchet |
| Source URL | https://github.com/itsthecsguy/ratchet |
| Type | GitHub repository — Rust CLI and hook runtime |
| Tier | v10.14: Context. v10.15 Track B: HARNESS_WATCH. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-08-ratchet.md` |

## Narrative

### What it is

A multi-crate Rust CLI, skill linter, and coding-agent hook runtime. Crates: `ratchet-cli`, `ratchet-core`, `ratchet-hook`, `ratchet-io`, `ratchet-syntax`, `ratchet-modeltest`. It compiles `CLAUDE.md`, `AGENTS.md`, and `SKILL.md` guidance into deterministic checks. The checks run during linting, on tool-call hooks, and at stop checks.

Metrics: 155 stars (per RepoRanking as of Nov 30, 2026). Created Nov 28, 2026. Last commit and open issues NOT FOUND.

License: NOT FOUND. Not reported in the indexed metadata.

### Revenue lens

- Revenue hypothesis: none. A coding-agent guardrail linter and hook enforcer does not ship in a customer-facing product and does not move revenue.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a reference architecture for turning free-form Markdown agent guardrails into deterministic Rust lint and stop-check rules.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: HARNESS_WATCH.

Reasoning: Ratchet is brand new (created Nov 28, 2026) and has a single contributor. v10.14 capped local coding-agent hook enforcers at Context under Gate #3 (Workstation Harness Freeze), and the SPDX license is unverified.

v10.15 promotes it to HARNESS_WATCH because the core idea is durable: prose guidance becomes an executable check. That is the same property as @cybersecurity-wiki/concepts/contextual-authorization-agent-benchmark.md — a policy is only real when a runtime enforces it and a test shows the model obeys it.

Watch conditions: a verified SPDX license, a second contributor, and a stable rule format.

### Implementation notes

- License and local-first gate: N/A.
- Business risk: very early-stage repository (less than one week old, one contributor) with an unverified license.
- [NEEDS VERIFICATION 2026-12-03]: SPDX license. Exact latest commit date. Open issue count.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

Tracked in `briefs/workstation-harness-queue.md`.
