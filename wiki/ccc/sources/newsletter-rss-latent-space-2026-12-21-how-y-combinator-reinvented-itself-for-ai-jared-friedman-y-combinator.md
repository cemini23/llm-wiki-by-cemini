---
title: "Latent Space — How Y Combinator Reinvented Itself for AI | Jared Friedman, Y Combinator (2026-12-21)"
type: source
related:
  - concepts/post-training-open-model-specialization.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Y Combinator Reinvented Itself for AI | Jared Friedman, Y Combinator |
| Author/Publisher | Latent Space (guest episode from Forward Deployed, hosted by Basil Chatha) |
| Type | Newsletter, RSS free tier (podcast summary + full transcript) |
| Published | 2026-12-21T19:58Z |
| URL | https://latent.space/p/how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md` |
| Read status | read |

**Duplicate capture.** `newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared.md` is the shorter capture (summary + episode list) of the same episode. Both raw files exist. This page uses the fuller transcript capture.

## Narrative

This is a Forward Deployed podcast episode with Jared Friedman, Y Combinator partner and Scribd cofounder, hosted by Basil Chatha. The capture has a summary and full transcript; the transcript is automatic and its names and wording may contain errors. `[Source: newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md]`

### YC as an AI-native software company

YC wrote software from the start: Paul Graham built Hacker News in 2007 and an internal Lisp tool to review applications. Garry Tan built Bookface, the private YC founder network. Later came Work at a Startup, Startup School (2018) and cofounder matching (2021). The software team grew by about one person a year to roughly a dozen people by late 2025. By the end of 2025 the entire codebase was under a million lines. Claude Code "got insanely good at software engineering" over Christmas break. YC passed 4 million lines in nine months: it wrote more code in nine months than in the first twenty years. A 2022 monorepo merge is visible as a spike in the code-size chart. `[TENTATIVE]`

### What the 4 million lines do

Since early 2025 YC built private AI-native tools for founders, centered on Bookface as the "company brain": sales, marketing, customer research, fundraising, hiring and legal paperwork. It launched a sales CRM only for YC founders, aimed at the earliest-stage companies that SaaS vendors underserve. A large share of the code automates YC's legal and financial back office, led by partner Pete Koomen (cofounder of Optimizely). Every batch brings about 250 companies that need to incorporate, issue founder stock, open bank accounts and sign investment documents. Most YC partners are coding again; Garry Tan shipped millions of lines himself. Friedman mentions Conductor, Cappy and cmux as tools in use. `[TENTATIVE]`

### Office Hours Simulator and post-training

YC began post-training open models and running its own inference. The first public result is the Office Hours Simulator, an AI avatar of a YC partner. It combines five YC companies: LemonSlice (talking face), Wafer (hosted inference for the model that decides what the avatar says), Deepgram (speech-to-text in noisy rooms), Ploy (3D loading screen) and Corgi (insurance company opening about 100 cafes to host the simulators). The simulator runs on an open GLM model. Friedman says post-training is about to take off again. Harvey spent heavily on its own legal models and then watched general-purpose models improve faster. Now open models like GLM and DeepSeek are close enough that a little post-training gives an edge for a specific task, and Claude Code or Codex can do the post-training itself.

### Writing quality, RL environments and COGS

Friedman thinks LLMs have got worse at writing because labs optimize almost entirely for coding and AI research (recursive self-improvement). Selling data and RL environments to labs remains strong: about a dozen YC companies went from zero to tens of millions of dollars a year in the last two years. Some data will be synthetic; good writing and humor still need human judgment.

Software has COGS again. Consumer agent companies such as Instinct raise to pay for inference. Decades ago serving a user cost a few percent of revenue. YC set up a GPU cluster with Together AI; it was booked almost immediately. Friedman sees bottlenecks from TSMC and ASML to grid power, transformers and political opposition. Boom Supersonic sells Superpower natural gas turbines to data centers (paid testing for its jet engine core). Starcloud puts GPUs in orbit; Friedman was a skeptic but now thinks space may soon be one of the few places to build a data center. It has launched test GPUs and addressed radiation and heat rejection.

### ARR, team shape and what agents want

Before AI, 15 to 20% of companies reached $1M in revenue within about two years. Now companies routinely go from zero to $2M ARR during the three-month batch; many did in Summer 2026. Some reach $10M ARR with four people. Early teams hire two salespeople for every engineer. Friedman says an engineer using coding agents today would have been a 100x engineer three years ago. Founders who build best with AI tools tend to be young competitive programmers or experienced engineers and managers (Peter Steinberger of OpenClaw, Boris Cherny of Claude Code). "Make something agents want": AgentMail gives agents email inboxes; AgentPhone gives them phone numbers; Supabase grew when agents needed a database they could spin up without bot blocks. Friedman thinks moats are overrated. Hard tech grew from 5-10% of a batch to over 20% in the latest batch; two companies are growing brains in a petri dish to use as computers.

## Snippets

> "Y Combinator companies now routinely go from zero to $2 million in ARR during the three-month batch. Jared Friedman doesn’t think a single company pulled that off before AI."
> [Source: newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md]

> "From the beginning of this year until now, we've blown past 4,000,000 lines of code. So we wrote way more code in the last nine months than we wrote in the first twenty years."
> [Source: newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md]

> "The simulator runs on GLM, an open model, and Jared thinks post-training is about to take off again."
> [Source: newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md]

> "Note: `newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared.md` is the shorter capture of the same episode; both raw files exist."
> [Source: newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared-friedman-y-combinator.md]
