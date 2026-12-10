---
title: "Latent Space — the state of agentic commerce, with Jan Curn of Apify"
type: source
related:
  - concepts/agent-payments-tool-marketplace.md
  - concepts/cost-aware-tool-acquisition-stopping.md
  - sources/arxiv-verifiable-task-lifecycles-dlt-agents-2612.07806.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | The State of Agentic Commerce — Jan Curn, CEO of Apify |
| Guest | Jan Curn (cofounder and CEO, Apify) |
| Publisher | Latent Space (AI Engineer CODE lightning pod) |
| Type | Newsletter (free RSS) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-08-the-state-of-agentic-commerce-jan-čurn-ceo-of-ap.md` |
| URL | https://latent.space/p/apify/ |
| Retrieved | 2026-12-10 (published 2026-12-08) |
| Read status | read (episode notes) |

## Narrative

### The marketplace

Apify runs a store of scrapers called Actors. Developers set their own price, often per result. Apify paid developers **over $2 million in October**, four times the payout of a year earlier. Curn says a scraper with 20 customers can be worth maintaining.

### The payment problem

The core question: what should an agent pay when it does not know the result size? A Luma events scraper charges per result. The agent does not know how many events exist until the scraper runs. The episode shows a live payment at 11:21.

Curn describes two payment rails:

- **x402**, an HTTP payment protocol;
- the **Machine Payments Protocol**.

An agent may need a wallet even when it already has an API key, because the key authenticates the caller but does not authorise a per-call charge.

### Operational detail

- Apify hit a **three-digit invoice number** and was capped at 1,000 invoices per day. The billing system, not demand, became the limit.
- Curn compares Apify to OpenRouter: a marketplace that routes a buyer to many suppliers behind one interface.
- He argues for tool surfaces built for agents with MCP and plain text, not only human dashboards.
- Security needs a new model when an agent, not a person, holds the credential.

### Reading

This is one practitioner's account. Numbers are self-reported. `[TENTATIVE]`

The useful design point is that per-result pricing creates a budget-uncertainty problem. An agent needs either a spending cap, a sampling call, or a prepaid balance before it can safely buy an unknown-size result.

## Snippets

> "What if the first thing your agent buys is an API call?" [Source: newsletter-rss-latent-space-2026-12-08-the-state-of-agentic-commerce-jan-čurn-ceo-of-ap.md]

> "In October alone, Apify paid developers over $2 million, four times what it paid a year earlier." [Source: same]
