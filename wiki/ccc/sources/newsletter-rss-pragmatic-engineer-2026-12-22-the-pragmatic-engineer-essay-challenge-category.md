---
title: "The Pragmatic Engineer — The Pragmatic Engineer essay challenge: category winners and essays worth reading (Part 2) (2026-12-22)"
type: source
related:
  - concepts/claude-code-software-factory.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | The Pragmatic Engineer essay challenge: category winners and essays worth reading (Part 2) |
| Author/Publisher | The Pragmatic Engineer (Gergely Orosz) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-22T15:35:03Z |
| URL | https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md` |
| Read status | read |

## Narrative

Part 2 of the fifth-birthday essay challenge. Nearly 100 essays arrived. The $10,000 prize went to Neil Kakker for "How software engineering changed: a tale of two eras." Six categories each received $2,500; Part 1 covered three, and this issue covers the other three. Across Part 1 and Part 2 the team spotlighted 82 essays from 27 countries. `[Source: newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md]` `[TENTATIVE]`

### 1. Building the software factory

Winner: Cate Huston, CTO of Twill, "Escaping the no-code platform by building a software factory." She cites Meta's own data: code changes to internal platforms and infrastructure rose 220%, changes reaching users rose 36%, major incidents rose 40%, and firefighting time rose 70% (Reuters special report). Her definition: "A guardrail is a way to prevent problems." After a bug, the discipline is no longer only a test; it is a guardrail against the whole class, because AI repeats the same mistake endlessly. About a third of Twill's output goes to guardrails. In September, fixes were more than a third of merged PRs. CI spend was higher than AI spend that month, helped by a Max subscription and running the factory during quiet periods.

Runners-up: Jasper Croome (Aarden), 12 people with 4 engineers shipping 300+ PRs/month; Swizec Teller (Plasmidsaurus), where AI writes 97% of his code and the job is review; Daniel Dallos (Dolby OptiView), two agents write two plans and engineers approve every change; Ankit Jain (Aviator); Nicole Hedley (Headstart), >90% of code AI-written since 2024 but AI still weaker than humans at code review; Adilet Gaparov (Orbito AI). Shout-outs include CI as the bottleneck at 2,000 PRs/week, non-engineers authoring Claude Code Skills at Miro, and determinism as the missing piece of AI-native development.

### 2. Organizational change from the inside

Winner: Brittany Ellich (Bluesky, formerly GitHub), "Working with clay: from GitHub to Bluesky in the year AI took over my workflow." She argues engineers should widen their skillset beyond one replaceable specialty; large teams make less sense when engineers build with AI; and being AI-pilled is exhausting (constant setup re-rolling, context switching). Runners-up: Jacob Groß (Framer), where hiring froze in 2025 because AI raised PR count, but PRs became more complex and review turnaround went up; Paulo Aragao (Mercedes-Benz); Arthur Shi (Monaco); Junaid Rahim (dbt Labs), where the founder mandated no hand-written code in new systems; Dipti Gautam (machtfit). Shout-outs include a 33-fold developer speed increase at a Japanese systems integrator (a C# to Java migration done in one month instead of nearly three years) and VistaPrint bringing 650 engineers into the "agentic era" with an eight-week bootcamp and 200+ shared skills.

### 3. Reflections from veteran engineers

Winner: Adam Tornhill (CodeScene), "Tales of an old programmer in a changing software field." He marks 40 years as a programmer; he wrote his final line of code by hand in September 2025. Agentic coding gives an average 2-3x speedup on tasks and removes traditional coordination obstacles. TDD has gone: one agentic iteration replaces many red-green-refactor cycles. He no longer reads all AI-generated code; he spends 90% or more of manual review time on high-level tests that act as human/agent abstraction boundaries. Deterministic tools (linters, code-health checks via MCP) enforce maintainability. Uncertainty decides the autonomy balance: bug fixes can lean on agents, but open research questions need a human in the loop. He reports decision fatigue and limits himself to one long-running maintenance agent plus one focus task.

Runners-up: Pavlo Honcharenko (Broadwise), a 70-person German company whose QA could not keep up after adopting Copilot agents, so it automated more QA and hired QA engineers; Tom Hombergs (Atlassian), who archived all runbooks to start again; Ryan Cogswell (DSI), a five-person team where files changed per commit grew in 2026; MEQ; Leo Guinan ("The puzzles were never the job"); Jordan Terry (Etsy).

### Common themes

2026 was about figuring out how to use AI agents; non-tech companies are more ambitious; AI is triggering career changes; writing is thinking (more documentation and PRDs/RFCs); more change than ever (more PRs, migrations, long-postponed refactors); organizational roles blur (PMs prototype, engineers mock up UI); top-down AI mandates are unexpectedly rare.

## Snippets

> "‘A guardrail is a way to prevent problems.’"
> [Source: newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md]

> "Because competent humans rarely make the same mistake twice. AI will make the same mistake endlessly."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md]

> "Sometime in September 2025, I wrote my final line of code by hand."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md]

> "AI writes 97% of Swizec’s code, a good part of the job is reviewing, and Swizec keeps building tools to have more PRs auto-reviewed and auto-merged."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-22-the-pragmatic-engineer-essay-challenge-category.md]
