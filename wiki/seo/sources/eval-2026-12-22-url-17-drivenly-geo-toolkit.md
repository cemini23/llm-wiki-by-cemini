---
title: "eval 2026-12-22 URL 17 — drivenly/geo-toolkit (UNVERIFIED_RETRIEVAL, Priority #1 retry)"
type: source
related:
  - concepts/generative-engine-optimization.md
  - concepts/geo-visibility-measurement.md
  - concepts/seo-eval-retrieval-queue.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | drivenly/geo-toolkit |
| Source type | URL — GitHub repository, evaluated in the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22). This item is a section of that batch document |
| URL | https://github.com/drivenly/geo-toolkit |
| Licence | NOT FOUND |
| Stars / commits / issues | NOT FOUND / NOT FOUND / NOT FOUND |
| Tier | **UNVERIFIED_RETRIEVAL** — brief action `RETRY_LOCAL_PREFETCH` |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What was retrieved

Only the agency domain drivenly.io was retrieved. It is an SEO/AEO/GEO agency. The document rejects unrelated results: a Gumroad "GEO Mastery Toolkit", dewriteking.com, tryprofound.com, geo-audit.emporiosolutions.com, and Muck Rack.

No GitHub metadata was confirmed for this repo: no LICENSE, README, tree, stars, commits, or `.env.example`.

### What the agency page says

The agency summarizes Aggarwal et al. 2023. It notes "up to 40%" visibility gains as a "best case in a test, not a typical result". It also summarizes Google Search Central: AI features rest on core ranking systems, and llms.txt, special markup, and micro-chunking are not necessary for Google Search.

### Why the tier is UNVERIFIED_RETRIEVAL

Gate #5 and Gate #6 require UNVERIFIED_RETRIEVAL plus `BUDGET_DECISION_REQUIRED`. The item is catalogued as Priority #1.

### Retry commands (verbatim from the document)

```
gh repo view drivenly/geo-toolkit --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef
gh api repos/drivenly/geo-toolkit/git/trees/HEAD?recursive=1 --jq '.tree[].path'
```

Check that the repo exists, that diskUsage is > 0 KB, then read the SPDX licence, runtime, and paid provider keys.

### Candidate fit and risk

- Overlaps: seo-pulse PARTIAL.
- Business risk: watch for agency lead-gen stubs, empty repos (0 KB grades Pass per Gate #5), or paid inference wrappers.
- The document pairs this item with URL 16 and URL 18 for a Batch 2 comparison.

### Limits

- No Phase-0 re-check was run.
- The verdict stays open in @concepts/seo-eval-retrieval-queue.md.

## Snippets

> "NOT FOUND for this specific GitHub repository. Only agency domain drivenly.io was retrieved" — Dual-Track Multi-Wiki Asset Evaluation.docx, URL 17. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Wrong-entity results rejected: Gumroad "GEO Mastery Toolkit", dewriteking.com, tryprofound.com, geo-audit.emporiosolutions.com SaaS, and Muck Rack." — same document. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Confirm repo exists and diskUsage > 0 KB; SPDX LICENSE; runtime stack; required API keys; stars and pushed_at." — NEEDS VERIFICATION, same document. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]
