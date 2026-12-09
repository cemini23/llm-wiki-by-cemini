---
title: "eval 2026-12-08 URL 18 — atuinsh/atuin (shell history, MIT, HARNESS_PILOT bounded)"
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
| License | **MIT** — `gh api repos/atuinsh/atuin/license` returned `MIT` on 2026-12-08 |
| Stars / commits / issues | 32,965 stars. Latest release **v18.27.0**, published 2026-12-09. Pushed 2026-12-09 |
| Tier | **Context** |
| Harness verdict | **HARNESS_PILOT** — bounded, daemon-free scope (1 of 2 slots for the 2026-12-08 batch) |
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

### License unblock — 2026-12-08

`gh api repos/atuinsh/atuin/license --jq '.license.spdx_id'` returned **MIT**. The one blocker on the page is gone.

The offline claim is also documented at source. The FAQ states that with `update_check` off and sync not configured, Atuin makes no network requests of its own. The config reference confirms `update_check`, `auto_sync` and `sync_address`. Secret filtering is a real config surface: `history_filter`, `cwd_filter`, `command_filter`, `sensitive_files`, `redact_patterns` and `capture_tools`.

### The daemon conflict — the bound this pilot must carry

The headline feature — indexing Claude Code, Codex and OpenCode agent sessions — **needs the Atuin daemon**: `atuin setup --only --threads --daemon`. Output capture needs the daemon plus `pty-proxy`. MCP access needs the daemon.

The pilot guardrail says *no background daemon*. Those two requirements cannot both hold. The resolution:

- **In scope:** the local shell-history index only. Search, resume, stats, and the MIT binary itself.
- **Out of scope until a separate decision:** agent-thread capture, output capture, the MCP server, and therefore `atuin resume` across machines.
- **Consequence for the recall check:** it measures shell-history recall across three or more repos, not agent-session recall. The agent-session claim stays `[NEEDS VERIFICATION]` until a daemon decision is made.

### Pilot gate — bounded

| # | Gate | Pass condition |
|---|---|---|
| 1 | Licence | MIT confirmed — **PASS 2026-12-08** |
| 2 | Offline | `update_check = false`, `auto_sync = false`, sync unconfigured. Confirm zero network traffic over one recorded session |
| 3 | Secret filter | `redact_patterns` covers inline `*_KEY`, `*_TOKEN`, `*_SECRET` values; `history_filter` blocks `--password`, `Authorization:`, `-H "X-Api-Key`. Prove with a planted fake key that never reaches the index |
| 4 | No daemon | No `atuin daemon` process, no launchd plist, no autostart |
| 5 | Recall | 7 days across `atto`, `seo-pulse` and `collectibles`: ≥10 known commands retrieved by query, zero misses on a fixed 10-command list |

Stop rule: any network request, any secret in the index, or a daemon process → uninstall and record the failure here.

### The risk that needs a rule now

A shell history database captures every command. Inline secrets become permanent records. The workstation passes `seo-pulse`, Cloudflare, and GuruWatcher credentials. If atuin is ever piloted, the secret-filter rules must land in the same commit as the install.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm the Claude Code session index format in v18.27.0. Blocked: thread capture needs the daemon, which this pilot excludes.
- `[OPEN QUESTION 2026-12-08]` Measure the index size after 30 days across the full repository set.
- `[OPEN QUESTION 2026-12-08]` Decide whether a foreground-only daemon mode is acceptable. If not, the agent-session feature stays out of scope.

See `@concepts/local-first-mcp-multi-agent-workbench.md`. The other watch item is `@sources/eval-2026-12-08-url-15-clove.md`.
