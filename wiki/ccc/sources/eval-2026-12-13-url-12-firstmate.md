---
title: "eval 2026-12-13 URL 12 — kunchenguid/firstmate (captain-and-crew orchestration distro, HARNESS_WATCH)"
type: source
related:
  - sources/eval-2026-12-13-url-15-mex.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | kunchenguid/firstmate |
| Source type | URL — GitHub repository. Section "URL 12" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/kunchenguid/firstmate |
| License | **MIT**, verified directly in the repository `LICENSE` file |
| Stars / commits / issues | 7,833 stars and 2,526 forks on OSSInsight. Growth: 2,066 on 2026-07-28; 6,598 to 8.4k cited in X mentions. Active; Context7 updated about one month before the snapshot. 383 open issues on 2026-07-28; the current count is **NOT FOUND** |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** — no brief staged |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### What it is

A Shell-based, zero-binary multi-agent orchestration distro. The pitch is "Talk to one
agent. Ship with a crew." It is git-cloned, not installed. One coordinator agent talks to
the user and delegates to parallel worker crewmates.

- **Agents:** Claude Code, Codex, Pi, Grok, OpenCode, Cursor Agent CLI, Antigravity CLI.
- **Session backend:** tmux, or Herdr, Zellij, cmux, Orca.
- **Isolation:** one git worktree per worker.
- **Skills:** bundled internal skills under `.agents/skills/`, marked `metadata.internal: true`.
  A standalone public `skills/stow` does a session-knowledge sweep with tiered decay and
  archival.
- **Modes:** `/afk` away-mode supervision, `/quiet`, and cheaper-model pinning for
  supervision.

### Why it stops at WATCH

- **Overhead.** An independent architectural teardown warns it is overhead for single-focus
  product work: "setup theatre — building tools, never products".
- **Churn.** 383 open issues and early error-handling caveats make full adoption
  net-additive complexity today.
- **Bloat.** The bloat delta is net-additive: a cloned workspace distro, a tmux or
  supervision daemon, and a multi-worktree fleet.
- **Token and review risk.** Parallel worktree fleets multiply token spend and human PR
  review load unless merge and QA gates are automated first.

The design patterns are still worth keeping: `metadata.internal: true` skill isolation,
worktree isolation, and explicit escalation rules.

### Reopen conditions

Adopt or extract only if workstation telemetry shows three or more concurrent coding-agent
worktrees running routinely per day, with measurable tab-juggling or review-latency
bottlenecks, and the open-issue churn has stabilized. Evaluate `skills/stow` separately if
the deja-vu pilot leaves a curation gap.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The current open issue count. 383 was recorded on
  2026-07-28.
