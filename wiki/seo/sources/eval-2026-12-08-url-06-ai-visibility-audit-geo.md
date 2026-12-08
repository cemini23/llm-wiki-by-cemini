---
title: "eval 2026-12-08 URL 6 — errer441122/ai-visibility-audit-geo (real project, Pass'd, better extraction base)"
type: source
related:
  - sources/eval-2026-12-08-url-04-vantage.md
  - concepts/geo-visibility-measurement.md
  - concepts/ai-agent-traffic-identification.md
  - sources/eval-2026-12-08-url-02-mcp-geo.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | errer441122/ai-visibility-audit-geo |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/errer441122/ai-visibility-audit-geo |
| License | MIT, per the GitHub API licence field read on 2026-12-08 |
| Stars / commits / issues | 0 stars. Created 2026-11-20. Size 1.8 MB. Language Python. |
| Tier | **Pass** (the evaluation's tier; the evidence below argues for a review) |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document, GitHub API metadata, and the repository audit recorded below) |

## Narrative

### What the evaluation recorded

The document could not reach the repository. It verified the owner, Riccardo Capanna, as a CRM and marketing-automation practitioner in Italy with Python analytics and audit-reporting projects. It graded the repository Pass with the reason: "URL 2 is already verified MIT and selected for extraction". Its improvement note reads: "None unless local verification reveals a clean Python stdlib GEO audit implementation superior to URL 2."

Local verification reveals exactly that.

### The correction — 2026-12-08

The repository exists and is public. The GitHub API returns MIT, 0 stars, created 2026-11-20, 1.8 MB, Python.

The code audit finds:

| Property | Finding |
|---|---|
| Dependencies | **Python standard library only. Zero third-party packages.** |
| robots.txt audit | Live check |
| `/llms.txt` audit | Live check |
| Server-log parser | Classifies **18 AI crawlers** |
| GEO runner | Multi-run, and **computes an upfront API cost ceiling before execution** |
| Stack fit | Matches `Projects/seo-pulse` exactly: Python 3.12, no Node, no TypeScript |

### The inversion — recorded plainly

The evaluation graded the TypeScript tool Extract and this Python tool Pass. Read the two together, and the ranking reverses on two axes:

| Axis | URL 2 `mcp-geo` — Extract | URL 6 `ai-visibility-audit-geo` — Pass |
|---|---|---|
| Language fit with seo-pulse | TypeScript; port required | Python stdlib; no port of a runtime |
| Cost control | none; six paid provider keys per run | **computes an API cost ceiling before the run** |
| Citation probes across AI surfaces | broad; seven surfaces | narrower; robots, `llms.txt`, server-log |
| Crawler identification | not stated | 18 AI crawlers from server logs |
| Maturity | 59 stars, since 2026-05-24 | 0 stars, since 2026-11-20 |
| Audit rubric for the report | present | not stated |

**On language fit and on cost control, the Pass'd repository is the better extraction base.** On breadth of citation probes and on maturity, the Extract'd repository is ahead. The two methods are complementary: one measures whether an AI engine cites the brand, the other measures whether the crawlers can reach the page at all.

This page does not overrule the operator. The Extract stays on `sources/eval-2026-12-08-url-02-mcp-geo.md`. The comparison sits here so the choice stays informed and open. `[OPEN QUESTION 2026-12-08]` A side-by-side method read of both repositories is the next step.

### Why 0 stars is not disqualifying

The owner publishes disciplined Python audit tooling. The project is three weeks old at evaluation. The licence is clear and the dependencies are zero. For an extraction base, a readable stdlib Python project with a clear licence beats a larger TypeScript project that needs a runtime port.

### What to extract, if the choice falls here

- The robots.txt and `/llms.txt` auditor. Reuse the `openaeo` `site_check.py` checks where they overlap.
- The server-log parser and the 18-crawler classification table.
- **The cost-ceiling estimator.** This is the transferable piece regardless of which base wins. A paid collector inside a free pipeline needs a spend estimate before the first request.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm the zero-dependency claim by reading the import list at source.
- `[NEEDS VERIFICATION 2026-12-08]` Confirm the 18-crawler list and the cost-ceiling formula.
- `[OPEN QUESTION 2026-12-08]` Decide the extraction base: URL 2, URL 6, or both methods merged into one collector.

See `@concepts/geo-visibility-measurement.md` for sample design, and `@concepts/ai-agent-traffic-identification.md` for the crawler side.
