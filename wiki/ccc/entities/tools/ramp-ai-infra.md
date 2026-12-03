---
title: "Ramp AI infrastructure — Inspect, Router, Laminar, Glass"
type: entity
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md
  - concepts/agent-code-review-economics.md
  - concepts/agent-session-multiplayer.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/agent-completion-verification-gates.md
  - entities/tools/claude-code.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

What prompted this page: two Pragmatic Engineer pieces on Ramp's in-house AI stack, ingested 2026-12-03. Ramp built its own coding agent, router, agent runtime and workspace, and now sells three of them.

Sources synthesised: @sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md, @sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md.

## Narrative

Ramp is a finance platform of about 2,000 people with about 300 engineers, in a regulated sector. It started AI work before ChatGPT and acqui-hired Cohere.io in 2023, which seeded its Applied AI team.

### The four systems

| System | Role | Public? |
|---|---|---|
| **Inspect** | Coding agent and cloud dev environment. Replaced local setup for new engineers. 99% developer adoption. | Yes, inspect.com |
| **Router** | Model router with fallback, cost control and per-route performance tracking | Yes, router.com |
| **Laminar** | Managed agent harness: durable execution, sandboxed code execution, subagents, multiplayer sessions, lifecycle hooks, full traces | Internal |
| **Glass** | Company-wide AI workspace; sessions and artefacts visible to non-engineers | Yes, ramp.com/glass |

Adjacent pieces: **Ramplify** (internal apps platform), **Dojos** (skill repository), **Testo** (autonomous testing agent), **Review Buddy** and **Stamp Buddy** (review and merge-gate agents), and **OCA** (on-call assistant).

### Router: the cost result

Router began in 2023 as a waterfall fallback so a provider outage would not stop a feature. Because Inspect made every call through it, per-request usage tracking came free. That observability then enabled cost control and smart routing.

Measured effect: **a 30% cut in Ramp's own AI bill**, plus spend visibility down to team and project. `[TENTATIVE]`

The design pattern is worth copying: route for reliability first, gain observability as a side effect, then optimise cost with the observability you now have.

### Laminar: why not buy

Ramp gave three reasons: move faster than a vendor roadmap, avoid provider lock-in as frontier vendors ship managed harnesses, and own the trace stack. Off-the-shelf harnesses do not expose full traces.

Built by three engineers starting in May. Ramp's own caution: forking something like Pi is easy; a reliable managed agent platform is not.

### Inspect: the numbers

- Adoption 99% of developers, up from 75% in August.
- Coding sessions up sixfold since June, mostly from automations.
- The CTO merges 100–300 PRs a month, a good share from Inspect automations.

### The gap between code and product

The published negative result: **product releases stayed flat while AI spend rose**, even as engineers committed six times as much code. `[TENTATIVE]`

That is the strongest caution in the batch against treating agent output volume as value.

### Fit here

- Inspect and Laminar are the closest public reference for the `/route` implementer-lane + verifier design.
- Router's reliability-first, observability-second, cost-third sequence is the useful ordering for any lane failover work.
- Do not copy wholesale: Ramp has 300 engineers and a pre-existing test suite that took years to build.

## Snippets

> "Ramp cut its own AI bill by 30% thanks to this router, smart routing, and cost controls." [Source: newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md]

> "The number of product releases stayed flat while Ramp spent more on AI, even as engineers commit 6x as much code versus before." [Source: same]
