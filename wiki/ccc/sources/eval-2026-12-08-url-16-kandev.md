---
title: "eval 2026-12-08 URL 16 — kdlbs/kandev (AGPL-3.0 AI Kanban control plane, Context)"
type: source
related:
  - concepts/local-first-mcp-multi-agent-workbench.md
  - sources/eval-2026-12-08-url-15-clove.md
  - sources/eval-2026-12-08-url-18-atuin.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | kdlbs/kandev |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/kdlbs/kandev |
| License | **AGPL-3.0** for the core. Companion plugins are MIT, including `kandev-plugin-session-cost` and `kandev-plugin-nono` (sandbox) |
| Stars / commits / issues | 1,244 stars. v0.105.0, active December 2026. 157 open issues |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

A self-hostable "AI Kanban and Development Environment". It orchestrates multiple coding agents across a Kanban board, reviews diffs, and opens pull requests. Zero telemetry, no account.

Architecture: a Go backend (about 60% of the code) serving WebSockets and an embedded TypeScript/JS single-page app. An optional Rust/Tauri desktop wrapper. Install with `brew install kdlbs/kandev/kandev` or `npx kandev`.

### The copyleft finding

**AGPL-3.0 core.** This is a hard block for HARNESS_PILOT. The MIT plugins are separate and can be read.

### Why it loses to the terminal workflow

| Need | Kandev | Shipped |
|---|---|---|
| Parallel agent tracking | Kanban web app plus Go server | git worktrees plus a Markdown queue |
| Diff review | in-app | `git diff` and a review agent |
| Cost telemetry | `kandev-plugin-session-cost` | Claude Code native token and cache counts |
| Footprint | persistent server, SPA, optional Tauri app | zero daemon |
| Licence | AGPL-3.0 core | none needed |

A Kanban board is a good UI for a human manager. It is a heavy dependency for a single operator with a Markdown upgrade queue.

### The one concept worth taking

`kandev-plugin-session-cost` tracks token spend per session and shows it as a bar. The concept is cheap to copy: sum the per-turn cost from the harness log and print it. That is about 30 lines of Python, and it has no licence entanglement.

### Stability note

The version moves from v0.99.1 to v0.105.0 with 157 open issues. A pre-1.0 server with that churn is a maintenance cost, not a stabiliser.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm the AGPL-3.0 core licence at source, and confirm the plugin licences.
- `[OPEN QUESTION 2026-12-08]` Does a per-session cost bar already exist in the Claude Code status line? If yes, the plugin concept adds nothing.

See `@concepts/local-first-mcp-multi-agent-workbench.md`.
