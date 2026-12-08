---
title: "eval 2026-12-08 URL 15 — pierre-borckmans/clove (CoW git worktrees, HARNESS_WATCH)"
type: source
related:
  - concepts/local-first-mcp-multi-agent-workbench.md
  - sources/eval-2026-12-08-url-18-atuin.md
  - sources/eval-2026-12-08-url-16-kandev.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | pierre-borckmans/clove |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/pierre-borckmans/clove |
| License | MIT |
| Stars / commits / issues | 75 stars, 2 forks (Trendshift snapshot). Featured 2026-12-02. Exact commit date NOT FOUND. Single maintainer |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** — no brief |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it does

A Rust CLI (`clove`, `brew install pierre-borckmans/tap/clove`). It creates copy-on-write (CoW) git worktrees for parallel coding agents. Three provisioning steps happen at creation:

1. Dependencies are pre-installed (`node_modules`), so no rebuild per worktree.
2. Dev shells are ready.
3. Untracked local files such as `.env` are copied.

A terminal UI tracks active worktrees and cleans up stale ones. It also ships a Claude Code skill.

### Why the idea is good

Parallel agents on one repository need isolated working trees. The raw git command is `git worktree add`. That is fast. Then the agent needs `npm ci`, which is slow, and a fresh `.env`, which is manual. clove removes both steps. On a large repository the saving is large.

The bloat delta is net-negative: one stateless binary replaces a manual four-step procedure.

### Why HARNESS_WATCH and not a pilot

| Risk | Detail |
|---|---|
| Maturity | Created December 2026. One maintainer with about 20 followers. 75 stars. No tagged stability record. |
| Secret leakage | The tool copies `.env` into each worktree. If a worktree is not gitignored correctly, an agent can stage a live API key. |
| Filesystem behaviour | CoW `node_modules` isolation on macOS (APFS clone) is unverified for edge cases. |

The unblock gate is explicit:

1. Sustained maintenance: more than 300 stars or stable multi-contributor activity.
2. A bounded bake-off on `Projects/Atlas101` with three checks:
   - macOS CoW isolation of `node_modules` holds.
   - Zero `.env` leakage to `git status`.
   - More than 5x faster worktree start versus `git worktree add && npm ci`.

### The one line that matters now

If this tool is ever piloted, add a `.gitignore` assertion to the creation step first. A pre-commit check for `.env*` is cheaper than a rotated key.

`@concepts/local-first-mcp-multi-agent-workbench.md` holds the harness comparison. The other watch item in this lane is `@sources/eval-2026-12-08-url-18-atuin.md`.
