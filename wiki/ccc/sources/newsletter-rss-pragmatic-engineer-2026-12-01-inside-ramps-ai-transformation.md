---
title: "Pragmatic Engineer — Inside Ramp's AI transformation"
type: source
related:
  - entities/tools/ramp-ai-infra.md
  - concepts/agent-session-multiplayer.md
  - concepts/agent-code-review-economics.md
  - concepts/agent-completion-verification-gates.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Inside Ramp's AI Transformation |
| Publisher | The Pragmatic Engineer (Gergely Orosz) |
| Published | 2026-12-01 |
| File | `newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md` |
| URL | https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation |
| Read status | read (RSS body; the last decision is truncated) |

## Narrative

The most useful engineering account in this batch. Ramp is about 2,000 people with about 300 engineers, in a regulated sector. It built its own coding agent, router and agent runtime, and now sells some of them.

### Seven decisions

1. **Build AI infra in-house.** Ramp started AI work a year before ChatGPT, then acqui-hired Cohere.io in 2023. That deal brought in engineers with 18 months of model-integration experience and seeded the Applied AI team.
2. **Invest in quality gates before going all-in on agents.** The agents run on a pre-AI validation system: static analysis, unit tests, and a 3,500-test end-to-end suite.
3. **Embrace the new characteristics of building software.** Engineers own systems whose code they have not read. Rewrites are cheap, and also easy to over-trust.
4. **Do not mandate tool usage.** No central AI team at first; consolidation came later.
5. **Automate fixing of broken things.** CI failures are fixed on the spot, production errors raise PRs, and an on-call agent writes fixes during incidents.
6. **Make development multiplayer by default.** Every Inspect session is public and any colleague can join or take it over.
7. **Turn non-engineers into builders.** Ramplify (internal apps), Glass (AI workspace), and Dojos (skill repository).

### The numbers

- Inspect adoption reached **99% of developers**, up from 75% in August. Coding sessions rose sixfold since June, mostly from automations triggering Inspect.
- The end-to-end suite: **3,500 tests in about five minutes** with roughly 0.1% flakiness. Achieved by recording HTTP requests against a real environment and replaying them, inspired by Ruby's VCR.
- **Ramp Router cut the AI bill by 30%** through fallback, cost control and smart routing, and made AI spend observable per team and per project.
- Laminar, the managed agent harness, was built by **three engineers** starting in May.

### Laminar: why buy a harness when the harness is the product

Ramp wanted durable execution, sandboxed code execution with local filesystem access, subagents, multiplayer sessions, lifecycle hooks, internal integrations, and full observability including cost, latency, TTFT and cache-hit ratio. It gave three reasons for building:

- **Move faster** than waiting on a vendor.
- **Avoid provider lock-in** as frontier vendors ship their own managed harnesses.
- **Own the observability stack**, because off-the-shelf harnesses do not expose traces.

The advice attached is honest: forking something like Pi is easy, but a *reliable* managed agent platform is real work, and it helps to have done it before.

### Quality: the Swiss cheese model

Ramp stacks layers: static analysis, unit tests, the end-to-end suite, and then **Testo**, an autonomous testing agent. Testo reads the diff and PR description, writes its own adversarial test plan, runs it against staging, and reports screenshots and videos.

Testo's tests are **thrown away**. They would overlap existing tests or overfit, raising false positives. Testo is the first nondeterministic layer, on top of three deterministic ones.

Feature flags are the default for every shipped change, which makes staged rollout and instant disable normal.

### The review pipeline

- **Inspect** writes the PR.
- **Review Buddy** runs all deterministic checks, then does an AI review using a custom-tuned Codex instance with PR and historical app context.
- **Inspect** answers Review Buddy's comments, and the two loop.
- **Stamp Buddy** decides whether a human reviewer is needed at all, and if so, picks one by domain knowledge, contribution history and availability.

**Accountability stays with a human.** Even when Stamp Buddy approves, a human clicks deploy. After an incident, the postmortem asks which guardrail was missing, not who to blame.

Ramp is experimenting with fully human-free production pushes for guaranteed-low-risk changes. Not live at the time of writing.

### What did not work

Local agents, every team building its own harness, and tying AI spend to business outcomes. The sharpest negative result: **product releases stayed flat while AI spend rose**, even as engineers committed six times as much code.

That is the most important line in the piece. More code is not more product.

### Fit here

- Inspect, Router, Laminar and Glass are recorded at @entities/tools/ramp-ai-infra.md.
- The release-flat result is a caution for any "more agent output equals more value" assumption.

## Snippets

> "The number of product releases stayed flat while Ramp spent more on AI, even as engineers commit 6x as much code versus before." [Source: newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md]

> "Off-the-shelf agent harnesses do not expose traces, but Ramp's team wanted to have all traces in order to optimize the harness." [Source: same]

> "If Stamp Buddy decides that no human review is needed, it's still a human engineer who clicks the button that deploys a change." [Source: same]
