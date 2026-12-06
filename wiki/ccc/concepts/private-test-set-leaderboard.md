---
title: "Private test sets on a public leaderboard — AA Intelligence Index v5"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md
  - sources/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md
  - entities/tools/tokedex.md
  - concepts/harness-as-eval-artifact.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/budget-aware-multi-agent-routing.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: what changes when a public leaderboard assumes the labs train against its tests?

Synthesised from `@sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md`.

## Narrative

Artificial Analysis rebuilt its Intelligence Index as v5 with one main defence: 60% of the weight comes from evaluations with private test sets or held-out answers. Coding, science, knowledge work, and general capability each get an equal share.

The premise is stated plainly: if the tests are public, the labs can train against them. A private test set is the smallest fix. BenchGate gives the size of the problem: five models scored 100% on a public benchmark and only 53–64% on the private version (reported in the 2026-12-05 digest).

**The unit changed too.** A run is graded as a task, not a token count. One AA-Briefcase run spent about two hours and hundreds of steps through a data room before it produced an investment-committee deck. You can price the tokens up front; turns, context reuse, and deck quality decide the comparison. The show notes make the routing point directly: cheaper tokens can make a more expensive agent run.

**Product outcome.** Artificial Analysis released Tokedex, an open-source router and gateway. The caller sets a quality floor from benchmark scores and the router picks the lowest-cost eligible model. See `@entities/tools/tokedex.md`.

**Caveats.**

- The private share is 60%, so 40% of the score still comes from tests the labs can see.
- A single index score hides a lot. The episode says so and offers per-category views and custom evals.
- The harness affects a model comparison, so a leaderboard score is model-plus-harness, not model alone. See `@concepts/model-vs-harness-performance-variance.md`.
