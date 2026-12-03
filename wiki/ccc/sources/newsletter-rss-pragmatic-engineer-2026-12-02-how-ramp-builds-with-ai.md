---
title: "Pragmatic Engineer — How Ramp builds with AI"
type: source
related:
  - entities/tools/ramp-ai-infra.md
  - concepts/agent-code-review-economics.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/operator-model-selection.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/agent-session-multiplayer.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Ramp builds with AI |
| Guests | Rahul Sengottuvelu (CTO), Veeral Patel (founding engineer, Head of Applied AI) |
| Publisher | The Pragmatic Engineer (podcast) |
| Published | 2026-12-02 |
| File | `newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md` |
| URL | https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai |
| Read status | read (12 written takeaways plus show notes) |

## Narrative

The companion episode to the deepdive. It adds twelve concrete practices, several with numbers.

### Operations

- **The CTO merges 100–300 PRs a month**, a good chunk from Inspect automations.
- **Inspect replaced local setup.** New engineers do not install a local dev environment; they work in the cloud environment through the web UI, CLI or Slack.
- **Review Buddy and Stamp Buddy are the same agent** with different setups, run in independent sessions.

### Cost

- **Ramp buys tokens from all the big labs and several open-source providers.** For small models it runs its own inference on SGLang or vLLM, on managed GPUs and cloud GPU capacity.
- **Flex tiers of OpenAI and Anthropic are near half price at night and on weekends.** These tiers have no guaranteed time-to-first-token, and Veeral reports they match the standard tier about half the time outside peak. Ramp switches to them automatically.
- **AI spend has a long tail.** Rahul: "A small percentage of people or features or models contribute to the vast majority of the spend. And so, a small set of interventions will cut down your costs a lot." OpenAI Luna is about **50x cheaper at task level than Astra**, so hundreds of Luna users can cost less than a handful of Astra users.
- **Review thoroughness trades against cost.** It is possible to spend tens of thousands of dollars reviewing one PR by having agents debate each other.

### New abstractions beat new models, sometimes

Rahul names four primitives that gave as much of a productivity gain as a better model: chat completions, MCP, agent skills, and Jev's decision API. The last is described as a low-latency, very cheap building block that is surprisingly reliable.

For a routing wiki, that is a direct claim: **a cheap classifier can carry a step that a frontier model was doing**.

### The anti-fine-tuning position

Ramp used to fine-tune and stopped, with three reasons:

1. Repeat work: each new model version may make the fine-tune pointless.
2. Too many changes: with hundreds of features, it is hard to know what data went in.
3. Out of distribution: telling a model what mistake to avoid during fine-tuning can make it act on the "fix" instruction in unexpected ways.

Fine-tuning continues only in high-volume cases with a durable edge.

### Organisation

- **No engineering manager role, ever.** Player/coach model.
- **Performance reviews weigh business and customer impact**, not PR count.
- **Hiring looks for engineers who can push back against a model.**

### Fit here

- The flex-tier and long-tail findings are direct inputs for the routing cost page.
- The "no EM role" and "push back against the model" items are org-level, and are recorded rather than adopted.

All figures are single-source interview claims. `[TENTATIVE]`

## Snippets

> "AI tokens are practically half price at night and on weekends, due to the flex tiers of OpenAI and Anthropic." [Source: newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md]

> "A small percentage of people or features or models contribute to the vast majority of the spend. And so, a small set of interventions will cut down your costs a lot!" [Source: same]

> "OpenAI's Luna model is about 50x cheaper at a task-level than OpenAI Astra." [Source: same]
