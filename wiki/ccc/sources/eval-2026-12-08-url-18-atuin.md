---
title: "eval 2026-12-08 URL 18 — atuinsh/atuin (shell and agent-session history, HARNESS_WATCH)"
type: source
related:
  - concepts/local-first-mcp-multi-agent-workbench.md
  - sources/eval-2026-12-08-url-15-clove.md
  - sources/eval-2026-12-08-url-16-kandev.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | atuinsh/atuin |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/atuinsh/atuin |
| License | NOT FOUND in the retrieved pages. The SPDX string was not captured. `[NEEDS VERIFICATION 2026-12-08]` |
| Stars / commits / issues | 32,600 stars, 1.1k forks (official docs header). v18.25.1. Exact commit date NOT FOUND; the docs page is dated July 2026 |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** — no brief |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it does

A command-line tool that replaces the raw shell history with a fast, searchable local index. The important change for this workstation: it now indexes **both shell history and AI agent sessions**. Commands and agent runs become searchable and resumable.

The official FAQ states that the tool runs local-only, with zero external network requests, when update checks are disabled and sync is not configured. Issue #3425 describes a modular split between the core binary, remote sync, and the daemon.

### Why this is the strongest watch item in the batch

| Axis | Finding |
|---|---|
| Maturity | 32,600 stars, version 18.x, multi-year history |
| Local-first | Zero-network mode is documented in the FAQ |
| Bloat delta | Net-negative: one binary replaces Ctrl-R hunting and ad-hoc terminal-log digging |
| Reach | Covers about eight active repositories plus remote cold-store sessions |

The evaluation calls it the highest-maturity workstation candidate in the batch. The judgement is sound.

### Why HARNESS_WATCH and not a pilot

One reason only: **the SPDX licence string was not captured.** The anti-hallucination rule forbids a pilot on an unconfirmed licence. This is a 10-second check, not a design problem.

### The unblock gate

1. Read `LICENSE` and confirm a permissive SPDX licence.
2. Disable update checks and sync. Confirm zero network traffic.
3. Enable secret filtering, so an API key passed inline on a command line never persists in the index.
4. Run a 7-day recall test on Claude Code agent sessions across three or more repositories.

### The risk that needs a rule now

A shell history database captures every command. Inline secrets become permanent records. The workstation passes `seo-pulse`, Cloudflare, and GuruWatcher credentials. If atuin is ever piloted, the secret-filter rules must land in the same commit as the install.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm the licence file at source.
- `[NEEDS VERIFICATION 2026-12-08]` Confirm the Claude Code session index format in v18.25.1.
- `[OPEN QUESTION 2026-12-08]` Measure the index size after 30 days across the full repository set.

See `@concepts/local-first-mcp-multi-agent-workbench.md`. The other watch item is `@sources/eval-2026-12-08-url-15-clove.md`.
