---
title: "eval 2026-12-22 URL 16 — LucasFerrazSEO/topical-map-seo-geo (UNVERIFIED_RETRIEVAL, Priority #1 retry)"
type: source
related:
  - concepts/content-strategy-local.md
  - concepts/adaptive-rag-internal-linking-geo.md
  - concepts/seo-eval-retrieval-queue.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | LucasFerrazSEO/topical-map-seo-geo |
| Source type | URL — GitHub repository, evaluated in the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22). This item is a section of that batch document |
| URL | https://github.com/LucasFerrazSEO/topical-map-seo-geo |
| Licence | NOT FOUND — verify the LICENSE file directly; do not assume MIT from sibling repos |
| Stars / commits / issues | NOT FOUND / NOT FOUND / NOT FOUND |
| Tier | **UNVERIFIED_RETRIEVAL** — brief action `RETRY_LOCAL_PREFETCH` |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What was retrieved

Only the author profile `github.com/LucasFerrazSEO` was retrieved. It shows Lucas Ferraz, Belo Horizonte, Brazil, ORCID 0009-0004-1265-7226, SEO/GEO practitioner since 2007. The profile shows 56 repos on the tab header and "55 public repositories" in the bio, with EN/PT-BR/ES READMEs.

Nothing was retrieved for this repository itself: no LICENSE, tree, README, stars, or `.env.example`.

### Why the tier is UNVERIFIED_RETRIEVAL

The author record is credible. The document notes the author ships MIT zero-dependency Python CLIs on sibling repos. That makes this a Priority #1 Retry Queue item for seo-pulse and FlavorOrigins. However, this repo's licence, source tree, README, stars, and billing model are unconfirmed. Gate #5 and Gate #6 require UNVERIFIED_RETRIEVAL plus `BUDGET_DECISION_REQUIRED`.

Do not copy metadata from sibling repos (snippet-pixel-measure, serp-overlap, dados-abertos-por-nicho) or from commercial topical-map sites onto this repo.

### Retry commands (verbatim from the document)

```
gh repo view LucasFerrazSEO/topical-map-seo-geo --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef
gh api repos/LucasFerrazSEO/topical-map-seo-geo/git/trees/HEAD?recursive=1 --jq '.tree[].path'
```

### Candidate fit

- Potential topical-cluster and internal-linking gap in seo-pulse and FlavorOrigins planning. FlavorOrigins covers /spirits/, /spices/, /coffee-tea/, and Wine.
- Overlaps: flavororigins PARTIAL; seo-pulse PARTIAL.
- Business risk: sibling repo serp-overlap outputs Portuguese. Confirm EN vs. PT-BR output before integration.

### Limits

- No Phase-0 re-check was run.
- The verdict stays open in @concepts/seo-eval-retrieval-queue.md.
- Combo leads from the author profile, to verify later: snippet-pixel-measure (MIT, Python stdlib), serp-overlap (MIT, Python CLI, Portuguese output), dados-abertos-por-nicho (MIT code / CC BY 4.0 data), plus citability-lint, chunk-boundary-lint, jsonld-graph-check, faq-schema-parity-check, and ai-crawler-log-parser.

## Snippets

> "Author track record is credible (LucasFerrazSEO ships MIT zero-dependency Python CLIs on sibling repos), making this a priority Retry Queue item for seo-pulse and FlavorOrigins." — Dual-Track Multi-Wiki Asset Evaluation.docx, URL 16. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Do NOT copy metadata from sibling repos (snippet-pixel-measure, serp-overlap, dados-abertos-por-nicho) or unrelated commercial topical-map sites" — same document. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]
