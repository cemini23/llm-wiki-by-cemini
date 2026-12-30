---
title: Claude Code software factory — multi-repo codegen orchestration metaphor
type: concept
tags: [concept, claude-code, orchestration, multi-repo, k67]
keywords: [software-factory, sairahul1, multi-surface, shared-skills, subagent]
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-11-16-software-engineering-after-code-becomes-cheap-wi.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-18-software-factories-and-code-reviews-with-harjot.md
  - sources/newsletter-rss-latent-space-2026-11-19-scaling-linears-gtm-to-100m-arr-cristina-cordova.md
  - entities/tools/coderabbit.md
  - concepts/subagent-orchestration.md
  - concepts/code-as-agent-harness.md
  - entities/tools/openspec.md
  - entities/patterns/scatter-gather.md
  - entities/tools/claude-code-game-studios.md
  - concepts/claude-code-personal-os-scope.md
  - sources/k67-explorax-100-repos-reference.md
  - entities/tools/purple-cli.md
  - entities/tools/solo-founder-superpowers.md
  - concepts/full-stack-ai-engineer-agent-path.md
  - concepts/harness-de-bloat-4x4-pattern.md
  - concepts/nine-stage-agent-team-production.md
  - sources/trading-posts-compilation-16-2026-05-31.md
  - concepts/agentic-pm-review-artifacts.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-24-the-pragmatic-engineer-essay-challenge-category.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-25-how-anthropic-builds-software-in-2026-with-katel.md
  - sources/newsletter-rss-latent-space-2026-11-25-the-revolution-vs-the-renaissance-thariq-shihipa.md
  - concepts/coordination-cost-invariant.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-08-whats-a-software-factory-anyway.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md
  - sources/newsletter-rss-latent-space-2026-12-30-ainews-ai-engineer-europe-the-major-themes-of-20.md
maturity: draft
created: 2026-05-26
updated: 2026-12-30
cross-wiki-source: "@osint-wiki/sources/trading-posts-compilation-38-2026-05-26.md"
---

## Relations

- `@concepts/subagent-orchestration.md` — factory = parallel subagents + shared skill library
- `@concepts/code-as-agent-harness.md` — harness layers for multi-repo fan-out
- `@entities/tools/openspec.md` — spec-driven factory leg before codegen
- `@entities/patterns/scatter-gather.md` — scatter work across repos; gather in integration agent
- `@entities/tools/claude-code-game-studios.md` — role-graph steal-from; factory adds multi-repo surface
- `@concepts/claude-code-personal-os-scope.md` — contrast: factory is **engineering** scope, not life-ops

Cross-wiki: K67 Post 24 (@sairahul1).

## Raw Concept

K67 — **software factory** metaphor: one Claude Code workspace driving multiple repos/surfaces with **shared skills** and coordinated subagents. CCC documents orchestration alignment only — **no OSINT prod port**.

## Narrative

### Factory components [TENTATIVE]

| Layer | CCC mapping |
|-------|-------------|
| Shared skills | `~/.claude/skills/` + project skills; `@concepts/skill-vetting.md` |
| Work partitioning | `@concepts/subagent-orchestration.md` Task/Agent fan-out |
| Integration | Parent session or conductor synthesis |
| Spec gate | `@entities/tools/openspec.md` before cross-repo changes |

### vs Cemini prod

CeminiSuite uses LangGraph/conductor for **trading** — factory pattern applies to **CeminiSuite + wiki repos** on laptop, not market execution paths.

### Anthropic's own factory, described (2026-11-25)

Katelyn Lesse gives a first-hand account of the factory at Anthropic
(`@sources/newsletter-rss-pragmatic-engineer-2026-11-25-how-anthropic-builds-software-in-2026-with-katel.md`).
Four components are visible:

- A code review classifier decides whether a change needs a human, how many reviews it needs, and which
  team reviews it.
- An on-call agent classifies alerts before a human is paged.
- Onboarding is "talk to Claude", against the codebase and internal systems.
- Product managers ship features to production, and the team is still organised as two-pizza teams of
  5–8 people.

The last point is the constraint this page should carry. The factory did **not** dissolve the team.
It added machine review and machine on-call on top of an unchanged team shape. Planning time did not
fall either: see `@concepts/coordination-cost-invariant.md`.

### The historical correction (2026-12-08)

Orosz's history (`@sources/newsletter-rss-pragmatic-engineer-2026-12-08-whats-a-software-factory-anyway.md`) is a useful brake on the current metaphor.

- Hitachi's first software factory cut late projects from 74% to 7% by 1974. It did this with training and standard practice, not automation. When tools arrived, the late rate rose to 13-19%.
- SDC's factory delivered nine of ten projects on time. The tenth, a police system, broke it through domain ignorance and scope creep. SDC returned to dedicated teams.
- Dex Horthy built an agent "dark factory" for months, then threw it away when the codebase became too complex to understand. His replacement is **dark loops, not a dark factory**: automate review-to-fix, keep a human in the loop.
- Lauren Tan reports 10,000 PRs per month from rigour, static analysis, verification, and formal methods, and says the phrase should be retired.

The pattern is stable across 50 years. A factory programme fails when it assumes that process plus automation replaces domain understanding. It works when it improves tools and training and keeps a feedback loop. An agent factory that removes the human review step repeats the SDC failure.

### Verdict

**REFERENCE** — vocabulary for CCC orchestration docs and `/goal` envelopes spanning multiple git roots. Do not use it to justify a fully autonomous, review-free pipeline.

## Snippets

> "Multi-repo / multi-surface codegen with shared skills — factory metaphor for CCC orchestration docs."
> — [Source: briefs/2026-05-26_k67-claude-obsidian-workflows-from-osint.md, Post 24]
