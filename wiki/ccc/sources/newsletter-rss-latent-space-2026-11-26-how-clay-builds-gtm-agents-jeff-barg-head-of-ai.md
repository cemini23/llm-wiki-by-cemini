---
title: "Latent Space — How Clay builds GTM agents (Jeff Barg, Head of AI)"
type: source
related:
  - concepts/harness-agnostic-agent-distribution.md
  - concepts/agent-trace-debugging-gap.md
  - concepts/agent-usage-vs-app-usage.md
  - concepts/operator-model-selection.md
  - entities/tools/agent-toolkit.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Clay Builds GTM Agents — Jeff Barg, Head of AI |
| Publisher | Latent Space (podcast + show notes) |
| Published | 2026-11-26 |
| File | `newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` |
| URL | https://latent.space/p/how_clay_builds_gtm_agents_jeff_barg_head_of_ai/ |
| Read status | read (full show notes; no transcript) |

## Narrative

A vendor interview. Clay sells go-to-market tooling, and Jeff Barg runs AI there. Treat the product claims as `[TENTATIVE]`; the engineering details are the useful part.

**The harness-agnostic bet.** Clay's target is that a user gets about the same result from Clay's own agent or from pointing Claude Code at Clay. Usage is already close to **50/50** between Clay's agent and outside harnesses, higher than Jeff expected. Clay ships a CLI and API so Claude Code and Codex can work with it directly. [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]

Three lessons pushed this design:

- Coding agents are strong at Bash and Python, so a tool-loop agent with a narrow tool set underperforms.
- The agent must see the data, not just call tools. Clay added a data layer (Audiences) that matches CRM and Gong records.
- Evals that judge tool calls miss what users actually do, such as analysing a large enterprise table.

So Clay rebuilt its agent (Sculptor) as a **coding agent on the Pi harness**, running the Clay CLI in a cloud sandbox. [Source: same]

**The model selector is a UX failure.** Customers complain when they see Clay's model selector. They cannot re-check evals for their use case on every model release. Clay is about to ship an automatic router that picks a model per task. The selector stays for power users, but the default goes to auto. Jeff's example: finding Apple's CEO and finding the CEO of an obscure local company are different jobs. [Source: same]

**Post-training threshold.** Jeff puts the inference-spend threshold for post-training to pay off at **$10 million to $100 million**. His two named mistakes: trying to beat the frontier model, and starting before inference spend makes the savings matter. [Source: same]

**Cost datum.** Clay's database has about 40 million companies. With a classifier (TypeSafe Jev) at roughly 1,500 tokens per company, scoring all 40 million against an ideal-customer profile costs about **$1,500**. Jeff puts a good enrichment budget at $1 to $10 per qualified lead and $10 to $100 per booked call. [Source: same]

**Agents still cannot debug agents.** Jeff's top wanted capability is a model that reads a long agent trace and says where the run went wrong. Current models flag the slowest step, even when the error is elsewhere. Clay would like to feed traces from bad runs back into the agent automatically; that still does not work, and Clay writes many skills by hand. [Source: same]

**Infrastructure.** Clay hand-rolled the stack: BullMQ for job queueing, Postgres and ClickHouse for product data, Snowflake for analytics. No Temporal, no LangGraph. At scale the failure was per-row agents spiking inference demand; they added throttling and pause/resume on provider rate limits, and use LangSmith to inspect runs. Fairness across tenants was harder than the mechanics. [Source: same]

**Field signals.** Clay raised $115 million at a $7.1 billion valuation in September. The Clay agent can count its YC customers in about a minute, which a year ago needed manual scraping plus Snowflake access. [Source: same]

## Snippets

> "Clay wants you to get about the same results whether you use its own agent or point Claude Code at Clay. Usage is already split close to 50/50 between Clay's agent and outside harnesses." [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]

> "What Jeff wants most is a model that can read a long agent trace and tell him where the run went wrong. Today's models tend to flag whichever step took a long time, even when the mistake was somewhere else." [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]
