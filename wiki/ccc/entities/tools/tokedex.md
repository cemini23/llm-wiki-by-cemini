---
title: "Tokedex — quality-floor token router and gateway (Artificial Analysis)"
type: entity
related:
  - sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md
  - sources/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md
  - concepts/private-test-set-leaderboard.md
  - concepts/budget-aware-multi-agent-routing.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

What prompted this page: Artificial Analysis launched Tokedex and announced it in the Latent Space episode on Intelligence Index v5, captured 2026-12-04.

## Narrative

Tokedex is an open-source token router and gateway from Artificial Analysis. The interface is a **quality floor**: the caller names a minimum benchmark score, and the router sends the request to the lowest-cost model that clears the floor.

This is the same inversion that MeterRouter makes: a constraint comes in first, and the model choice follows. See `@concepts/budget-aware-multi-agent-routing.md`.

Two design details matter for the `/route` lane:

1. **The floor is external.** The quality numbers come from the Artificial Analysis index, not from the caller's own workload. A floor is only as good as the eval behind it, and the episode recommends custom evals on your own tasks.
2. **It is a gateway.** A gateway sees every request, so it is also the natural place for cost accounting and for a trust check. It is a new single point of failure if it is on the critical path.

**Not yet verified.** Licence, repository location, latency overhead, and failover behaviour. [NEEDS VERIFICATION 2026-12-06: licence and repo]
