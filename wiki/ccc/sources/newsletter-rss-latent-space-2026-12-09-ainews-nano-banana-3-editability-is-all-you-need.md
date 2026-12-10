---
title: "Latent Space AINews — Nano Banana 3, plus harness cost and rule-decay notes"
type: source
related:
  - concepts/harness-token-cost-attribution.md
  - concepts/harness-de-bloat-4x4-pattern.md
  - concepts/model-vs-harness-performance-variance.md
  - "@image-gen-wiki/concepts/causal-multi-turn-image-editing.md"
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Nano Banana 3: Editability is All You Need |
| Publisher | Latent Space |
| Type | Newsletter (free RSS) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-09-ainews-nano-banana-3-editability-is-all-you-need.md` |
| URL | https://latent.space/p/ainews-nano-banana-3-editability-is-all-you-need/ |
| Retrieved | 2026-12-10 (published 2026-12-09) |
| Read status | read |

## Narrative

### Routing note

The title story is image generation. The full treatment belongs to `@image-gen-wiki`. This page records the CCC-context items only and does not duplicate the model analysis. Cross-link: `@image-gen-wiki/concepts/causal-multi-turn-image-editing.md`.

### Title story, in brief

Google DeepMind shipped Nano Banana 3 as an editing and precision model. Features include object isolation, 3-6 layer splits, transparent PNG, layered SVG, exact HEX colour control, named-font control, up to 14 reference images, and 1K/2K generation with 4K/8K upscaling. The API price starts at $0.034 per 1K image, the same as Nano Banana 2.1. LMArena places it #2 for multi-image edit (1498), #1 for multi-image edit with 3D (1564), #4 for single-image edit, and outside the top for text-to-image.

For image-gen implications, see the cross-wiki page. `[TENTATIVE]`

### CCC-context items in the same issue

**HarnessTax.** A study of 11,887 runs across Claude Code, Codex, Pi, and Cursor found that tools which Claude Code never called accounted for up to **31% of its cost on short tasks**. The finding is that tool surface size carries a cost even when the tools are unused.

**AGENTS.md rule decay.** Across 1,138 gpt-oss-120b runs, a rule in AGENTS.md was broken **38% of the time**. When the same rule was restated immediately before the task, the violation rate fell below **2%**. After context compaction, violations climbed to **84%**.

**Chaperone.** A 4B external tool-call judge cut violating runs from 11/20 to 2/20.

**Repo2RLEnv.** Converts Claude Code, Codex, or Pi sessions into verifiable RL tasks. A task is kept only if the original solution scores full marks offline and no-op or test-tampering runs score zero.

These are single-issue, secondary reports. `[TENTATIVE]`

### Why they matter

The rule-decay numbers are the actionable part. A standing rule in a long context is weak. A rule restated at the point of use is strong. That is a harness design rule, not a model rule.

## Snippets

> "a rule in AGENTS.md was broken 38% of the time vs under 2% when restated just before the task. After compaction, violations climbed to 84%." [Source: newsletter-rss-latent-space-2026-12-09-ainews-nano-banana-3-editability-is-all-you-need.md]

> "tools Claude Code never called accounted for up to 31% of its cost on short tasks" [Source: same]
