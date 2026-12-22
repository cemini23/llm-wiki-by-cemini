---
title: "eval 2026-12-22 URL 18 — LucasFerrazSEO/seo-geo-templates (UNVERIFIED_RETRIEVAL, Priority #1 retry)"
type: source
related:
  - concepts/schema-markup-local.md
  - concepts/generative-engine-optimization.md
  - concepts/seo-eval-retrieval-queue.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | LucasFerrazSEO/seo-geo-templates |
| Source type | URL — GitHub repository, evaluated in the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22). This item is a section of that batch document |
| URL | https://github.com/LucasFerrazSEO/seo-geo-templates |
| Licence | NOT FOUND — verify the LICENSE file directly |
| Stars / commits / issues | NOT FOUND / NOT FOUND / NOT FOUND |
| Tier | **UNVERIFIED_RETRIEVAL** — brief action `RETRY_LOCAL_PREFETCH` |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What was retrieved

Only the author profile `github.com/LucasFerrazSEO` was retrieved. No LICENSE, README, template files, stars, or `.env.example` were confirmed for this repository.

Do not transfer metadata from the sibling repo LucasFerrazSEO/schema-org-templates-br. It is a different slug. Do not copy its commit hash, README, or Brazilian-Portuguese business templates onto this repo.

### Why the tier is UNVERIFIED_RETRIEVAL

The author is credible, so this is a Priority #1 local pre-fetch item. Static SEO/GEO templates could strengthen FlavorOrigins (Atlas101) Astro/Zod depth gates and seo-pulse structured-data checks. Because the primary metadata was not retrieved, Gate #5 and Gate #6 require UNVERIFIED_RETRIEVAL plus `BUDGET_DECISION_REQUIRED`.

### Retry commands (verbatim from the document)

```
gh repo view LucasFerrazSEO/seo-geo-templates --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef
gh api repos/LucasFerrazSEO/seo-geo-templates/git/trees/HEAD?recursive=1 --jq '.tree[].path'
```

### Candidate fit and risk

- Overlaps: flavororigins PARTIAL; seo-pulse PARTIAL.
- FlavorOrigins has a zero-copyleft mandate: MIT, Apache, BSD, CC0, or CC BY 4.0 only.
- Check Portuguese vs. English template content. Make sure bulk-templated markup does not bypass the FlavorOrigins Information Gain and Zod depth gates.
- The document pairs this item with URL 16 for a Batch 2 pre-fetch.

### Limits

- No Phase-0 re-check was run.
- The verdict stays open in @concepts/seo-eval-retrieval-queue.md.

## Snippets

> "Reject metadata from sibling repo LucasFerrazSEO/schema-org-templates-br (different repository slug — do NOT transfer its commit hash, README, or Brazilian-Portuguese business templates onto seo-geo-templates)." — Dual-Track Multi-Wiki Asset Evaluation.docx, URL 18. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Credible author (LucasFerrazSEO) warrants priority local gh pre-fetch because static SEO/GEO templates could strengthen FlavorOrigins (Atlas101) Astro/Zod depth gates and seo-pulse checks." — same document. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Check Portuguese vs. English template content and ensure no bulk-templated markup bypasses FlavorOrigins Information Gain / Zod depth gates." — same document. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]
