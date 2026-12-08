---
title: "eval 2026-12-08 URL 20 — swamp-club/swamp (AGPL/proprietary Deno agent platform, Context)"
type: source
related:
  - sources/eval-2026-12-08-url-14-stitch-loop.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | swamp-club/swamp |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/swamp-club/swamp |
| License | **AGPL-3.0 headers** in the repository, alongside a proprietary "Software License Agreement". A dual and contradictory licence state |
| Stars / commits / issues | NOT FOUND. Self-hosted companion repositories show 0 stars. Active late 2026 (bmannconsulting, Oct 2026) |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

A TypeScript and Deno "behaviour-centric AI platform" from Swamp Club, a company founded February 2026. TechIntelPro reports a $7M seed round; that is a third-party claim. `[NEEDS VERIFICATION 2026-12-08]`

The product authors repeatable AI behaviours, scored-confidence workflows, and agent scaling from laptop to production. Airframe positions it next to Temporal and n8n. Publishing extensions, joining collectives, and leaderboards all require a `swamp-club.com` login.

### The licence problem

Two licence statements sit in one repository:

1. AGPL-3.0 copyright headers, per a commit titled "Add AGPLv3 copyright headers".
2. A proprietary "Software License Agreement".

Two incompatible grants are worse than one restrictive grant. Under AGPL-3.0 alone the tier would be Context. With an added proprietary agreement, the reader cannot say which terms apply to which file. Treat the combination as a hard no.

### Why it loses to the shipped stack

| Need | Swamp | Shipped |
|---|---|---|
| Scheduled behaviour | Deno workflow platform plus account | macOS launchd plus deterministic Python |
| Extension ecosystem | account-gated registry | local scripts in git |
| Runtime | Deno | Python 3.12 |
| Licence | AGPL plus proprietary | none needed |
| Lock-in | `swamp-club.com` login for extensions | none |

`Projects/seo-pulse` and `Projects/GuruWatcher` already run as launchd plus Python. A workflow platform is a net-additive layer over a solved problem.

### The one idea worth naming

"Scored-confidence workflows": a workflow step emits an output with a confidence score, and a later step gates on that score. seo-pulse already does a version of this when it ranks tickets. Record the term, not the product.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Read the Software License Agreement. If it grants a permissive right, the AGPL headers may be boilerplate. If not, the contradiction stands.
- `[NEEDS VERIFICATION 2026-12-08]` Confirm the $7M seed and the founding date at a primary source.

`@sources/eval-2026-12-08-url-14-stitch-loop.md` is the other closed workflow-platform item in this batch.
