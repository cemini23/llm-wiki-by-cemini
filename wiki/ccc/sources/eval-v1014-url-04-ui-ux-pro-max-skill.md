---
title: "eval v10.14 URL 4 — nextlevelbuilder/ui-ux-pro-max-skill (local BM25 CSV skill)"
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
| Title | nextlevelbuilder/ui-ux-pro-max-skill |
| Source URL | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| Type | GitHub repository — coding-agent skill and CLI |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-04-ui-ux-pro-max-skill.md` |

## Narrative

### What it is

A Python local BM25 search engine (`search.py`, `core.py`, `design_system.py`) over CSV knowledge bases. It pairs with a Node CLI (`ui-ux-pro-max-cli` / `uipro`) and `SKILL.md` templates for 18+ coding assistants.

CSV contents:

- 79 searchable styles, 50 active.
- 192 product palettes and reasoning profiles.
- 74 font pairings.
- 119 UX guidelines.
- 105 icons.
- 17 GSAP presets.
- 25 chart types.
- 22 technology stacks.

Metrics: 157,802 stars (16,629 forks). Updated one hour before the crawl; exact commit date NOT FOUND. 5,018 open issues.

License: MIT for the basic open-source repository. The author also markets a commercial Enterprise tier.

### Revenue lens

- Revenue hypothesis: none. A generic multi-industry UI style lookup database for coding agents does not improve revenue, conversion, or automation in the specialized vertical products.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a reference pattern for pairing a lightweight local Python BM25 search script with static CSV tables inside an agent skill.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: this is a pure coding-agent plugin and CSV lookup skill for Claude Code, Cursor, and Windsurf. v10.14 capped it at Context under Gate #3 (Workstation Harness Freeze). None of the active products (`Projects/atto`, `Projects/collectibles`, `Projects/Atlas101`, `Projects/seo-pulse`, `Projects/game-time`) require an embedded generic UI-style recommender. v10.15 does not change the tier.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: freemium upsell split between the MIT basic repository and paid Enterprise features.
- [NEEDS VERIFICATION 2026-12-03]: none recorded by the evaluation.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.
