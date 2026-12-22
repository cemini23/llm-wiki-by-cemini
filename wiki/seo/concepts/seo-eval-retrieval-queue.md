---
title: "SEO eval retrieval queue — UNVERIFIED_RETRIEVAL items awaiting local pre-fetch"
type: concept
related:
  - sources/eval-2026-12-22-url-04-seo-party.md
  - sources/eval-2026-12-22-url-13-seo-stuff-ai-seo.md
  - sources/eval-2026-12-22-url-15-linkedin-jake-ward-2027-predictions.md
  - sources/eval-2026-12-22-url-16-lucasferraz-topical-map-seo-geo.md
  - sources/eval-2026-12-22-url-17-drivenly-geo-toolkit.md
  - sources/eval-2026-12-22-url-18-lucasferraz-seo-geo-templates.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Hub for SEO evaluation items that received the tier **UNVERIFIED_RETRIEVAL**. The evaluation could not read the primary page or repository. It also confirmed no HTTP 404/410 or DNS failure. The source batch is the Dual-Track Multi-Wiki Asset Evaluation (2026-12-22).

## Narrative

### The rule

Under Gate #5, an item with no primary content and no confirmed hard failure does not get Pass or UNAVAILABLE. It goes to the retry queue with brief action RETRY_LOCAL_PREFETCH. The item is not a Dead End. The verdict stays open until a local fetch succeeds or returns a hard failure.

### Items in this queue — 2026-12-22

| Item | Target | Retry command | Topical link |
|---|---|---|---|
| URL 4 | https://seo.party/ | `curl -I -L https://seo.party/` | none yet |
| URL 13 | https://www.seo-stuff.com/ai-seo | `curl -I -L https://www.seo-stuff.com/ai-seo` | @concepts/generative-engine-optimization.md |
| URL 15 | LinkedIn — Jake Ward, 21 SEO predictions 2027 | `curl -I -L https://www.linkedin.com/pulse/21-seo-predictions-2027-jake-ward-ccwje` or an authenticated browser view | @concepts/generative-engine-optimization.md |
| URL 16 | github.com/LucasFerrazSEO/topical-map-seo-geo | `gh repo view LucasFerrazSEO/topical-map-seo-geo --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef`; `gh api repos/LucasFerrazSEO/topical-map-seo-geo/git/trees/HEAD?recursive=1 --jq '.tree[].path'` | @concepts/content-strategy-local.md |
| URL 17 | github.com/drivenly/geo-toolkit | `gh repo view drivenly/geo-toolkit --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef`; `gh api repos/drivenly/geo-toolkit/git/trees/HEAD?recursive=1 --jq '.tree[].path'` | @concepts/geo-visibility-measurement.md |
| URL 18 | github.com/LucasFerrazSEO/seo-geo-templates | `gh repo view LucasFerrazSEO/seo-geo-templates --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef`; `gh api repos/LucasFerrazSEO/seo-geo-templates/git/trees/HEAD?recursive=1 --jq '.tree[].path'` | @concepts/schema-markup-local.md |

### Batch 2 retry results - 2026-12-22

Read-only local verification completed for the Batch 2 Retry Queue. All 9 GitHub repositories are live, have 0 stars, and were pushed in the same minute on 2026-12-22 (13:51 to 13:52 UTC).

| Repository | Licence | Created | Grade | Note |
|---|---|---|---|---|
| drivenly/geo-toolkit | MIT | 2026-12-22 12:55Z | SKIP / SUPERSEDED | 124 KB; llms.txt templates, JSON-LD templates, checklist |
| LucasFerrazSEO/topical-map-seo-geo | Other (LICENSE + LICENSE-CODE) | 2026-12-22 12:46Z | SKIP / SUPERSEDED | 240 KB; docs, data, schema; new and unvetted |
| LucasFerrazSEO/seo-geo-templates | Other (CC BY 4.0 per description; LICENSE + LICENSE-CODE) | 2026-12-18 | SKIP / SUPERSEDED | 685 KB; Markdown, CSV, XLSX and DOCX templates |
| LucasFerrazSEO/citability-lint | MIT | 2026-09-25 | SKIP / SUPERSEDED | 49 KB; Brazilian Portuguese heuristics |
| LucasFerrazSEO/chunk-boundary-lint | MIT | 2026-09-25 | SKIP / SUPERSEDED | 39 KB; Brazilian Portuguese heuristics |
| LucasFerrazSEO/jsonld-graph-check | MIT | 2026-09-25 | SKIP / SUPERSEDED | 43 KB; JSON-LD graph validator |
| LucasFerrazSEO/faq-schema-parity-check | MIT | 2026-09-25 | SKIP / SUPERSEDED | 39 KB; FAQPage parity check |
| LucasFerrazSEO/ai-crawler-log-parser | MIT | 2026-09-25 | SKIP / SUPERSEDED | 46 KB; offline AI crawler log parser |
| LucasFerrazSEO/snippet-pixel-measure | MIT | 2026-09-25 | EXTRACT-CONCEPT | 52 KB; native pixel-width check implemented directly in seo-pulse (`aeo_hygiene.py`), no 0-star dependency added |

**Google Search Status record.** `https://status.search.google.com/incidents.json` (HTTP 200) contains `fU879N8NogSGvAqh2dqp`: "January 2027 core update", preannounced, `begin` 2026-12-16T18:00:00Z. The record is already ingested into `seo:pulse` (`ranking_incidents`, status `preannounced`, last checked 2026-12-22T14:47:14Z).

### Rules for the retry

- Check the SPDX licence directly. Do not assume MIT from a sibling repository.
- Grade Pass if `diskUsage` is 0.
- Inspect `.env.example`, `.dev.vars.example`, and the README for paid API keys.
- For non-GitHub pages, check headers and HTML first. Open URL 15 in a browser.
- Do not copy metadata from a sibling repo onto the unverified slug.

## Snippets

> "No primary content was retrieved and no explicit HTTP 404/410/DNS failure was confirmed." — Dual-Track Multi-Wiki Asset Evaluation.docx, URL 13. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Under Gate #5, assign UNVERIFIED_RETRIEVAL and queue for local fetch rather than grading Pass or UNAVAILABLE" — same document, URL 4.
