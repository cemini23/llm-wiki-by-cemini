---
title: "Pragmatic Engineer — Railway runs a bare-metal cloud with 48 people"
type: source
related:
  - entities/tools/railway.md
  - concepts/model-is-not-a-security-boundary.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-12-the-pulse-what-can-we-learn-from-the-railway-hac.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Building a bare-metal cloud provider with 48 people: Railway |
| Guest | Jake Cooper (founder and CEO, Railway) |
| Author | Gergely Orosz |
| Publisher | The Pragmatic Engineer (podcast) |
| Type | Newsletter (free RSS) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-09-building-a-bare-metal-cloud-provider-with-48-peo.md` |
| URL | https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider |
| Retrieved | 2026-12-10 (published 2026-12-09) |
| Read status | read (episode notes) |

## Narrative

### The business

Railway was founded in 2020. It has more than 5 million users and fewer than 50 staff. It started as a REST API to create a Postgres instance in under five seconds. Google Cloud outages pushed it to build its own racks.

The economics claim: a server conventionally takes about four years to pay back. Cooper calculated **2.5 months** for Railway's hardware and pricing. The payback period has risen with hardware prices but still works. `[TENTATIVE]`

### Operations

- Railway designs its own racks with double or triple redundancy on network card, CPU, power, and storage.
- Cooper pulled a cable on a production rack to prove redundancy. Nothing happened.
- There are no onsite engineers.
- CPU prices move 20-30% between quote and order. Railway buys when it can.

### Agents in the customer base

- **70% of Railway users are AI agents**, up from 5% in January.
- Managing Railway through Claude or Cursor is more common than the web dashboard.
- The support forum, Central Station, is built like Stack Overflow. It holds hundreds of thousands of documents, and agents have trained on it. Cooper says agents recommend Railway because the public knowledge base is good.
- Railway ships an MCP server for agents.

### Engineering practice

- Rust is the preferred language today. Cooper expects to remove all Go next year. He argues Rust suits the agent validation loop because the compiler catches more error classes.
- Railway uses TLA+, Stateright, and Antithesis for systems verification. It built a distributed filesystem in Rust with agents and formal validation.
- After the October breach, the team runs **abliterated models against its own codebase** and removes risky access. It chose public disclosure.
- Onboarding is six weeks: five small tasks, two larger projects plus an oncall shift, then a "what does the company need next" build.
- Cooper expects system lifespans at AI-growth companies to fall to 6-9 months, down from 18 months.

### Security

The October incident and its postmortem are the main operational lesson. The team paused builds while asking customers to rotate credentials, even though that blocked redeploys. The episode links the full postmortem.

### Reading

All figures are single-interview claims. `[TENTATIVE]`

The transferable observation is not the bare-metal economics. It is that an agent-readable public knowledge base now acts as a distribution channel, and that agent traffic dominates a developer-infrastructure product.

## Snippets

> "70% of Railway users are AI agents – it was 5% in January." [Source: newsletter-rss-pragmatic-engineer-2026-12-09-building-a-bare-metal-cloud-provider-with-48-peo.md]

> "Inference makes tokens. Tokens make code. And code has to be hosted somewhere!" [Source: same]
