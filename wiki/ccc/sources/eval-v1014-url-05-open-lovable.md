---
title: "eval v10.14 URL 5 — firecrawl/open-lovable (URL-to-React clone demo)"
type: source
related:
  - sources/eval-v1014-url-14-gemini-md.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | firecrawl/open-lovable |
| Source URL | https://github.com/firecrawl/open-lovable |
| Type | GitHub repository — web application demo |
| Tier | v10.14: Pass. v10.15 Track B: Pass. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-05-open-lovable.md` |

## Narrative

### What it is

A React 18+, TypeScript, Vite, Tailwind CSS, and shadcn/ui web application. It scrapes a target URL through the Firecrawl API, generates a cloned React frontend with Claude, OpenAI, Gemini, or Groq, and previews the result inside an E2B cloud sandbox.

Metrics: about 29k stars (5.5k forks). Last commit NOT FOUND; the build commit is listed as "last year". Open issues NOT FOUND.

License: MIT for the wrapper repository. It requires Firecrawl API keys (the underlying Firecrawl server is AGPL-3.0) and E2B cloud sandbox keys.

### Revenue lens

- Revenue hypothesis: none. Cloning third-party websites into generic React prototypes creates copyright exposure. It has zero fit with the Astro SSG atlases, the genealogy vault, the collectibles pipeline, or the DFS and parlay engines.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: none. Clean bespoke architectures already supersede it across all active projects.

### Tier under the dual-track rubric

v10.14: Pass. v10.15 Track B: Pass.

Reasoning: Open Lovable is a Firecrawl demo app for URL-to-React website cloning. It mandates paid external cloud APIs (Firecrawl and E2B) and depends on an AGPL-3.0 scraping backend. It fails both the local-first gate and the zero-copyleft gate. It solves no operational or monetization gap across `Projects/Atlas101`, `Projects/atto`, `Projects/collectibles`, or `Projects/seo-pulse`.

### Implementation notes

- License and local-first gate: CLOUD_LOCK_REJECT.
- Business risk: mandatory cloud API credit burn (Firecrawl and E2B). AGPL-3.0 upstream scraper licensing if self-hosted. Copyright and trade-dress exposure when cloning live sites.
- [NEEDS VERIFICATION 2026-12-03]: exact latest commit date and open issue count. The evaluation calls this unnecessary given the Pass verdict.

### Routing

Cross-wiki routing: none (recorded in Dead Ends). Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Dead Ends

Tried: adopt Open Lovable as a prototyping or site-cloning tool.

Why it failed:

- Cloud lock. It needs Firecrawl and E2B keys for every run.
- Copyleft upstream. The Firecrawl server is AGPL-3.0.
- Legal exposure. Cloning live third-party sites raises copyright and trade-dress risk.
- No gap. Every active project already has a fit-for-purpose architecture.

Learned: a demo that needs two paid APIs and a copyleft backend is not a tool, it is a vendor funnel. Keep the recipe, not the app.
