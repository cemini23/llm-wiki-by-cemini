---
title: "eval 2026-12-12 URL 18 — geni.com (MyHeritage world tree, Context)"
type: source
related:
  - entities/tools/go-geni.md
  - concepts/computational-genealogy-archival-automation.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | geni.com |
| Source type | URL — commercial SaaS, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://www.geni.com/ |
| License | **Proprietary SaaS.** Geni and MyHeritage terms of use |
| Stars / commits / issues | Not applicable. Active in 2026 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document; homepage fetch was blocked) |

## Narrative

A commercial collaborative genealogy service, owned by MyHeritage. One shared "World
Family Tree" connects more than 100 million profiles.

Pricing: Basic is free. Geni Plus is $4.95 per month. Geni Pro is $12.95 per month or
$119.40 per year per third-party reviews. MyHeritage also bundles Geni into its Omni plan
per MyHeritage help docs dated November 2026. Separate paid MyHeritage Data and Complete
subscriptions are needed for historical records.

Documented constraints from the Geni Help Center:

- **GEDCOM export cap.** An export can contain at most four times the number of profiles
  the user personally added. The cap is 5,000 on Basic and 50,000 on Pro.
- **GEDCOM import gates.** An import needs a post-1800 focus person, stops after five
  generations for manual merge, and halts on branches born in 1600 or earlier.
- **API limits.** OAuth 2.0 with PKCE S256 and 90-day rotating refresh tokens. Unapproved
  rate limits are very low and need manual review.

Users complained about the four-times cap and missing branches in the Help Center in
January and August 2026.

### Why Context

- **Cloud lock-in.** A proprietary cloud tree conflicts with a local-first, human-gated
  GEDCOM workflow.
- **Export limits.** The four-times export cap and the 1600 import cutoff block a clean
  round trip.
- **Merge conflicts.** Crowd merges can add unsourced data to a local tree.

The value is competitive and methodological, not technical. The documented friction is
useful material for comparison copy against a local-first tool. A read-only lookup is
acceptable for a family-tree research task, but verify every lead against a primary civil
record and never auto-merge.

### Related pages

- `@entities/tools/go-geni.md` — an Apache-2.0 Go Geni API client, held at Watch with
  terms-of-service and PII gates.
- `@concepts/computational-genealogy-archival-automation.md` — the local archival method
  that this service is compared against.
