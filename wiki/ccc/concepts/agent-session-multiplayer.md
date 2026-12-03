---
title: "Multiplayer agent sessions — public sessions, take-over, Glass"
type: concept
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md
  - entities/tools/ramp-ai-infra.md
  - concepts/agent-usage-vs-app-usage.md
  - concepts/client-as-first-order-harness-factor.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: what changes when an agent session is shared by default instead of private?

Synthesised from: @sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md and @sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md.

## Narrative

Ramp made **every Inspect session public**. Any colleague can open another engineer's session, read the full trajectory, and take it over.

Before AI, collaboration happened at code review and mostly between engineers. A shared session moves collaboration to the moment of work.

### What the harness must support

Multiplayer is a harness requirement, not a UI choice. The session state must survive several readers and at least one writer at a time. Ramp lists "multiplayer" among the reasons it built Laminar: several people interacting with the same agent, for example in one Slack channel.

The other requirements that follow: durable execution, lifecycle hooks that signal when a session awaits input or has finished, and full trace visibility.

### Glass

Glass is Ramp's company-wide AI workspace. It puts sessions, and the artefacts built from them, in front of non-engineers. Ramp pairs it with Ramplify for internal apps and Dojos as a skill repository, so a non-engineer can move from a question to a running internal tool.

### Why it matters for evaluation

A public session is a free review channel. A bad trajectory becomes visible to the whole team without a reporting step, which is the cheapest possible version of the trace-debugging loop that Clay says does not work automatically.

It also changes incentive: an engineer whose session is public writes a prompt they are willing to have read.

### The cost side

Public sessions create an audience for work that used to be invisible. That is a culture change more than a tool change, and Ramp pairs it with two other decisions: no engineering-manager role, and performance reviews on business impact rather than PR count.

### Fit here

- A cheap pattern: default the transcript to visible, and let peers read it.
- For this workspace, the analogue already exists: every artifact is a file in a public wiki. The difference is that a session is live, not published.

### Limits

- Requires low sensitivity of the data. Ramp's GTM-adjacent AI work is mostly public-ish data; most finance and security work is not.
- No measured productivity effect is reported for multiplayer alone.

## Snippets

> "Every Inspect coding session inside Ramp is public, as in that any colleague can join in someone's work and 'take it over.'" [Source: newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md]
