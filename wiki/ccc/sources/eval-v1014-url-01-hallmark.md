---
title: "eval v10.14 URL 1 — Nutlope/hallmark (anti-AI-slop design skill)"
type: source
related:
  - concepts/agent-skills-taxonomy.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Nutlope/hallmark |
| Source URL | https://github.com/Nutlope/hallmark |
| Type | GitHub repository — coding-agent design skill |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-01-hallmark.md` |

## Narrative

### What it is

Hallmark is an anti-AI-slop design skill for Claude Code, Cursor, Codex, and OpenCode. The stack is JavaScript (45 files), Python (4 files), and CSS themes. It needs Node 18+ and optional puppeteer-core with Chrome for rendered browser linting (`sloplint.mjs --render`).

Features:

- 50 material themes.
- Three-tier check gates: Floor, Reflex, Finish.
- Fresh-context subagent review.
- An edit-time Claude Code hook installer (`install-hook.mjs`).
- A catalog of 755 Wikimedia Commons photo references (`photos.json`).

Metrics: 46,986 stars (per HDATF archive). Last commit Nov 9, 2026 (commits 04977e1 / 407fa68). Open issues NOT FOUND.

License: MIT for the code. The bundled Wikimedia photo index (`photos.json`, links only) mixes CC0, public domain, CC BY, and CC BY-SA assets.

### Revenue lens

- Revenue hypothesis: None directly. A dev-time landing-page styling skill does not unlock an unserved monetization channel and does not fix a conversion bottleneck in the shipped editorial or product sites.
- Revenue confidence: low.
- Revenue timeline: speculative.
- Project fit: none. It is a workstation coding skill, with minor conceptual overlap with FlavorOrigins frontend QA.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. FlavorOrigins already ships bespoke Astro SSG editorial templates plus build-time Zod depth gates. seo-pulse tracks PageSpeed Insights and Core Web Vitals.
- Integration play: wiki-only.
- Improvement: reference pattern only, for tiered visual QA gates (non-negotiable Floor, overridable Reflex, Finish) and multi-viewport rendered linting.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: Hallmark is a coding-agent design skill with Claude Code edit-time hooks (`install-hook.mjs`). Under v10.14 it triggered the mandatory Workstation Harness Freeze and capped at Context for the CCC wiki. The 50-theme page generator does not beat any active gap in `Projects/Atlas101` or `Projects/atto`. Its third-party code-health rating is weak at 4.2/10 (per Repowise). Its Wikimedia photo catalog includes CC BY-SA entries, which FlavorOrigins' zero-copyleft asset rules prohibit.

The v10.15 override keeps the Context tier. The CC BY-SA `photos.json` warning stays prominent: do not ship this photo index into any FlavorOrigins asset path.

### Implementation notes

- License and local-first gate: EXTRACT_ONLY_COPYLEFT.
- Business risk: the code is MIT, but bundled `photos.json` references CC BY-SA images. Adopting the catalog wholesale would violate FlavorOrigins' zero-copyleft dataset and media policy.
- [NEEDS VERIFICATION 2026-12-03]: open issue count. Whether `sloplint.mjs` rules add measurable accessibility signal beyond Lighthouse / PageSpeed Insights.

### Routing

Cross-wiki routing: CCC wiki primary. Secondary note to the SEO wiki for the tiered visual and a11y QA gate taxonomy. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "License: MIT (code); bundled Wikimedia photo index (photos.json, links only) mixes CC0, public domain, CC BY, and CC BY-SA assets" [Source: eval v10.14 URL 1, retrieved 2026-12-03]
