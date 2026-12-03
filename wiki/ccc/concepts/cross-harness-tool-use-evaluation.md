---
title: "Cross-harness tool-use evaluation — the harness is an experimental factor"
type: concept
related:
  - sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md
  - sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md
  - sources/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/clarify-before-act-evidence-aligned-close.md
  - concepts/benchmark-maintenance-debt.md
  - concepts/client-as-first-order-harness-factor.md
  - "@cybersecurity-wiki/concepts/cross-model-latent-handoff-security.md"
  - concepts/verifiable-deterministic-agent-benchmarking.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: when a benchmark reports a success rate for an agent, what is it actually measuring?

Synthesised from: @sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md, plus harness leaderboard items in @sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md.

## Narrative

Most agent scores are **model plus harness** scores reported as model scores. MultiVerse makes the harness a factor in the design, and the result is a warning.

### What the design measures

35 simulated services, 809 tools, one sandbox. Nine proprietary and three open-weight models, the same tasks, under **one bare harness** (a simple loop) and **four end-user harnesses**.

### What came out

- The strongest model–harness pair reached **70.0%** mean success; the best open-weight pair reached **52.4%**.
- **No harness was consistently best.**
- **On average, end-user harnesses performed nearly identically to the bare harness**, despite large gains and losses on particular model–harness–setting combinations.

All figures are `[TENTATIVE]` and single-source.

The third result is the one to keep. A harness vendor can show a case where it wins by 20 points and a case where it loses by 20 points, and both are true. The average is the honest summary, and the average says the harness is not a free upgrade.

A separate Hugging Face harness leaderboard reaches the same conclusion from another direction: lab-native harnesses do not necessarily top results on the lab's own models.

## What a trustworthy score needs

MultiVerse separates failures by origin: **agent, infrastructure, harness integration, user simulator, verifier**. It also excludes attempts cut short by provider quota limits.

That separation is the precondition for a trust claim. A benchmark that cannot name the failing layer cannot say whether a lane is safe, only whether it usually works.

For `/route`, this is the measurement form of the four-tier rule at @concepts/budget-aware-multi-agent-routing.md: a lane is trusted for a class of work only when the failures in that class are attributable.

## The behavioural axis

The multi-turn setting uses a **reticent user** who holds information no service stores. In **29.5% of attempts**, the agent ended without asking.

That is a separate axis from task success, and it fails quietly: the agent guesses, produces a plausible result, and the score falls for a reason nobody reads. It is the operational case for @concepts/clarify-before-act-evidence-aligned-close.md.

## Fit here

- Any comparison of two lanes must hold the harness fixed or measure the pair.
- A benchmark number without a failure-origin split is a marketing number for routing purposes.

## Snippets

> "No harness is consistently best. On average, end-user harnesses perform nearly identically to the bare harness, despite large gains and losses for particular model–harness–setting combinations." [Source: arxiv-2611.37957 p.1]
