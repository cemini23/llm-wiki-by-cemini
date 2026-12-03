---
title: "eval v10.14 URL 2 — google-labs-code/design.md (DESIGN.md spec)"
type: source
related:
  - concepts/agent-skills-taxonomy.md
  - briefs/workstation-harness-queue.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | google-labs-code/design.md |
| Source URL | https://github.com/google-labs-code/design.md |
| Type | GitHub repository — format specification and CLI |
| Tier | v10.14: Context. v10.15 Track B: HARNESS_EXTRACT. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-02-design-md.md` |

## Narrative

### What it is

Design.md is a TypeScript format specification and CLI. It defines `DESIGN.md`, a persistent, structured Markdown file that describes a visual identity and design system to coding agents.

Metrics: 29,356 stars (2,375 forks; about 29.3k as of Dec 2, 2026). Updated about two weeks before the crawl; exact commit date NOT FOUND. 285 open issues.

License: Apache-2.0.

### Revenue lens

- Revenue hypothesis: None directly. A documentation convention for coding agents does not ship inside a customer-facing product and does not move MRR, conversion, or ops velocity.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a useful reference schema for documenting existing project design tokens in plain Markdown, if a future frontend overhaul occurs.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: HARNESS_EXTRACT.

v10.14 reasoning: design.md was treated as strictly a coding-agent context-file specification and CLI. That made it a CCC wiki reference under the Workstation Harness Freeze. It is Apache-2.0 licensed and widely referenced by downstream agent skills. It does not ship inside `Projects/Atlas101`, `Projects/atto`, or `Projects/game-time`, and it creates no direct revenue edge.

v10.15 override: the Track B rubric grades the artifact as HARNESS_EXTRACT. The durable part is the `DESIGN.md` schema itself, not the CLI. A design-token contract in plain Markdown is a portable harness input.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: none.
- [NEEDS VERIFICATION 2026-12-03]: exact latest commit date. The CLI subcommand surface beyond the repository summary.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

Tracked in `briefs/workstation-harness-queue.md`.

## Snippets

> "TypeScript format specification and CLI defining DESIGN.md, a persistent, structured Markdown file that describes a visual identity and design system to coding agents" [Source: eval v10.14 URL 2, retrieved 2026-12-03]
