---
title: "eval 2026-12-22 URL 12 — Google Search Status incident AXrqxXXdtSjj3672ux7X (Extract)"
type: source
related:
  - concepts/google-search-status-incident-overlay.md
  - entities/tools/google-search-console.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Google Search Status Dashboard — "December 2026 core update" incident `AXrqxXXdtSjj3672ux7X` |
| Source type | URL — official Google Search Status Dashboard incident page, evaluated in the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22). This item is a section of that batch document |
| URL | https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X |
| Licence | N/A — public Google Search Status Dashboard metadata; clean-room ingestion and annotation pattern |
| Stars / commits / issues | N/A / N/A / N/A |
| Tier | **Extract** — brief action `MERGE_INTO_PROJECT_ROLLUP` (seo-pulse) |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed (evaluation document plus the Phase-0 fetch on 2026-12-22) |

## Narrative

### What the source is

An official Google Search Status Dashboard incident record. Title: "December 2026 core update". Service: Ranking. Severity: low. `status_impact`: SERVICE_INFORMATION.

### Timeline — from the Phase-0 JSON fetch

| Field | Value (UTC) |
|---|---|
| Pre-announcement (`begin`) | 2026-11-24T15:02:00+00:00 |
| Record created | 2026-11-24T15:03:11+00:00 |
| Actual rollout start | **2026-12-02** — stated in update text only |
| Disclosure update created | 2026-12-16T16:35:47+00:00 |
| Rollout complete (`end`) | 2026-12-18T10:10:00+00:00 |
| Record modified | 2026-12-18T10:10:19+00:00 |

The rollout ran 16 days. Google disclosed the start date 14 days after it began. The completion update was created 2026-12-18T10:09:53+00:00. The record has three updates: pre-announcement, release disclosure, completion.

### Phase-0 result — 2026-12-22

| Check | Result |
|---|---|
| Incident page | `GET https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X` returned HTTP 200, text/html |
| Machine-readable feed | `GET https://status.search.google.com/incidents.json` returned HTTP 200, application/json |
| Feed content | A list of 13 incident records. It holds `AXrqxXXdtSjj3672ux7X` and `fU879N8NogSGvAqh2dqp` |
| January 2027 record | Title "January 2027 core update", `begin` 2026-12-16T18:00:00+00:00 |
| Per-incident JSON | Returns 404. Use `incidents.json` |
| **Correction** | In the JSON, `begin` is the pre-announcement date (11-24). It is NOT the rollout start (12-02). The rollout date appears only in the disclosure update text. Code must parse that update, not `begin` |

**Phase-0 PASS.** The Extract stands.

### Why Extract

seo-pulse diffs weekly GSC, Bing, PSI, and Cloudflare snapshots in SQLite. It has no ranking-incident overlay. The 14-day disclosure gap means unannotated weekly diffs can misattribute ranking shifts to site deploys and emit premature action tickets.

The extraction shape is a clean-room, read-only, pure Python 3.12 stdlib addition: `urllib.request` plus `sqlite3`. It adds a `ranking_incidents` table: `incident_id`, `announced_at`, `actual_start_at`, `confirmed_at`, `completed_at`, `cooldown_until` (completed_at + 7d). It backfills retroactive `actual_start_at`, tags affected weekly reports, and suppresses low-magnitude tickets until the 7-day post-rollout cooldown expires. The cooldown is a practitioner heuristic.

### Limits

- Gate #6: `FREE_API_VERIFIED` — public unauthenticated feed, no API key or metered inference.
- Business risk: low. The overlay is read-only. A human still reviews high-magnitude drops after cooldown.
- Related concept: @concepts/google-search-status-incident-overlay.md.

## Snippets

> "Released the December 2026 core update on December 2, 2026 ... rollout may take up to 3 weeks" — Google Search Status update text. [Source: https://status.search.google.com/incidents.json (retrieved 2026-12-22)]

> "Because Google waited 14 days (Dec 2 → Dec 16) to disclose the actual start date, unannotated weekly diffs misattribute ranking shifts to site deploys and emit premature Markdown action tickets." — Dual-Track Multi-Wiki Asset Evaluation.docx, URL 12. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Confirm whether status.search.google.com exposes a public machine-readable JSON/RSS feed vs. HTML parse before writing the collector." — same document. Answered by Phase-0 on 2026-12-22: JSON feed. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]
