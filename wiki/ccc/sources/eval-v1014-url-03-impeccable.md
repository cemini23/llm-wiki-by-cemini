---
title: "eval v10.14 URL 3 — pbakaus/impeccable (23-command design vocabulary)"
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
| Title | pbakaus/impeccable |
| Source URL | https://github.com/pbakaus/impeccable |
| Type | GitHub repository — Rust CLI plus coding-agent plugin |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-03-impeccable.md` |

## Narrative

### What it is

Impeccable has two surfaces.

1. A Rust core CLI and detector crates (`crates/agents`, `crates/browser`), with JavaScript, TypeScript, Astro, Svelte, and Vue support. It provides a 23-command frontend design vocabulary plus a 24th deprecated alias, `craft`. Commands cover `init`, `document`, `critique`, `audit`, `polish`, `bolder`, `quieter`, `harden`, and a live browser overlay.
2. A zero-LLM deterministic slop and a11y detector: `npx impeccable detect`, with 62 rules and `--sarif`, `--github`, `--json` output.

Metrics: about 121k stars (119.5k as of Nov 30, 2026; 7.3k forks). Last commit Nov 25, 2026 (commit 2fc5e14, per Repowise). Open issues NOT FOUND.

License: Apache-2.0.

### Revenue lens

- Revenue hypothesis: marginal. Deterministic HTML/CSS accessibility and anti-slop checks on Astro builds could catch minor heading-skip or form-label regressions. seo-pulse PSI/Lighthouse audits and Zod depth gates already cover SEO and content quality.
- Revenue confidence: low.
- Revenue timeline: speculative.
- Project fit: none. It is a coding-agent plugin, with minor CI overlap with FlavorOrigins and seo-pulse.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. seo-pulse already collects PageSpeed Insights and Lighthouse telemetry. FlavorOrigins enforces build-time Zod depth gates.
- Integration play: wiki-only.
- Improvement: a reference taxonomy of 62 deterministic UI and a11y anti-pattern rules, plus P0–P3 critique severity tiers.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: the primary surface is a coding-agent plugin with PostToolUse and Stop hooks, which v10.14 blocked from workstation staging under Gate #3. The Apache-2.0 `impeccable detect` Rust CLI does support Astro and runs offline without an LLM. Repowise scores the code health at 3.2–3.3/10 ("At_risk", ranked #273 of 274 repositories). Its checks do not beat a revenue-bearing gap beyond seo-pulse PSI audits and Atlas101 Zod gates.

Under v10.15 the plugin and its hooks stay blocked. The retained idea is the zero-LLM `impeccable detect` static-lint concept: 62 deterministic rules, no model call.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: low Repowise code-health score (3.2–3.3/10). Plugin skills flagged by QAI as executing shell commands and reaching the network.
- [NEEDS VERIFICATION 2026-12-03]: current open issue count. The full 62-rule list from `impeccable detect --list-rules`.

### Routing

Cross-wiki routing: CCC wiki primary. Secondary note to the SEO wiki for static a11y and heading-hierarchy detection rules. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "Repowise scores its code health at 3.2–3.3/10 ('At_risk', ranked #273 of 274 repos)" [Source: eval v10.14 URL 3, retrieved 2026-12-03]
