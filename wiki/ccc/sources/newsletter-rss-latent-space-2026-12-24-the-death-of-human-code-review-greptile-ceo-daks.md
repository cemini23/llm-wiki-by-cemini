---
title: "Latent Space — The Death of Human Code Review? — Greptile CEO Daksh Gupta (2026-12-24)"
type: source
related:
  - concepts/agent-code-review-economics.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | The Death of Human Code Review? — Greptile CEO Daksh Gupta |
| Author/Publisher | Latent Space |
| Type | Newsletter, RSS free tier (episode landing page; full conversation is in the linked video) |
| Published | 2026-12-24T19:22:22Z |
| URL | https://latent.space/p/greptile/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md` |
| Read status | read |

## Narrative

This capture is the episode intro and chapter list, not a full transcript. It states the framing and a few facts; the detailed discussion is in the linked YouTube episode.

Greptile's customers gave the bot permission to merge pull requests before Greptile did. The interview is with Daksh Gupta, cofounder and CEO of Greptile. The host asks which changes he would let through today; his answer depends on whether the diff touches billing. `[Source: newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md]` `[TENTATIVE]`

### Origin of the review bot

In summer 2024 a developer at a London medtech company used Greptile's API to review PRs. By the end of the year, review bots made up most of the API usage. Customers then wired the reviewer back into their coding agents: Greptile flags a bug, the agent pushes a fix, Greptile checks again. Greptile shipped that loop as Grep Loop.

### Scoring a reviewer

A human can ignore a nitpick; an agent may dutifully rewrite working code. That changes what a good reviewer is. The episode lists three measures: precision (how many suggestions were worth acting on), recall (if reasoning is turned down to cut an $8 review to 50 cents, which bugs slip through), and independence (will a second agent catch the first one's mistake).

Since recording, Greptile released v6. On its own Validation Bench, Greptile reports that the $1 Base review caught 69.8% of severe and critical bugs. The page also links Greptile's $50M Series B and related pieces, "How to Build a Code Review Agent" and "How to Kill the Code Review."

### Chapter map

Chapters cover Greptile v6 and Validation Bench; validating code; independent review; precision and cost; what counts as a bug; the first prototype and the customer pivot; benchmarking; the agent rewrite; codebase context; a semantic cache; tools for agents; build versus buy; measuring quality; competing with labs; buying inference; pricing and auto-merge; author intent; the Series B; scaling engineering; teams of agents; Grep Loop; software factories; security checks; and beyond coding.

## Snippets

> "Greptile’s customers gave the bot permission to merge pull requests before Greptile did."
> [Source: newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md]

> "On its own Validation Bench, Greptile reports that the $1 Base review caught 69.8% of severe and critical bugs."
> [Source: newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md]

> "A human can roll their eyes at a nitpick and move on. An agent might dutifully rewrite working code."
> [Source: newsletter-rss-latent-space-2026-12-24-the-death-of-human-code-review-greptile-ceo-daks.md]
