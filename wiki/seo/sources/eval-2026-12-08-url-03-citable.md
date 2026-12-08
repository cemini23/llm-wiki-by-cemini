---
title: "eval 2026-12-08 URL 3 — aijacob/citable (empty repository, Pass)"
type: source
related:
  - concepts/generative-engine-optimization.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | aijacob/citable |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/aijacob/citable |
| License | MIT, per the GitHub API licence field read on 2026-12-08 |
| Stars / commits / issues | 1 star. Created 2026-12-08. Size 0 KB. Language Python. |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document plus GitHub API metadata) |

## Narrative

### What the evaluation recorded

The document could not reach the repository. It reported no licence, no stars, no commit date, and zero corroborating search results. It graded the item Pass and asked for a local `gh repo view` check.

### The correction — 2026-12-08

The repository exists and is public. The GitHub API returns MIT, 1 star, created 2026-12-08, 0 KB, Python.

Pass remains correct. The reason changes from "unreachable" to "empty". A 0 KB repository has no code to read, no method to port, and no licence question beyond the metadata field.

### Why the tier does not move

- Nothing to extract. The name suggests a citation tool, which is the right category for seo-pulse. The contents do not exist yet.
- No maturity signal. One star, created the same day as the evaluation.
- No overlap with any shipped collector. `Projects/seo-pulse` has no AI-citation collector, so a real `citable` project could earn a second look later.

### Watch condition

Re-check after the first commit lands. Read `README` and the entry point. A citation tool written in Python fits the seo-pulse stack better than a TypeScript MCP server, so a real implementation would merit a comparison against the URL 2 Extract and the URL 6 base.

See `@concepts/generative-engine-optimization.md` for the subject area, and `@sources/eval-2026-12-08-url-02-mcp-geo.md` for the batch's Extract.
