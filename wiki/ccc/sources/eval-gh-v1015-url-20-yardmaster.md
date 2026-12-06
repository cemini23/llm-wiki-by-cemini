---
title: "eval v10.15 URL 20 — bartan34/yardmaster (Rust skills manager for 9 coding agents)"
type: source
related:
  - concepts/skill-vetting.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | bartan34/yardmaster |
| URL | https://github.com/bartan34/yardmaster |
| License | MIT, claimed by the author in a Reddit showcase. The repository LICENSE file was not verified. `[NEEDS VERIFICATION 2026-12-06]` |
| Stars / commits / issues | **NOT FOUND / NOT FOUND / NOT FOUND.** The only verified record is the author's r/claudeskills showcase post. |
| Tier | Context |
| Harness verdict | HARNESS_WATCH |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A local Rust skills manager and agent diagnostics tool. It supports 9 AI coding agents (Claude Code, Codex, Gemini CLI, and others) through three surfaces:

- a macOS tray app
- a Homebrew CLI (`brew install bartan34/tap/yardmaster`)
- a 16-tool MCP server (`yardmaster-mcp`)

It centralises skills in `~/.agents/skills` through symlinks. It detects `broken_link`, `out_of_sync`, `invalid`, and `too_long` skills, with a dry-run default. It monitors live sessions, ports, and plan limits. It cleans disk caches to the Trash. It scans agent transcripts for leaked API keys, masked.

### Why it is Watch

**The maturity signal is absent.** Stars, commits, and issues are NOT FOUND. The only record is the author's Reddit post. Gate #3 needs a maturity signal, and there is none.

The second blocker is harness shape. Our workstation runs two agents (Claude Code and Cursor), not nine. The 16-tool MCP server adds tool-schema tax, which contradicts the CLI-first lesson from @sources/eval-gh-v1015-url-19-freehand.md.

The evaluation records one positive property: centralised detection of `too_long` skills prevents a per-turn token tax. That is the same token concern as @concepts/agent-skills-progressive-disclosure.md.

### Watch gate

Before any use:

1. Verify the GitHub repository: stars, commit cadence, LICENSE file.
2. Read the Rust source. An unaudited single-developer binary touches `~/.agents/skills`, agent configuration folders, and raw session transcripts that hold credentials.
3. Run CLI-only. Never mount the 16-tool MCP into daily sessions.
4. Check whether a 10-line shell script already covers symlink and secret-lint needs for two agents.

### Verification gaps

- The MIT claim is the author's own. `[NEEDS VERIFICATION 2026-12-06]`
- No independent security audit exists. `[NEEDS VERIFICATION 2026-12-06]`
- The tool has no telemetry and no accounts, per the author, with dry-run default. `[NEEDS VERIFICATION 2026-12-06]`

Routing: wiki-only; no brief. A cybersec cross-route exists for the transcript secret-leak scan pattern. This ingest writes only in `wiki/ccc/`.
