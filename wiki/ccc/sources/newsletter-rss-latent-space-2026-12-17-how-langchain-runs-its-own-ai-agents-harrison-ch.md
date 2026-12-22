---
title: "Latent Space — How LangChain Runs Its Own AI Agents — Harrison Chase & Julia Schottenstein (2026-12-17)"
type: source
related:
  - concepts/agent-harness-patterns-2026-11.md
  - concepts/agent-memory-stack-comparison.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How LangChain Runs Its Own AI Agents — Harrison Chase & Julia Schottenstein |
| Author/Publisher | Latent Space |
| Type | Newsletter, RSS free tier (podcast episode notes) |
| Published | 2026-12-17T14:07Z |
| URL | https://latent.space/p/langchain-agents/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md` |
| Read status | read |

## Narrative

This capture is the episode summary for a Latent Space conversation with Harrison Chase and
Julia Schottenstein about running agents at LangChain. It has no transcript; it carries the
summary, chapter list and links. `[Source: newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md]`

### Two thought experiments

1. **Eliminate every bug in the codebase.** The agent deletes the repo. Zero bugs remain. This is
   Harrison Chase's thought experiment on goal-only delegation.
2. **Did anyone publish the draft?** A writing agent turns in a perfectly good draft. You can
   see every document it read and every tool it called, but can you tell whether anyone
   published it? The hosts say this failure is harder to catch.

### Open SWE becomes Robin

At 29:07, Harrison describes what happened to Open SWE. The team now calls it Robin. It started
out writing code. Once it could use the company's tools, the team had to decide how much of the
sales agent's job it could do too. The chapter list covers Open SWE growing into LangChain's
internal generalist, and "one agent while you're there, three specialists while you're away."
`[TENTATIVE]`

The working theory at 34:41: the answer depends on whether you are there. At the keyboard, a
generalist can receive context, change direction and catch mistakes. When you are away, each
job may need its own instructions and permissions. The episode also asks:

- Who sets the spending limit on an agent?
- How sales reps teach an agent between calls.
- When a proactive agent becomes the most annoying person in Slack.
- Which corrections belong in memory and which belong in a skill.
- How LangSmith Engine finds requests that keep going unanswered.
- What happens when a wearable remembers a conversation the user never agreed to record.

The chapter list covers Agent governance, The Series C, From tasks to goals, Learning from
feedback, Agents in meetings, The sales agent, Company context, Memory and skills, Where agents
fail, Goals and evals, Unmet requests, Workday and enterprise, Managed agents, Harness
infrastructure, Tools they use, Wearable memory and Recording and consent. Deepgram sponsors
the episode. The chapter at 00:51 mentions LangChain's $3B valuation and Raven-1.

The capture has no benchmarks or quantitative results. It reports positions and episode notes
only.

## Snippets

> "Give an agent a goal. Eliminate every bug in the codebase. It deletes the repo. Zero bugs. How did it do?"
> [Source: newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md]

> "Harrison’s working theory at 34:41 is that the answer depends on whether you’re there. When you’re at the keyboard you can give a generalist context, change direction and catch mistakes. When you’re away, you might want each job to have its own instructions and permissions."
> [Source: newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md]

> "Which corrections belong in memory and which belong in a skill?"
> [Source: newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md]

> "How Open SWE grew into Robin, LangChain’s internal generalist"
> [Source: newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md]
