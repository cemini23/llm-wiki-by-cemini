---
title: "eval 2026-12-08 URL 2 — AKzar1el/mcp-geo (Extract, with a per-run provider cost)"
type: source
related:
  - concepts/generative-engine-optimization.md
  - concepts/geo-visibility-measurement.md
  - sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | AKzar1el/mcp-geo (GEO tracker by DigestSEO) |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/AKzar1el/mcp-geo |
| License | MIT — confirmed by the GitHub API licence field, 2026-12-08 |
| Stars / commits / issues | 59 stars (GitHub API, 2026-12-08; the evaluation read 61 from a GitHub topics listing). Created 2026-05-24. Size 6.4 MB. Language TypeScript. Latest release v0.3.31 per the document; exact commit date NOT FOUND |
| Tier | **Extract** |
| Harness verdict | NONE — do not install the MCP server |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document, README, `.dev.vars.example`, GitHub API metadata) |

## Narrative

### What the repository ships

A TypeScript MCP server. It measures brand citations and AI visibility across seven AI search surfaces. The document names three of them: ChatGPT, Claude, and Google AI. It runs on two runtimes: local npm/MCP tools (12 local tools, 6 shared visibility and analysis tools) and a self-hosted Cloudflare Workers plus D1 deployment for scheduled refreshes. Ships `SETUP.md`, a `X-Seed-Secret` header, and `docs/ai-visibility-audit-report-prompt.md`. Free open source; an optional paid client-ready audit at EUR 99.

The gap it fills is real. `Projects/seo-pulse` collects GSC, Bing Webmaster, PSI, Cloudflare GraphQL, and IndexNow into SQLite. It has no collector for brand or URL citations inside AI answer engines.

### Phase-0 result — 2026-12-08

| Check | Result |
|---|---|
| LICENSE file | **MIT confirmed** via the GitHub API licence field |
| Dependency tree | `@modelcontextprotocol/sdk` and `zod` only. **No copyleft.** |
| Language | **TypeScript**, not Python. The extraction is a clean-room port of the method, not a vendor copy |
| Local-first | Self-hostable. A Cloudflare Workers deployment is optional |
| Plugin wrappers | `.claude-plugin/` and `.cursor-plugin/` directories are present. Strip them, as with the `openaeo` precedent |
| Parallel implementation | No conflict. seo-pulse has no AI-citation collector |

The TypeScript finding sets the extraction shape. **Do not vendor a Node runtime into `Projects/seo-pulse`.** seo-pulse is Python 3.12 plus SQLite under launchd. The no-TypeScript rule stays. Port the probe method and the audit rubric into a deterministic Python collector, and own the copy.

### THE COST FINDING — a recurring per-run spend at six providers

This is the finding the evaluation missed, and it is the one that constrains the rollup.

`.dev.vars.example` requires six provider keys:

- `OPENAI_API_KEY`
- `ANTHROPIC_API_KEY`
- `GEMINI_API_KEY`
- `PERPLEXITY_API_KEY`
- `XAI_API_KEY`
- `SERPAPI_API_KEY`

The README states: "Live scans use your provider API keys and may incur charges." An engine without a key skips.

So **every visibility refresh spends money at up to six providers.** This is a running per-refresh cost, not a one-time setup cost. No other seo-pulse collector has this property:

| Collector | Cost per run |
|---|---|
| Google Search Console | free |
| Bing Webmaster | free |
| PageSpeed Insights | free |
| Cloudflare GraphQL | free at the plan tier in use |
| IndexNow | free |
| **GEO citation probe (mcp-geo method)** | **paid, at up to six providers, every run** |

Three consequences for the queue:

1. **Budget the run, not the install.** A weekly schedule across four domains (flavororigins.com, youratto.com, guruwatcher.com, outlierweekly.com) multiplies by the number of surfaces and the number of query prompts. Cap the spend per domain per week in the collector, not in a README note.
2. **Record the ceiling before the run.** An upfront estimate is the only way to keep a paid collector honest inside a free pipeline.
3. **Read-only, human-gated.** The collector writes Markdown action tickets. It never mutates a live page.

Compare `sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md`, which computes an upfront API cost ceiling before execution. That repository solves the problem this one creates.

### The comparison the evaluation missed — and the inversion it produced

The evaluation graded URL 2 **Extract** and URL 6 **Pass**. Read the two side by side:

| Axis | URL 2 `mcp-geo` (Extract) | URL 6 `ai-visibility-audit-geo` (Pass) |
|---|---|---|
| Language | TypeScript | **Python standard library, zero third-party packages** |
| Stack fit with seo-pulse (Python 3.12) | port required | **matches exactly** |
| Cost control | none stated; six paid keys per run | **computes an upfront API cost ceiling before execution** |
| Licence | MIT | MIT |
| Additional method | seven-surface citation probes, audit rubric | robots.txt and `/llms.txt` audit; server-log parser for 18 AI crawlers |
| Stars | 59 | 0 |
| Created | 2026-05-24 | 2026-11-20 |

On language fit and on cost control, **the repository the evaluation Pass'd is the better extraction base.** On maturity and on citation-probe breadth, the Extract'd repository is ahead.

Record the inversion plainly. Do not overrule the operator's Extract. The choice between the two bases stays open, and this page records the evidence for both sides.

### What to extract

- The seven-surface citation probe taxonomy. Confirm the surface list before writing code. `[NEEDS VERIFICATION 2026-12-08]`
- The diff schema for longitudinal citation snapshots, into a `geo_citations` table.
- The checklist in `docs/ai-visibility-audit-report-prompt.md`. `[NEEDS VERIFICATION 2026-12-08]`

### What to strip

- `.claude-plugin/` and `.cursor-plugin/` wrappers.
- The EUR 99 paid audit handoff.
- The Cloudflare Workers and D1 runtime.
- All 12 MCP tool schemas. The README itself notes that the 12 local tools can consume excessive agent context, so a global install is counter-productive.

### Harness verdict NONE

Twelve domain-specific tool schemas add context overhead to unrelated engineering sessions. `@concepts/geo-visibility-measurement.md` covers why a small sample needs repeated runs before it means anything.
