---
title: "eval v10.15 URL 9 — deepcoldy/botmux (Feishu/Lark and WeCom bridge for coding agents)"
type: source
related:
  - concepts/tools-we-dont-use.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | deepcoldy/botmux |
| URL | https://github.com/deepcoldy/botmux |
| License | MIT |
| Stars / commits / issues | 2.3k stars, 581 forks. Last commit 16 hours before the Dec 2026 snapshot (PR #4619). Open issue count NOT FOUND; 27 open PRs. |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A bridge from Feishu/Lark and Enterprise WeChat (WeCom) to live-streaming CLI sessions. It spawns sessions for 30+ AI coding agents (Claude Code, Codex, OpenCode, Grok, Pi, and others) per direct message, group, or topic.

It now ships a native macOS Swift app (`Botmux.app`), which replaced Electron in PR #4619, plus a CLI shim.

### Why it failed

It is a **Pass**. Three reasons:

1. **Cloud lock.** It needs a Feishu/Lark or Enterprise WeChat cloud messaging gateway. The local-first gate rejects this: `CLOUD_LOCK_REJECT`.
2. **No stack fit.** Our stack uses Discord for alerts and local terminals. It has no Feishu or WeCom account.
3. **Negative bloat.** It adds a background Swift app, a WebSocket chat gateway, and an external cloud chat dependency. There is no efficiency or accuracy gain over a direct terminal session.

The security risk is real: live shell-capable coding agents exposed over third-party chat webhooks widen the remote command-injection surface.

## Dead Ends

Do not re-evaluate botmux on a star count or an update cadence. The grade fails on the dependency, not on the maturity. The workstation harness runs terminal Claude Code and Cursor. A chat relay to an enterprise messaging cloud adds surface and removes nothing.

Routing: wiki-only; no brief. No cross-wiki route.
