---
title: "eval 2026-12-13 URL 6 — DietrichGebert/ponytail (Context, HARNESS_WATCH)"
type: source
related:
  - concepts/harness-de-bloat-4x4-pattern.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | DietrichGebert/ponytail |
| Source type | URL — GitHub repository. URL 6 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/DietrichGebert/ponytail |
| Licence | **MIT** |
| Stars / commits / issues | **210.6k stars** on Star-History as of 2026-12-12 (Global Rank #32; an earlier SkillsDirectory listing shows 196,658). Active in December 2026; issue #1654 opened minutes before the snapshot. Issue count not found |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

A portable AI coding-agent ruleset and plugin ecosystem. It ships JavaScript lifecycle hooks, an `AGENTS.md`, and skills: `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-task-to-pr`, `ponytail-help`, `ponytail-mcp`, plus a local session board under `~/.config/ponytail/band/`.

Its centre is "The Ladder", a decision hierarchy before any code is written: YAGNI, then reuse, stdlib, native platform, installed dependency, one line, and minimum viable. It pairs the ladder with a trust-boundary rule: never simplify away input validation at a trust boundary. Replies must report what was skipped or unchecked. Deliberate shortcuts are tracked with `shortcut:`/`ponytail:` comments.

### The blocker, recorded exactly

The headline numbers are **author-only benchmarks**. In the author's Claude Code run (39 tasks, a FastAPI and React repo, Opus 5.5, five runs each) Ponytail 5 reports -53% code, -41% time, -26% cost, -45% tokens, and 98% against 68% risky logic shipped with a test. An earlier Haiku 4.5 run reports -54% LOC and -22% tokens. No independent third-party replication was found.

Live evidence raises the cost of adoption:

- **Issue #1596** — the JavaScript hooks edit `settings.json` and trigger CrowdStrike Falcon EDR kills. This is hook and EDR friction.
- **Issue #1356** and **issue #1563** — community reports of test thinning and "lazy" drift, where the lean framing leaks into deferred work, skipped edge cases and design-system friction.
- **Issue #1653** — repeated Codex hook prompts.

The full plugin is net-additive: hooks, `settings.json` edits, six or more slash commands, and Band telemetry. The prose alone is zero-footprint.

### Why HARNESS_WATCH

The ladder matches our stdlib-first discipline. But the savings rest on self-reports, and the live issues show the lean framing can thin tests. It needs an independent three-arm edge-case eval before it moves: baseline, a lean `CLAUDE.md`, and the Ponytail ladder rules. Run it on ten or more real tasks in collectibles and seo-pulse. Require at least 15% token reduction with zero regression in edge-case test coverage or validation rigor. Until that passes, do not install the hooks.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The direct GitHub README fetch failed. Every benchmark number traces to author self-reports.
