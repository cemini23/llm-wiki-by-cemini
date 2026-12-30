---
title: "Agent code-review economics — merge-readiness, review depth and cost"
type: concept
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md
  - sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md
  - sources/newsletter-rss-latent-space-2026-12-01-how-gemini-4-put-google-deepmind-back-at-the-fro.md
  - sources/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md
  - concepts/agent-completion-verification-gates.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/budget-aware-multi-agent-routing.md
  - entities/tools/ramp-ai-infra.md
  - sources/newsletter-rss-latent-space-2026-12-01-how-google-deepmind-post-trains-gemini-4-melvin.md
  - sources/newsletter-rss-latent-space-2026-12-04-deep-dive-on-grok-bot-10-lauren-tan-matt-palmer.md
  - sources/newsletter-rss-latent-space-2026-12-04-inside-ode-with-anthropic-s-1-5b-ai-services-bet-eddie-siegel-hugh-wimberly.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-03-the-pulse-new-gig-offers-devs-150-250ph-to-train.md
  - concepts/skill-restate-and-blind-eval.md
  - concepts/ai-services-firm-model-is-platform.md
  - concepts/agent-training-data-market.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-08-whats-a-software-factory-anyway.md
  - sources/newsletter-rss-latent-space-2026-12-17-top-5-ai-software-development-trends-of-2026.md
  - sources/newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-23-the-pragmatic-engineer-in-2026.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

Question this page answers: how much review does an agent patch need, and what does review depth cost?

Synthesised from: @sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md, @sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md, and the merge-readiness item in @sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md.

## Narrative

### The gap between passing and mergeable

A plugin called agent-eval-loop found that **57% of passing agent fixes were not merge-ready**. Tuning the setup raised Claude Code's merge-ready rate on Vue from **23% to 49%**. `[TENTATIVE]` — vendor X post.

The DeepMind episode names the same gap in one chapter: "why a correct patch can still fail the mergeability test". A patch can compile, pass its own tests, and still not integrate.

**Rule.** A completion gate must test integrability — clean merge onto the target, tests still passing after merge, no unrelated file churn — not only behaviour.

### Review is cheap; depth is not

Ramp's pipeline:

1. **Inspect** writes the PR.
2. **Review Buddy** runs deterministic checks, then reviews with a custom-tuned Codex instance that has PR history and app context.
3. **Inspect** answers the comments. Each update can trigger more comments, so the two agents loop.
4. **Stamp Buddy** decides if a human is needed, and if so, which one.

The cost curve is steep: agent-versus-agent debate on a single PR can run to **tens of thousands of dollars**. Rahul's framing is that review thoroughness is traded against tokens spent.

So review depth is a budget decision, not a quality setting. The useful design is a cheap default, an escalation path when the change is risky, and a hard cap.

### What keeps accountability

Stamp Buddy can approve a PR with no human review. A **human still clicks deploy**, and after an incident the postmortem names the missing guardrail, not the person.

Ramp is experimenting with human-free production pushes for guaranteed-low-risk changes. That is the boundary case: it works only where "guaranteed low risk" is itself verified, not asserted.

### Quality gates that make review cheaper

The pre-AI stack does most of the work: static analysis, unit tests, and 3,500 end-to-end tests in about five minutes at ~0.1% flakiness.

A fast, low-flake suite is what makes a cheap review agent viable. Slow or flaky tests push the decision back to a human.

Testo adds the nondeterministic layer: it reads the diff, writes its own adversarial test plan, runs it against staging, reports screenshots and video — and then **throws its tests away**. The tests are for finding this PR's problems, not for expanding the suite.

### Fit here

- The 57% figure and the mergeability chapter together justify a separate merge gate.
- Use the review ladder: deterministic checks, then a cheap review pass, then escalation on risk, then a human.
- Fixed review depth for every patch is either too expensive or too shallow.

## Snippets

> "It's possible to spend tens of thousands of dollars on doing a thorough code review of a single PR, by having agents debate each other." [Source: newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md]

> "This plugin found 57% of passing agent fixes were not merge-ready." [Source: newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md]
