---
title: "eval 2026-12-08 URL 4 — dipakjad1993/VANTAGE (real repository, Pass on licence)"
type: source
related:
  - sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md
  - "@ccc-wiki/sources/eval-2026-12-08-url-17-designfirst-pro.md"
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | dipakjad1993/VANTAGE |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/dipakjad1993/VANTAGE |
| License | NOASSERTION, per the GitHub API licence field read on 2026-12-08. No recognized SPDX identifier |
| Stars / commits / issues | 3 stars. Created 2026-08-19. Size 10.3 MB. Language Python. |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document plus GitHub API metadata; repository contents not read) |

## Narrative

### What the evaluation recorded

The document could not reach the repository. It compared the profile `dipakjad1993` ("Tech gadgets Gaming Marketing", 8 public repositories) and found three unrelated projects that share the name: `v-a-n-t-a-g-e/vantage` (3D projection mapping), `nilsonpmjr/Vantage` (threat intelligence), and `S1ddhaarth/quick-vantage` (a Lenovo CLI). It graded Pass. It routed the item to the CCC wiki as primary fit.

The operator's assignment files it in the SEO wiki. The page lives here.

### The correction — 2026-12-08

The repository exists and is public. The GitHub API returns:

| Field | Value |
|---|---|
| `license.spdx_id` | NOASSERTION |
| `stargazers_count` | 3 |
| `created_at` | 2026-08-19 |
| `size` | 10.3 MB |
| `language` | Python |

10.3 MB is a substantial body of code. This is not a stub. The evaluation's "inaccessible" finding is void.

### Why the tier still does not move

Two facts block adoption:

1. **NOASSERTION is not a permissive licence.** The GitHub licence scanner found a licence file it could not classify, or found no recognizable identifier. Until the file is read, the default is all rights reserved. A workspace with a zero-copyleft rule does not copy code under an unknown licence.
2. **The purpose is unread.** This page records metadata only. The method, the entry point, and the dependency tree are unverified. `[NEEDS VERIFICATION 2026-12-08]`

Pass is correct. The reason is licence and unverified purpose, not inaccessibility.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Read `LICENSE` and classify it. A custom licence with a permissive grant is different from a copyleft licence with a typo.
- `[NEEDS VERIFICATION 2026-12-08]` Read the entry point and the requirement file. Identify whether the project touches search, citation, analytics, or a different domain entirely.
- `[OPEN QUESTION 2026-12-08]` Decide whether a 3-star repository with an unread method merits a full Phase-0 at all. The cost is about 30 minutes.

The shared failure mode links the corrected items in this batch: `@sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md` and `@ccc-wiki/sources/eval-2026-12-08-url-17-designfirst-pro.md`.
