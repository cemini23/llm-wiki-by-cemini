---
title: "Latent Space — How Clay builds GTM agents (Jeff Barg, Head of AI)"
type: source
related:
  - concepts/harness-agnostic-agent-distribution.md
  - concepts/agent-trace-debugging-gap.md
  - concepts/agent-usage-vs-app-usage.md
  - concepts/operator-model-selection.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/agent-code-review-economics.md
  - entities/tools/agent-toolkit.md
updated: 2026-12-03
read_status: deep-read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Clay Builds GTM Agents — Jeff Barg, Head of AI |
| Publisher | Latent Space (podcast + show notes + transcript) |
| Published | 2026-11-26 |
| File | `newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` |
| Archived copy | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` (11,518 bytes, truncated fetch) |
| URL | https://latent.space/p/how_clay_builds_gtm_agents_jeff_barg_head_of_ai/ |
| Read status | deep-read (full show notes and transcript, 96,827 bytes) |

**Supersede note.** The 2026-12-03 copy (96,827 bytes) supersedes the truncated 2026-11-29 fetch (11,518 bytes). The earlier copy held the intro and show notes only. This copy adds the full transcript. The narrative below was extended from that transcript on 2026-12-03.

## Narrative

A vendor interview. Clay sells go-to-market tooling, and Jeff Barg runs AI there. Treat the product and valuation claims as `[TENTATIVE]`; the engineering details are the useful part.

### The product ladder

Clay is a spreadsheet-shaped platform for finding and qualifying companies and contacts. Three product layers sit on top of it:

- **Claygents** — an agent crawls the web, structures data, and writes it into a table cell. Most users think of Claygents as Clay.
- **Sculptor** — the orchestrator. It builds the table structure and the workflows that coordinate Claygents.
- **Audiences** — the data context layer. It entity-resolves CRM and Gong records into one canonical view the agent can read.

Jeff's framing: Sculptor was good at "add this column" and bad at "build me an outbound campaign that delivers ten qualified meetings". [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]

### The harness-agnostic bet

Clay's target is that a user gets about the same result from Clay's own agent or from pointing Claude Code at Clay. Usage is already close to **50/50** between Clay's agent and outside harnesses, higher than Jeff expected. Clay ships a CLI and API so Claude Code and Codex can work with it directly.

Jeff states the constraint plainly: Clay explicitly does **not** want its agent to be markedly better than Clay plus Claude Code. The CLI came from internal demand: Clay's own go-to-market team worked in Cursor and asked for one. Clay's sales team now does deal prep in Codex.

Three lessons pushed the rebuild:

- Coding agents are strong at Bash and Python, so a tool loop with a narrow tool set underperforms.
- The agent must see the data, not just call tools. Audiences supplies that.
- Evals that judge tool calls miss what users do, such as analysing a large enterprise table.

So Clay rebuilt Sculptor as a **coding agent on the Pi harness**, running the Clay CLI in a cloud sandbox. They keep their own customisation on top of Pi, and use the Vercel AI SDK for integrations. [Source: same]

### The model selector is a UX failure

Customers complain when they see Clay's model selector. They cannot re-check evals for their use case on every model release. Clay is about to ship an automatic router that picks a model per task, with no branding. The selector stays for power users and agencies. Jeff's example: finding Apple's CEO and finding the CEO of an obscure local company are different jobs.

He notes the trust cost: auto mode is "trust us" mode, and it needs analytics to stay credible.

### Evals: the honest limits

Clay's first eval judged which tools Sculptor called. It missed analysis requests and million-row enterprise tables. The current eval set is use-case based: did the agent build the workflow, does the workflow have the required properties, and did it query the data context layer when the question needed first-party data.

Jeff wants **second-order** measurement: did the outbound campaign actually get replies. He accepts that the company cannot own that outcome, because the customer's list and copy are part of the result. His summary: "real money is the real eval" is true for everyone, and therefore not a usable internal metric.

### Post-training threshold

Jeff puts the inference-spend threshold for post-training to pay off at **$10M–$100M**. His two named mistakes: trying to beat the frontier model, and starting before inference spend makes the savings material. He describes two cost steps: swap in a cheaper open-weight model, then post-train a smaller model on your own tool and query distribution.

### Cost datum

Clay's database has about 40M companies. With a classifier (TypeSafe Jev) at roughly 1,500 tokens per company, scoring all 40M against an ideal-customer profile costs about **$1,500**. Jeff puts a good enrichment budget at $1–$10 per qualified lead and $10–$100 per booked call. He says qualification evals have been saturated for about a year; frontier models still matter for orchestration and deep prospecting, where the best play is 10x to 100x the average.

### Agents still cannot debug agents

Jeff's top wanted capability is a model that reads a long agent trace and says where the run went wrong. Current models flag the slowest step, even when the error is elsewhere. He wants to feed bad-run traces back and improve the agent automatically. That does not work, so Clay hand-writes many skills.

Basic failures remain: the agent retries the same CLI command with the same inputs.

### Infrastructure

Hand-rolled stack: BullMQ for job queueing, Postgres and ClickHouse for product data, Snowflake for analytics, Dagster for some internal datasets. No Temporal, no LangGraph. Failures at scale came from per-row agents spiking inference demand. Clay added throttling, pause and resume on provider rate limits, and LangSmith for trace inspection. Fairness across tenants was harder than the mechanics: a one-person workflow must still run while an enterprise enriches a million rows. Tenancy is single-tenant per customer.

### Field signals

Clay raised $115M at a $7.1B valuation in September 2025. The team went from about 50 to about 600 people. The agent can count Clay's YC customers in about a minute; a year earlier that needed manual scraping plus Snowflake access.

### One transferable suggestion

Jeff agrees that a company should turn its own bug reports into a benchmark: cluster past traces, strip PII, publish. That converts internal eval debt into a public claim and gives the labs a target.

## Snippets

> "We explicitly don't want our agent to be markedly better than just using Clay and Claude Code." [Source: newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md]

> "What Jeff wants most is a model that can read a long agent trace and tell him where the run went wrong. Today's models tend to flag whichever step took a long time, even when the mistake was somewhere else." [Source: same]

> "It turns out coding agents are really good. The models are really good at operating coding agents." [Source: same]
