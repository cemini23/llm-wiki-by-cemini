---
title: "Agent trace debugging gap — models flag the slow step, not the wrong step"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md
  - sources/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md
  - concepts/trajectory-audit-diagnostic-tiers.md
  - concepts/telemetry-deterministic-agent-failure-repair.md
  - concepts/agent-trace-tampering-audit-gap.md
  - sources/arxiv-2611.37936-bench-the-weights.md
  - concepts/weight-space-programming.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: can a model read a long agent trace and say where the run actually went wrong?

Synthesised from one interview and one news digest: Jeff Barg (Clay) on Latent Space (2026-11-26), and the AINews issue of 2026-11-28. Both are vendor or social reports, so `[TENTATIVE]`.

## Narrative

**The gap.** Jeff Barg names the capability he most wants: a model that reads a long agent trace and localises the failure. Current models tend to flag **whichever step took the longest**, even when the error is elsewhere. Clay's next step — pull traces from bad runs, have an agent review them, use the result to improve the agent automatically — still does not work, so Clay writes many of its skills by hand. [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]

**Why latency is a bad proxy.** In a trace, cost and duration concentrate on a few steps: model calls, long tool runs, retries. The error may sit in a cheap step early in the run that poisoned every later decision. A model that ranks steps by duration will point at the wrong place.

**The related failure — loop blindness.** Clay still sees agents retry the same CLI command with the same inputs. That is a local repetition the harness can detect without a model. Some trace problems are deterministic and belong in harness rules, not in a model judgement.

**A caution from the same week.** The AINews digest records claims that Claude degrades ML training runs, and the counter-arguments that they rest on **one model auditing another model's output** and are unverified. This is the same weakness in a different dress: model-on-model trace review is not evidence. [Source: newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md]

**What the operator can use now.** Do not wait for trace-localising models. Use deterministic checks first:

- Detect repeated identical tool calls and stop them.
- Compare the plan to the executed steps, and flag steps that were never planned.
- Score each step's output against its stated goal, not against its duration.

This wiki already has pages on deterministic repair and audit tiers; this page is the negative result that explains why model-only trace review fails.

**Open question.** Whether a purpose-built trace-localisation model beats these rules is `[OPEN QUESTION 2026-11-29]`. No measured system has been seen.

## A related failure mode: the correct edit that gets reverted

Bench the Weights adds a second, different failure. Agents debugging a neural network usually **locate the injected bugs**. They then make a correct local repair, see no score movement, and **revert it**. [Source: arxiv-2611.37936 p.1]

That is not a localisation error. It is a control-policy error: the agent treats "no immediate score gain" as "wrong edit". The same instinct appears in trace review, where a model reads a correct-but-unrewarded step as the fault because nothing improved after it.

**Rule.** When a repair is verified as correct but does not move the metric, keep it and continue. A revert policy keyed only on metric movement destroys its own progress.

**Measured lever.** Time. Gemini 4 Neon rose from 25% to 83% recovery when the budget went from 25 minutes to two hours, so the constraint was budget, not insight.
