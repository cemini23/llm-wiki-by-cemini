---
title: "Harness-agnostic agent distribution — build for every harness the user brings"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md
  - concepts/agent-usage-vs-app-usage.md
  - concepts/operator-model-selection.md
  - entities/tools/openai-codex-cli.md
updated: 2026-11-29
maturity: draft
---

## Raw Concept

Question this page answers: should a product ship its own agent, or expose tools for whatever agent the user already runs?

Synthesised from one vendor interview: Jeff Barg, Head of AI at Clay, on Latent Space (2026-11-26). Vendor claim, so `[TENTATIVE]`.

## Narrative

**The doctrine.** Clay's target is parity: a user should get about the same result from Clay's own agent or from pointing Claude Code at Clay. Clay ships a CLI and an API so outside harnesses can drive it. Usage is already near a **50/50 split** between Clay's agent and outside harnesses — higher than the team expected. [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]

**Why it happened.** The push came from inside. Clay's own go-to-market team worked in Cursor and asked for a CLI. The MCP team built it. Clay's sales team does deal prep in Codex. Customers who live in the Clay UI still want an in-product agent. So the product keeps both a first-party agent and harness-agnostic access.

**The three lessons that forced a rebuild.** Clay's first agent was a tool-loop with a tuned system prompt. It worked for small actions and failed at multi-step goals. The team rebuilt it as a **coding agent on the Pi harness**, running the Clay CLI in a cloud sandbox. Three reasons:

1. Coding agents are strong at Bash and Python; a narrow tool set cannot be composed into real work.
2. The agent must see the data, not just call tools, so Clay added a data layer that joins CRM and Gong records.
3. An eval that only judges tool calls misses what users do, such as analysing a large enterprise table.

[Source: same]

**Design consequence.** The CLI/API becomes the product surface. The first-party agent becomes one client among several. This is the stronger version of the argument in `@concepts/agent-usage-vs-app-usage.md`: the product survives on data and tools, not on owning the chat window.

**What it implies for the operator.** A tool that only works inside its own agent is harder to adopt. A CLI or MCP surface that Codex, Claude Code and Grok can all drive fits the multi-lane setup better. Prefer tools with a documented headless surface.

**Caveat.** One vendor's account. The 50/50 figure is not audited. Clay has an incentive to present harness-agnostic access as a strength.
