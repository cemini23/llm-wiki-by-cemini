---
title: "Minimal single-tool harness — one bash tool, a 200-word prompt, a cost meter"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md
  - sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md
  - concepts/code-as-agent-harness.md
  - concepts/harness-de-bloat-4x4-pattern.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/harness-adapter-frozen-policy-specialization.md
  - sources/eval-gh-v1015-url-19-freehand.md
  - sources/newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md
updated: 2026-12-08
maturity: draft
---

## Raw Concept

Question this page answers: how small can a competitive agent harness be?

Synthesised from: @sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md (Freehand item) and @sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md.

## Narrative

**Freehand** (Microsoft Research) is reported as a minimal agent harness:

- a **~200-word prompt**
- **one bash tool**
- self-managed context
- a **cost meter**

With frontier models it reportedly beat Codex, Claude Code and Gemini CLI in **all 11 settings**, averaging **+5.1 points at 49% lower cost**. `[TENTATIVE]` — single-source, from a roundup of an X thread.

### The caveat is the finding

The same report adds: **first-party harnesses win again with lower-tier models.**

That bounds the claim precisely. A minimal harness with a strong model beats a large harness with the same strong model. With a weaker model, the large harness's scaffolding earns its keep.

So "minimal wins" is not a universal rule. It is a rule about the ratio of model capability to harness scaffolding.

### Corroboration from another direction

The same issue reports a Hugging Face harness leaderboard where **lab-native harnesses do not necessarily top results on the lab's own models**. A vendor's harness is not automatically the best container for the vendor's model.

Separately, the Freehand cost meter is the same discipline that Clay and Ramp both reach: a harness that cannot report its own spend cannot be tuned on cost.

### Relation to harness de-bloat

This is a stronger version of the de-bloat pattern: not fewer tools, but **one tool**. If a bash tool plus a loop beats a curated tool set at the frontier, then most tool surfaces are convenience, not capability.

### Fit here

- Argues for testing a one-tool configuration before adding a tool.
- The model-tier caveat means the test must be run at the tier actually in use.

### Limits

- 11 settings, one model tier, self-reported.
- A single bash tool moves the safety surface: more is possible, and less is bounded. That trade is not measured here.

### The source page adds three things (2026-12-06)

@sources/eval-gh-v1015-url-19-freehand.md files the repository behind the claim. Three facts change the picture.

1. **Do not run the binary.** v0.1.3 is a five-day-old alpha with no sandbox, no approval prompts, and plaintext session logs. The harness grade is HARNESS_EXTRACT, not HARNESS_PILOT.
2. **The tier split is explicit.** The authors' own ablation says lower-tier models lose accuracy without scaffolding. A minimal harness is a frontier-model configuration, not a global default.
3. **The extract is four principles, not a tool.** Prompt and schema diet, tier-aware routing, per-turn cost metering, and env-var scrubbing. The bloat delta is negative.

The 49% cost claim stays `[TENTATIVE]` until a local 6-task A/B test reproduces it.

## Snippets

> "Freehand (Microsoft Research): A minimal agent harness with a ~200-word prompt, one bash tool, self-managed context and a cost meter. It beat Codex, Claude Code and Gemini CLI in all 11 settings with frontier models, averaging +5.1 points at 49% lower cost." [Source: newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md]

> "Caveat: First-party harnesses win again with lower-tier models." [Source: same]
