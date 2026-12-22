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

### Rules for the retry

- Check the SPDX licence directly. Do not assume MIT from a sibling repository.
- Grade Pass if `diskUsage` is 0.
- Inspect `.env.example`, `.dev.vars.example`, and the README for paid API keys.
- For non-GitHub pages, check headers and HTML first. Open URL 15 in a browser.
- Do not copy metadata from a sibling repo onto the unverified slug.

## Snippets

> "No primary content was retrieved and no explicit HTTP 404/410/DNS failure was confirmed." — Dual-Track Multi-Wiki Asset Evaluation.docx, URL 13. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Under Gate #5, assign UNVERIFIED_RETRIEVAL and queue for local fetch rather than grading Pass or UNAVAILABLE" — same document, URL 4.
