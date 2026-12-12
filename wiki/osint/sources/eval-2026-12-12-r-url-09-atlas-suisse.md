---
title: "eval 2026-12-12 second batch URL 9 — joemighali/atlas-suisse (UNAVAILABLE, 404)"
type: source
related:
  - sources/eval-2026-12-10-url-09-atlas-suisse.md
  - sources/eval-2026-12-12-r-url-08-poi-atlas.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | joemighali/atlas-suisse |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved as **UNAVAILABLE** by GitHub API on 2026-12-12 |
| URL | https://github.com/joemighali/atlas-suisse |
| License | NOT FOUND — the repository does not resolve |
| Stars / commits / issues | NOT FOUND |
| Tier | **UNAVAILABLE** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed (API attempt, prior page) |

## Narrative

### Verdict history

The document graded this item `UNVERIFIED_RETRIEVAL`: the direct fetch failed and no primary metadata appeared in search. The retry ran on 2026-12-12. The GitHub API returns **not-found**. The repository does not exist at that path.

### What a real 404 looks like

This is the one genuine UNAVAILABLE in either batch, and it is the reference case. The API returned a definite not-found for the exact repository name. That is a finding about the repository: there is nothing there.

A retrieval failure is different. It is a failure of the fetch path, and it says nothing about the repository. v10.16 separates the two:

- **Retrieval failure** → Retry Queue. No Dead End, no Pass, no UNAVAILABLE.
- **Confirmed 404, 410 or DNS failure** → UNAVAILABLE. This is a finding.

The first verdict was correct under the old information. The second verdict is correct under new information. Both are recorded here.

### Discrepancy with the earlier page

The 2026-12-10 page for this item records a successful resolution: MIT, 0 stars, Python, pushed 2026-12-10. Both records stand. The repository existed on 2026-12-10 and does not resolve on 2026-12-12. The likely causes are deletion, a rename, or a change to private. The wiki does not know which, and this page does not guess.

Do not recreate the earlier analysis from the slug. The code is not reachable, so nothing can be verified.

### Consequence

No product lane, no harness lane, no reference value. It cannot be re-evaluated until the owner restores it or the URL is corrected.
