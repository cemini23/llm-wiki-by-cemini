---
title: "The coding data market — verifier-first tasks sold to frontier labs"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md
  - sources/newsletter-rss-latent-space-2026-11-27-inside-the-ai-training-data-market-gabe-greenber.md
  - concepts/expert-data-rl-environments.md
  - concepts/benchmark-maintenance-debt.md
  - concepts/coding-agent-over-edit-necessity.md
  - sources/newsletter-rss-latent-space-2026-12-23-ainews-the-100m-market-for-your-companys-data.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

Question this page answers: what is the coding-data market that frontier labs buy from, and what makes a task sellable?

Synthesised from two Latent Space items: the AINews issue of 2026-11-28 and the G2i interview of 2026-11-27. Both are press or vendor accounts, so `[TENTATIVE]`.

## Narrative

**Size.** The AINews digest reports that several roughly one-year-old startups each make about **$100 million a year** in data contracts for frontier labs. The figure comes from an X post and is not audited. [Source: newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md]

**What a task is.** G2i's Gabe Greenberg describes the unit of sale: a senior engineer designs a task, picks the starting data, and builds a **verifier** that scores the result. The task should sit **just ahead of what the model can do today** — hard enough to teach, not so hard it teaches nothing. [Source: newsletter-rss-latent-space-2026-11-27-inside-the-ai-training-data-market-gabe-greenber.md]

**Pricing structure.** A lab can pay a premium for exclusive data, or take a discount on data a competitor can also buy. Small pilot orders can grow into larger engagements. Some labs build the operation in-house instead. [Source: same]

**Why the verifier is the product.** A task without a reliable verifier is not sellable, because the lab cannot tell a good trajectory from a bad one. This is the same point `@concepts/expert-data-rl-environments.md` makes about environments with a grader. The new detail here is that the task designer, not the model, sets the difficulty band.

**Connection to the over-edit result.** The over-edit study recommends dropping test-unneeded units from training trajectories before fine-tuning (`@concepts/coding-agent-over-edit-necessity.md`). That is a data-market requirement: a supplier who ships bloated trajectories sells lower-quality code data. Training-data quality and harness pruning meet at the same place.

**Why it matters here.** Two practical signals:

- Coding-data vendors are a real market, so "expert coding trajectories with verifiers" is a priced commodity, not a side project.
- A verifier-first task is the same shape as a good eval. Benchmark maintenance debt and data quality are the same problem seen from two sides.

**Caveat.** No prices, contract counts or revenue figures are verified. Only the $100M-scale claim appears, from one social post. Treat the market size as `[TENTATIVE]`.
