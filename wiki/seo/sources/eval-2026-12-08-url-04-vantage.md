---
title: "eval 2026-12-08 URL 4 — dipakjad1993/VANTAGE (real platform, Apache-2.0 with addendum, Context)"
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
| License | **Apache-2.0 with a project addendum** — `LICENSE` read at source on 2026-12-08. GitHub shows NOASSERTION because the addendum is not a stock licence text |
| Stars / commits / issues | 3 stars. Created 2026-08-19. Size 10.2 MB. Language Python. Pushed 2026-12-08 |
| Tier | **Context** — reference and method only; no brief |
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

### What the repository actually is — read at source, 2026-12-08

| Field | Finding |
|---|---|
| Stack | FastAPI 0.115 + React SPA. SQLAlchemy, Alembic, Pydantic, httpx, aiohttp, BeautifulSoup, lxml, feedparser, networkx, APScheduler, reportlab |
| Shape | 35 core plus 7 extended modules, 51 API routers, 42 report sections |
| Purpose | Entity-first off-page SEO and AI-visibility platform. Audits how search engines, LLMs, newsrooms, knowledge graphs and answer engines cite a brand |
| Licence | Apache-2.0, plus a project addendum that keeps a "real-data-only" rule in force. Permissive for reuse; the addendum is a review rule, not a copyleft term |
| Entry point | `main.py` (FastAPI), with `mcp_server.py` as a secondary surface |
| Provider surface | Paid keys are optional but pervasive: Ahrefs, Majestic, Moz, OpenAI, Anthropic, Perplexity, SerpAPI, Brave, Bing, News API, X/Twitter. Free fallbacks exist for search (`ddgs`, Bing RSS) |

### Verdict — replacement

**Tier: Context. Harness verdict: NONE. No brief staged.**

The earlier Pass was based on two premises, and both are now void: the repository is reachable, and the licence is permissive. The tier still does not reach Integrate because the project is a full-stack product, not a component. Porting it means either vendoring a React/FastAPI platform or extracting one module from a ten-megabyte tree.

What it is worth: the evidence contract. Every module reports status, confidence, provider, retrieval time, method, limits and raw evidence; a missing value is `unavailable`, never zero. That is the same honesty rule `seo-pulse` needs for a GEO collector with partial provider coverage. Read it as reference, not as a dependency. If a paid GEO budget is ever approved, this page and `@seo-wiki/sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md` are the two method references — but the stdlib Python base remains the smaller, cheaper start.

The provider keys also trigger Gate #6: any future extraction is a budget decision, not a free `Extract`.

### Open questions

- `[OPEN QUESTION 2026-12-08]` Does the real-data-only addendum survive a partial reuse of the evidence contract in `seo-pulse`? The contract is a method, so a clean-room copy is likely clean.
- `[OPEN QUESTION 2026-12-08]` Is any single module useful without the paid provider set? The free search fallback chain suggests one might be.

The shared failure mode links the corrected items in this batch: `@sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md` and `@ccc-wiki/sources/eval-2026-12-08-url-17-designfirst-pro.md`.
