---
title: "Latent Space — point-in-time web search as a post-training environment"
type: source
related:
  - concepts/point-in-time-web-search-rl-environment.md
  - concepts/verifiable-search-agent-environment.md
  - concepts/agent-training-data-market.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Web Time Travel Helps Post-Train Models in Forecasting |
| Publisher | Latent Space |
| Type | Newsletter (free RSS) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-08-how-web-time-travel-helps-post-train-models-in-f.md` |
| URL | https://latent.space/p/time-travel/ |
| Retrieved | 2026-12-10 (published 2026-12-08) |
| Read status | read |

## Narrative

### The mechanism

Four companies now sell historical web search to agents:

| Vendor | Product | Price |
|---|---|---|
| Parallel | Lookback | $1 per 1,000 requests |
| Perplexity | Time Machine | $5 per 1,000 requests |
| Exa | Snapshot (launched September) | not disclosed; standard search starts at $4 per 1,000 |
| Epochal | Time Portal | not disclosed |

The agent answers a time-bound question under a date cutoff. A separate grader scores the answer against what happened. The scores become a post-training signal for forecasting.

Parallel calls this the conversion of the web into a "verifiable RL environment". The date cutoff also limits reward hacking: the agent cannot search for the answer because the answer is in the future relative to its index.

### Evidence and claims

- Perplexity reports that on Polymarket questions held out from training, the model trained with Time Machine outscored the model trained with live search. The newsletter shows the chart. This is a vendor claim. `[TENTATIVE]`
- Mantic, a London startup with $29M raised, post-trained Inkling 2 Small (594B total, 17B active) with point-in-time data served from its own databases.
- Parallel also sells a Decisions API: a decision model plus web grounding. Perplexity and Exa released similar products within weeks.

### Why it matters for this wiki

The pattern is general: fix the information environment to a past date, then score the agent against a known outcome. That is the same shape as a deterministic eval environment, except the corpus is the live archived web. It makes forecasting a trainable task, not only an eval task.

### Caveats

- Archive coverage and current search signals differ between vendors. Exa returns archived page versions but still uses current search signals to find them.
- Epochal's claim of over one trillion indexed pages probably counts stored versions, not unique pages.
- All performance claims are vendor-reported.

## Snippets

> "turns the web 'into a verifiable RL environment.'" [Source: newsletter-rss-latent-space-2026-12-08-how-web-time-travel-helps-post-train-models-in-f.md]

> "being able to cut the web off at a certain time helps control that." [Source: same]
