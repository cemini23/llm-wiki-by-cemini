---
title: "eval 2026-12-08 URL 17 — AshuaiStudio/DesignFirst-Pro (real repository, Pass on unread purpose)"
type: source
related:
  - concepts/agent-harness-tooling-2026-11.md
  - "@seo-wiki/sources/eval-2026-12-08-url-04-vantage.md"
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | AshuaiStudio/DesignFirst-Pro |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/AshuaiStudio/DesignFirst-Pro |
| License | NOASSERTION, per the GitHub API licence field read on 2026-12-08. No recognized SPDX identifier |
| Stars / commits / issues | 23 stars. Created 2026-12-07. Size 3.0 MB. Language Python |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document plus GitHub API metadata; repository contents not read) |

## Narrative

### What the evaluation recorded

The document found zero GitHub search results and no direct repository data. Web queries for "AshuaiStudio" returned only unrelated YouTube Shorts channels. It graded Pass and added a verification request.

### The correction — 2026-12-08

The repository exists and is public. The GitHub API returns:

| Field | Value |
|---|---|
| `license.spdx_id` | NOASSERTION |
| `stargazers_count` | 23 |
| `created_at` | 2026-12-07 |
| `size` | 3.0 MB |
| `language` | Python |

23 stars in one day is a real signal. 3.0 MB is a real code base. The evaluation's "no repository exists" finding is void.

### Why Pass still holds

The reason changes. Three facts block adoption:

1. **NOASSERTION licence.** The scanner found a licence file it cannot classify. Until the file is read, the default is all rights reserved. No copy, no port.
2. **The purpose is unread.** The name suggests a design-first workflow tool. The method, the entry point, and the dependency tree are unverified. `[NEEDS VERIFICATION 2026-12-08]`
3. **The Gate #3 exclusion.** The evaluation states that generic UI and design-style prompt packs are excluded from harness adoption. If the project is a design-style pack, the exclusion applies. If it is something else, the exclusion does not apply. The contents decide.

None of the three is "inaccessible". Two of the three are checks that a 15-minute read can settle.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Read `LICENSE` and classify it.
- `[NEEDS VERIFICATION 2026-12-08]` Read `README` and the entry point. Decide whether the project is a design pack, a workflow harness, or a product.
- `[OPEN QUESTION 2026-12-08]` Does 23 stars on day one indicate a launch post or a trend? Re-check in two weeks.

The shared failure mode links the corrected items: `@seo-wiki/sources/eval-2026-12-08-url-04-vantage.md` and `@seo-wiki/sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md`.
