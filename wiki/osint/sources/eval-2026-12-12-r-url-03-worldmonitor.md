---
title: "eval 2026-12-12 second batch URL 3 — koala73/worldmonitor (AGPL-3.0 OSINT dashboard, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-03-worldmonitor.md
  - sources/eval-2026-12-12-r-url-12-oldmapsonline.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | koala73/worldmonitor |
| Source type | URL — GitHub repository. Section "URL 3" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/koala73/worldmonitor |
| License | **AGPL-3.0** |
| Stars / commits / issues | 92k stars, 14.4k forks. Last commit about one week before the snapshot |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A real-time global intelligence dashboard, REST API and MCP server in TypeScript with PostgreSQL. It correlates geopolitics, conflict, shipping chokepoints, markets and country risk on one screen.

### Why it stays read-only

- **Licence.** AGPL-3.0 network copyleft. A modified and hosted copy must disclose its source. It cannot be vendored.
- **Scope.** GuruWatcher is an alert-only claim ledger on a 15-minute timer. It does not need a multi-feed conflict dashboard, and the document keeps this code outside `/opt/guru-watcher/`.
- **Harness.** A news MCP server adds tool-schema weight without improving engineering throughput.

The value is architectural: a worked example of correlating physical telemetry with event headlines on one timeline.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Which market and shipping feeds need paid API keys. `.env.example` was not read in full.
