---
title: "eval 2026-12-10 URL 3 — koala73/worldmonitor (AGPL OSINT dashboard, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-09-atlas-suisse.md
  - sources/eval-2026-12-10-url-12-oldmapsonline.md
  - sources/eval-2026-12-12-r-url-03-worldmonitor.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | koala73/worldmonitor |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Batch Resource Evaluation (batch 2026-12-10) |
| URL | https://github.com/koala73/worldmonitor |
| License | **AGPL-3.0** |
| Stars / commits / issues | 92k stars (repo snapshot; an earlier third-party profile read 2,500 from a stale snapshot). TypeScript + PostgreSQL. Active in December 2026 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed |

## Narrative

A real-time global intelligence dashboard, REST API and MCP server at worldmonitor.app. It correlates geopolitics, conflicts, shipping chokepoints, markets and country risk over live feeds.

### Why Context

- **Licence.** AGPL-3.0 blocks vendor-in and workstation pilot. Network use of a modified copy triggers source disclosure.
- **Weight.** A TypeScript plus PostgreSQL plus MCP runtime is net-additive and adds tool schemas to every session.
- **Gap.** GuruWatcher is an alert-only newsletter claim ledger on a 15-minute timer. It does not need a multi-feed conflict dashboard.

The reference value is architectural: how to correlate physical and macro telemetry with event headlines. Keep it outside `/opt/guru-watcher/`.

### Open questions

- `[NEEDS VERIFICATION 2026-12-10]` Which feeds require paid API keys. The `.env.example` was not fully inspected.
