---
title: "eval 2026-12-08 URL 1 — agentfirsthq/agentic-seo-skills (empty repository, Pass)"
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
| Title | agentfirsthq/agentic-seo-skills |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/agentfirsthq/agentic-seo-skills |
| License | MIT, per the GitHub API licence field read on 2026-12-08 |
| Stars / commits / issues | 1 star. Created 2026-12-08. Size 0 KB. Language Python. |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document plus GitHub API metadata) |

## Narrative

### What the evaluation recorded

The document could not reach the repository. It reported licence NOT FOUND, stars NOT FOUND, and no commit date. It searched for the name and found only other `agentfirsthq` repositories (`sendmcp`, `jobsearchos`), plus a different project: `agencia-conversion/agentic-seo-skills`. That second repository is a Claude Code plugin with DataForSEO workflows, technical SEO, SERP extraction, and content briefs, listed at 57 stars. The document graded the item Pass and added a verification request.

### The correction — 2026-12-08

The repository exists and is public. The GitHub API returns:

| Field | Value |
|---|---|
| `license.spdx_id` | MIT |
| `stargazers_count` | 1 |
| `created_at` | 2026-12-08 |
| `size` | 0 KB |
| `language` | Python |

The Pass verdict stands. The reason changes. The evaluation failed to retrieve the repository and graded it on missing data. The corrected reason is simpler and stronger: **the repository is empty**. It has no code. A 0 KB repository contains no skills, no collectors, and nothing to extract.

This distinction matters for the record. A retrieval failure is a property of the evaluator. An empty repository is a property of the source. Only the second one is a reason to grade a project Pass with confidence. The first one is a reason to retry.

Compare `agencia-conversion/agentic-seo-skills`. That project is public and has content. The evaluation already noted that third-party DataForSEO-coupled skill packs add net-additive skill sprawl outside the pruned `/route` harness. That judgement applies to the sibling project, not to this one.

### Why the tier does not move

- **No shipped-stack gap.** `Projects/seo-pulse` already runs deterministic Python 3.12 collectors over GSC, Bing, PSI, Cloudflare, and IndexNow. An empty repository beats no gap.
- **No harness value.** A skill pack that depends on a paid SERP API fails the local-first rule and adds tool-schema context for a domain task.
- **The name suggests a category, not a capability.** The useful sibling is the `agencia-conversion` plugin. Audit that project separately if the DataForSEO workflow becomes relevant.

### Watch condition

Re-check the repository after it has content. Read the commit list before the README. A created-today repository with one star can reach a real product in a week, and it can also stay empty.

See `@concepts/generative-engine-optimization.md` for the subject area.
