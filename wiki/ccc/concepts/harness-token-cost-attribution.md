---
title: "Harness token-cost attribution — where agent cost actually goes"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-09-ainews-nano-banana-3-editability-is-all-you-need.md
  - sources/newsletter-rss-latent-space-2026-12-10-ainews-the-race-for-the-personal-superintelligen.md
  - concepts/harness-de-bloat-4x4-pattern.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/token-economics-and-prompt-caching.md
  - concepts/state-located-harness-edit-testing.md
  - sources/arxiv-assay-testing-harness-edits-2612.17171.md
updated: 2026-12-12
maturity: draft
---

## Raw Concept

Question this page answers: which parts of the harness consume agent cost, and which fixed changes recover it?

From two Latent Space AINews issues (2026-12-09 and 2026-12-10).

## Narrative

### Four measurements

| Finding | Number | Source |
|---|---|---|
| Unused tools in Claude Code | up to 31% of cost on short tasks (11,887 runs across Claude Code, Codex, Pi, Cursor) | HarnessTax |
| MiniMax Code vs Claude Code | 57.1% fewer tokens at near-equal score (57.59% vs 58.18%) | MiniMax |
| Fixed harness optimisation on a 12-turn session | 51% lower cost on Opus 5.5 | XON paper |
| Standing rule in AGENTS.md | broken 38% of runs; under 2% when restated at the task; 84% after compaction (1,138 runs) | AGENTS.md study |

All are secondary reports. `[TENTATIVE]`

### What the numbers say

1. **Tool surface is a cost centre.** A tool that is never called still consumes context and selection attention. On short tasks the cost share is largest.
2. **On-demand schemas and cache-stable prefixes are the reliable levers.** MiniMax reports both. The score barely moves; the token count falls.
3. **Rules decay with context distance.** A rule at the top of a long context is weak. A rule restated at the point of use is strong. Compaction resets the position and the violation rate rises.
4. **A cheap external judge can enforce rules.** Chaperone, a 4B tool-call judge, cut violating runs from 11/20 to 2/20.

### Design rules

- Load tool schemas on demand, not all at once.
- Keep the prefix stable for caching.
- Restate the two or three rules that matter immediately before the task.
- Measure unused-tool share before adding a tool.
- Treat post-compaction behaviour as a separate eval condition.

### Caveat

The four measurements come from different vendors and different tasks. They point in the same direction but do not compose into one budget model. Do not add the percentages.

### How to make point-of-use rules testable

ASSAY (arXiv 2612.17171, 2026-12-10) supplies the mechanical form of "restated at the point of use". An edit is a trigger plus an action. The trigger reads the executed prefix; the action adds a note, blocks a call, or rewrites an observation at that state. See `concepts/state-located-harness-edit-testing.md`.

Two consequences for this page:

- The rule-position finding is behavioural. ASSAY gives a way to test whether a specific restatement helps: replay to the divergence state, then run with and without it.
- A trigger plus a short note adds no standing context. It is cheaper than a longer preamble.

Single paper on the method. `[TENTATIVE]`

## Snippets

> "tools Claude Code never called accounted for up to 31% of its cost on short tasks" [Source: newsletter-rss-latent-space-2026-12-09-ainews-nano-banana-3-editability-is-all-you-need.md]

> "a rule in AGENTS.md was broken 38% of the time vs under 2% when restated just before the task. After compaction, violations climbed to 84%." [Source: same]

> "Fixed harness optimizations cut a 12-turn session's cost by 51% on Opus 5.5" [Source: newsletter-rss-latent-space-2026-12-10-ainews-the-race-for-the-personal-superintelligen.md]
