---
title: "eval 2026-12-08 URL 5 — crawlwise-dev/crawlwise-dev (Context, repo unverified)"
type: source
related:
  - concepts/ai-agent-traffic-identification.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | crawlwise-dev/crawlwise-dev |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/crawlwise-dev/crawlwise-dev |
| License | NOT FOUND in the evaluation. Not covered by the 2026-12-08 API correction pass |
| Stars / commits / issues | NOT FOUND / NOT FOUND / NOT FOUND |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What is verified

The web service `crawlwise.dev` is verified through three independent sources: a dev.to post by the author (`woochaq`), a SaaSHub listing, and the Awesome-llms-txt list. The service audits public pages for two things: AI crawler access, and JavaScript rendering parity.

The repository itself is not verified. The evaluation could not retrieve `crawlwise-dev/crawlwise-dev`. This item was **not** in the five-repository correction pass of 2026-12-08, so its status is unchanged. It may be an organisation profile README. `[NEEDS VERIFICATION 2026-12-08]`

### Why Context

The audit pattern is useful and small:

- Does `robots.txt` allow the AI crawlers that matter?
- Does the raw HTML contain the text, or is the text JavaScript-only?
- Does `/llms.txt` exist?

`Projects/Atlas101` ships static Astro output with Markdown twins, so the JavaScript-rendering risk is already zero there. `Projects/seo-pulse` collects Cloudflare edge crawl telemetry. A bot-header parity check is a trivial local Python job. The gap is closed.

Do not take a dependency on a small commercial crawler for checks that run locally in 100 lines.

### What to keep

Record the checklist as a Context reference for `@concepts/ai-agent-traffic-identification.md`. The `llms.txt` check overlaps the `openaeo` extraction into seo-pulse, so do not build it twice.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm with `gh repo view crawlwise-dev/crawlwise-dev` whether the repository holds an open-source CLI or only a profile README.
- `[NEEDS VERIFICATION 2026-12-08]` Confirm the licence before any code is read for extraction.
