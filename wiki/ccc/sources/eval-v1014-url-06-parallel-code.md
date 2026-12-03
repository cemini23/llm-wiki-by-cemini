---
title: "eval v10.14 URL 6 — johannesjo/parallel-code (worktree agent orchestrator)"
type: source
related:
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/agent-harness-tooling-2026-11.md
  - briefs/workstation-harness-queue.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | johannesjo/parallel-code |
| Source URL | https://github.com/johannesjo/parallel-code |
| Type | GitHub repository — desktop application |
| Tier | v10.14: Context. v10.15 Track B: HARNESS_WATCH. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-06-parallel-code.md` |

## Narrative

### What it is

A TypeScript / Node.js 22.12+ desktop application, shipped as a macOS universal `.dmg` and Linux `.AppImage`/`.deb`. It spawns Claude Code, Codex, Copilot, OpenCode, Gemini CLI, and Antigravity in isolated git worktrees. `node_modules` are symlinked. It adds a status-sorted task board, inline diff review comments sent back to agents, and QR-code mobile monitoring over Wi-Fi or Tailscale.

Metrics: about 1.1k stars (1,072–1.1k; 153 forks). Last commit Nov 10, 2026 (v5.1.0 release, per SourceForge mirror). Open issues NOT FOUND.

License: MIT.

### Revenue lens

- Revenue hypothesis: none directly. A local developer GUI for running parallel coding-agent worktrees does not ship inside a revenue-generating product.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a reference architecture for git-worktree isolation, symlinked dependency caching, and Tailscale mobile review loops.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: HARNESS_WATCH.

Reasoning: Parallel Code is a well-built, MIT-licensed, local-only desktop orchestrator for running multiple CLI coding agents in git worktrees. v10.14 capped it at Context because it is strictly a developer workstation harness tool with no runtime role in any active product repo.

v10.15 raises it to HARNESS_WATCH on the strength of three patterns: worktree isolation as the unit of parallel work, symlinked `node_modules` as the dependency-cache trick, and a mobile review loop over Tailscale.

**Warning — "passing" is not "shippable".** Running several agents in parallel multiplies the review surface. A green agent run does not prove the merged result works. The review loop must gate the merge.

**MultiVerse warning.** The evaluation memory warns that parallel or multi-agent setups can score lower than a single agent when coordination cost rises. Parallelism is a throughput lever, not a quality lever.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: none.
- [NEEDS VERIFICATION 2026-12-03]: open issue count.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

Tracked in `briefs/workstation-harness-queue.md`.
