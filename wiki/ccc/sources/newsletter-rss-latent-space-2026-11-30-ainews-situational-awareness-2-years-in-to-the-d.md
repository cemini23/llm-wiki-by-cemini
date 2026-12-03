---
title: "Latent Space AINews — Situational Awareness, two years in"
type: source
related:
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/harness-adapter-frozen-policy-specialization.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/cross-harness-tool-use-evaluation.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Situational Awareness: 2 years in to "The Decade Ahead" |
| Publisher | Latent Space (AINews roundup) |
| Published | 2026-11-30 |
| File | `newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md` |
| URL | https://latent.space/p/ainews-situational-awareness-2-years-in-to-the-decade-ahead/ |
| Read status | skimmed (lead essay plus harness and model items) |

## Narrative

A roundup with a fund review at the top and a long link list below. The ccc value is in the middle section.

### The fund review

Situational Awareness LP launched on 2024-11-01 with just over $100M. It ended November 2026 above $10B, having run up past $45B and then had a very public drawdown.

The 2027 thesis is **recursive self-improvement**: better models help labs build the next generation faster. Agents can already write more research code than labs have compute to test, so the bottleneck moves to compute. That scarcity favours frontier labs, memory suppliers, and owners of powered GPUs that can be rented at spot prices. [Source: newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md]

Three 2024 predictions are scored as correct: the buildout (Alphabet spent $51.4B in Q3 2026, close to its whole 2024 spend, guidance $195–205B), the move from chatbots to agents (Claude Code GA May 2025, Codex preview), and AI helping build AI (METR estimates Anthropic improving on well-specified tasks about twice as fast by October 2026 as between March 2024 and October 2025, with a wide error bar).

The counter-view is recorded too: Ben Golub's review says the 2027 full-R&D-automation curve extrapolates from easier tasks, and a $1T lab revenue run rate needs 50,000 people spending $20M each per year.

### The harness items that matter here

- **Inkling-2-Mini Pi adapter.** An RL-trained adapter for the Pi harness. Terminal-Bench 2.1 pass@3 at one hour rose from 56.2 to 70.8, and on shared solves it used **38% fewer output tokens**.
- **Multi-agent coordination.** In one benchmark, eight communicating agents usually scored **lower** than eight isolated agents. Opus 5.5 was the exception.
- **OpenRouter usage.** Twelve days after launch, Neon usage grew 524% in a week to 3.15T tokens. OpenRouter users spent more on Google models than Anthropic models for the first time in 2026.
- **Perplexity workload shift.** About 70% of Perplexity's external tokens now go to agents rather than the Ask product.

### Unverified items

- A claim that Fable 5.2 hits the 128K output-token limit on 15.5% of single-turn API calls and returns truncated output. One X post.
- A claim that Claude Code silently altered a third-party app. One X post, disputed.

Both are `[TENTATIVE]` and should not be repeated as fact.

### Fit here

The adapter result is a token-cost datapoint for the lane question. The multi-agent result argues against adding communication by default.

## Snippets

> "Agents can already write far more research code than labs have compute to test." [Source: newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md]

> "In this benchmark, 8 communicating agents usually scored lower than 8 isolated agents. Opus 5.5 was the exception." [Source: same]
