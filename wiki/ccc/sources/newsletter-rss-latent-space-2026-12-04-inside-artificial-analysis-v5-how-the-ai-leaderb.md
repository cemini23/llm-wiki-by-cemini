---
title: "Latent Space — Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt"
type: source
related:
  - concepts/private-test-set-leaderboard.md
  - entities/tools/tokedex.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/harness-as-eval-artifact.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Latent Space — Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt |
| Author | Latent Space podcast (interview with Micah Hill-Smith and George Cameron, Artificial Analysis) |
| Type | Podcast show notes |
| File | `newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md` |
| Retrieved | 2026-12-04 |
| URL | https://latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/ |
| Size | 3,427 bytes |
| Read status | read (show notes and segment list) |

## Narrative

Artificial Analysis rebuilt its Intelligence Index as v5. The central design choice: 60% of the weight now comes from evaluations with private test sets or held-out answers. Coding, science, knowledge work, and general capability each get an equal share.

The reason is simple. Labs now train against the public tests that everyone uses to judge progress. A private test set is the smallest defence against that.

The unit of comparison also changed. An agent run is graded as a task, not a token count. In one AA-Briefcase run the agent spent about two hours and hundreds of steps through a data room before it produced a deck to grade. You can price the tokens up front. Turns, context reuse, and whether the deck is good are what make the comparison useful.

The episode states the key cost point directly: cheaper tokens can make a more expensive agent run. That fits the budget-aware routing thesis. A low price per token does not bound the cost of a task.

**New artefact: Tokedex.** Artificial Analysis launched an open-source token router and gateway. The caller sets a quality floor from benchmark scores, and the router picks the lowest-cost eligible model. See `entities/tools/tokedex.md`.

Two other points from the segment list:

- The harness matters when two models are compared.
- Custom evals on your own workload are the recommended path for a buy decision.

## Snippets

> "In Intelligence Index v5, 60% of the weight comes from evaluations with private test sets or held-out answers." [Source: newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md]

> "Why cheaper tokens can make for a more expensive agent run" [Source: same file, episode segment list]
