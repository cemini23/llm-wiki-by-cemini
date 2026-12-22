---
title: "Google Search Status incident overlay — core update dates and reporting cooldowns"
type: concept
related:
  - sources/eval-2026-12-22-url-12-google-search-status-incident.md
  - entities/tools/google-search-console.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

This page answers one question: how does a weekly SEO report separate a real site change from a Google ranking update? The source is @sources/eval-2026-12-22-url-12-google-search-status-incident.md, a Dual-Track evaluation item verified on 2026-12-22.

## Narrative

### The problem

Weekly GSC reports compare two snapshots. If a core update runs in the same window, a ranking drop can look like a site problem. A report that does not know the update dates sends the operator to the wrong fix.

### The December 2026 core update — verified dates

The public Google Search Status Dashboard record `AXrqxXXdtSjj3672ux7X` gives these dates in the machine-readable feed `https://status.search.google.com/incidents.json`:

| Field | UTC value | Meaning |
|---|---|---|
| `begin` | 2026-11-24T15:02:00+00:00 | Pre-announcement date. **Not** the rollout start |
| `created` | 2026-11-24T15:03:11+00:00 | Record created |
| Disclosure update | 2026-12-16T16:35:47+00:00 | Confirms the release date as **2026-12-02** |
| `end` | 2026-12-18T10:10:00+00:00 | Rollout marked complete |
| `modified` | 2026-12-18T10:10:19+00:00 | Last record change |

The rollout ran from 2026-12-02 to 2026-12-18, which is 16 days. Google disclosed the start date on 12-16, which is 14 days after the start. Google said the rollout "may take up to 3 weeks".

[CONFIRMED] The record lists service Ranking, severity low, `status_impact` SERVICE_INFORMATION, and three updates: the pre-announcement, the release disclosure, and the completion update.

### The January 2027 core update

The same feed lists `fU879N8NogSGvAqh2dqp` with title "January 2027 core update" and `begin` 2026-12-16T18:00:00+00:00. This matches the document claim. The date is a pre-announcement, not a rollout date.

### Rules for an overlay table

- Do not use `begin` as the rollout start date. It is the pre-announcement.
- Get the actual start date from the disclosure update, or parse its text.
- Use `incidents.json`. The per-incident `.json` endpoint returns 404.
- Backfill retroactive dates. An incident can disclose a start date after a weekly report has run.
- Tag weekly reports inside the incident window.
- Suppress low-magnitude alert tickets until a 7-day cooldown after `completed_at` expires. This is a practitioner heuristic, not a Google rule.

## Snippets

> "Released the December 2026 core update on December 2, 2026 ... rollout may take up to 3 weeks" — Google Search Status incident update text. [Source: https://status.search.google.com/incidents.json (retrieved 2026-12-22)]

> "begin is the pre-announcement date (2026-11-24), NOT the actual rollout start date (2026-12-02)." — Phase-0 finding, this wiki. [Source: eval-2026-12-22 Phase-0 re-check]
