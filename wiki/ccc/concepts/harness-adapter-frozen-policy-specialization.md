---
title: "Harness adapter — specialise the harness, freeze the policy"
type: concept
related:
  - sources/arxiv-beyond-weight-updates-evolving-agent-harnesses-2611.25380.md
  - entities/tools/harvo.md
  - concepts/continual-harness-online-self-improvement.md
  - concepts/harness-evolution-vs-test-time-scaling-baseline.md
  - concepts/curated-vs-self-generated-skills.md
  - sources/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md
  - sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md
  - sources/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md
  - sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md
  - concepts/minimal-single-tool-agent-harness.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: is a weight update the only way to specialise an agent for a domain?

Synthesised from one source: `@sources/arxiv-beyond-weight-updates-evolving-agent-harnesses-2611.25380.md` (2611.25380, Harvo).

## Narrative

The paper treats the harness as the object of optimization and keeps the policy frozen. An outer loop observes failed trajectories, reflects in natural language, edits prompts, tool schemas, skills or exemplars, and keeps variants that improve a fitness score. The optimizer is GEPA. The output is a **harness adapter**: a portable artifact loaded per vertical domain.

The analogy the authors use is LoRA. Specialisation arrives as a small composable delta, not a new checkpoint.

### Results on Codev

- SWE-bench Verified, OfficeBench and Terminal-Bench, all show the same pattern.
- Weight updates give the strongest single-path gain.
- Harness evolution recovers most of that gain at a small fraction of the compute.
- Both together are best.

### The failure it avoids

SFT specialisation moved a Qwen3.5-4B policy off its pretrained distribution. Reasoning truncation rose from 8.8% to 13.2%, and format-rescue success fell from 1.2% to 0.0%. Reasoning chains got shorter. A frozen policy cannot suffer this, because nothing moves.

### Cost shape

A harness adapter needs no GPU training. It needs trajectories and an optimizer run. That is cheap enough for a laptop, which makes it a realistic first step for `/route` lane tuning before any fine-tune.

Caveat: one independent author, 13 pages, self-reported. [TENTATIVE]

## Independent replications, 2026-11-30 to 2026-12-03

The adapter pattern now has three more reports, all newsletter-sourced and `[TENTATIVE]`.

| Adapter | Effect |
|---|---|
| Inkling-2-Mini Pi adapter (TRL AsyncGRPO + OpenEnv) | Terminal-Bench 2.1 pass@3 at one hour: 56.2 → 70.8; 38% fewer output tokens on shared solves |
| Inkling-2-Mini Pi adapter, independent runs | Working apps 3 → 5 of 8 at lower tokens per app, decode speed down; a B300 test found 60% fewer output tokens with no degradation on raw API calls |
| Inkling 2 Mini on Hermes Agent | SWE-Bench Pro pass@3: 72% → 84% with 40% fewer tokens |
| AtomicChat QLoRA (Inkling 2 Mini) | Output tokens down 38%, agent time 33 → 25 minutes |

Sources: @sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md, @sources/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md, @sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md.

**Two details that change the reading.**

1. **The token effect is separate from the score effect.** The 38% and 40% token reductions land with or without a score gain, so the cheapest adapter win is often cost, not capability.
2. **The base model's benchmark version matters more than the adapter.** Inkling 2 Mini scores 71.6% on Terminal Bench 2.1 and 5.6% on TB 4.0, attributed to RL environment coverage. Any adapter gain measured on one version is a gain on that version.

**What this means for `/route`.** A frozen-policy adapter is now the default cheap win, and it should be evaluated on cost per task before capability, because the cost effect is the more reliable one.

## Snippets

> "Weight updates give the strongest single-path gains, harness evolution recovers most of those gains at a small fraction of the compute, and combining both paths is best overall." [Source: arxiv-2611.25380-beyond-weight-updates-evolving-agent-harnesses-f.pdf p.1]

> "The specialization path does not move the weights at all." [Source: arxiv-2611.25380-beyond-weight-updates-evolving-agent-harnesses-f.pdf p.1]
