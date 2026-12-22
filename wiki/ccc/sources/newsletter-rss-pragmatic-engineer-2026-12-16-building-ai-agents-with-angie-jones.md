---
title: "The Pragmatic Engineer — Building AI agents with Angie Jones (2026-12-16)"
type: source
related:
  - concepts/agent-harness-operational-definition.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Building AI agents with Angie Jones |
| Author/Publisher | The Pragmatic Engineer (Gergely Orosz) |
| Type | Newsletter, RSS teaser (episode summary, takeaways, timestamps) |
| Published | 2026-12-16T17:06Z |
| URL | https://newsletter.pragmaticengineer.com/p/building-ai-agents-with-angie-jones |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md` |
| Read status | read |

## Narrative

The capture is an RSS teaser for a Pragmatic Engineer podcast with Angie Jones. Jones is VP of
Developer Experience at the Agentic AI Foundation (AAIF), a Java Champion, and a maintainer of
Goose, an open-source AI agent. She formerly headed AI education at Block. The teaser carries
ten takeaways, the episode outline, timestamps and links. `[Source: newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md]`

### Key takeaways

1. **Rust maintainer without Rust.** Jones is a C++ and Java expert and never learned Rust. With
   agents, she makes complex changes to Goose's Rust codebase. She is the #5 contributor to
   Goose by lines added and deleted.
2. **Testing prediction from 2018.** Her 2018 post "The Reality of Testing in an Artificial
   World" argued AI applications need more testing than deterministic applications. It was
   written about ML systems and applies to LLMs.
3. **Goose and MCP.** Goose was the first MCP client, built with Anthropic. Block ML engineer
   Bradley Axen built an agent before tool calling, with one-off integrations. Block reached
   out to Anthropic, which was creating MCP and wanted a design partner. Block heavily
   influenced the first version of MCP.
4. **Adoption did not equal velocity.** At Block, 95% of about 3,500 engineers used AI, but
   developer velocity stayed flat. At the end of 2025 engineers used AI mostly for autocomplete.
   She and her team set the goal of making agents members of sprint teams that pick tickets
   from the board. Productivity rose once agents became more autonomous.
5. **AI maturity model.** Level 0: not using it. Level 1: autocomplete. Level 2: conversational
   usage. Level 3: delegating part of a bigger task. Level 4: delegating entire pieces of work.
   Level 5: the agent picks its own work and ships it. Gergely compares this to Steve Yegge's
   eight levels of AI adoption.
6. **Mental model of an agent.** The agent loop (the harness); the model (stateless and
   nondeterministic); system instructions; tools (CLIs and MCPs); context and memory (extra
   context plus storage that does not fit in the window).
7. **Agentic AI Foundation.** Founded by Anthropic, OpenAI and Block, AAIF has over 300 member
   companies and owns 10 projects, including MCP, OpenSandbox, AGENTS.md and Goose. Jones works
   on agentic commerce: Visa, Shopify and Stripe meet every fortnight to develop a protocol.
8. **Block layoffs.** Block laid off 40% of its staff in February 2026, the biggest AI-related
   layoff in tech to date. Jones and her team were let go and found new jobs quickly.
9. **Coding interviews.** Jones believes coding interviews will fall out of favor. Employers
   will want skilled hands-on AI users and people with a record of building and deploying
   agents.
10. **Start now.** Her advice: "Start building agents from scratch now." Engineers should be
    able to build reliable agents, reason about them and make trade-offs, not only use them.
    She suggests picking a framework (she likes Mastra) and building an agent that does anything
    except coding.

The episode also covers when to use skills versus AGENTS.md, how Goose combines unit tests
with evals, learnings from Block's security team red-teaming Goose, agent security, OWASP Top
10 and OWASP GenAI Security Project. Sponsors named in the teaser are turbopuffer, WorkOS Agent
Auth and Linear. Her book recommendation is Thinking in Systems by Donella H. Meadows.

The capture has no benchmark results.

## Snippets

> "At Block, 95% of ~3,500 engineers used AI, but developer velocity stayed flat."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md]

> "Goose was the first-ever MCP client, and Block built it with Anthropic."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md]

> "“The time is coming very soon when you’ll be expected to create agents for your company or build agentic capabilities into customer-facing applications. [An engineer should ask] what differentiates them as an engineer from the “Bob” in marketing, who’s a beast at using these agents?”"
> [Source: newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md]

> "Level 5: the agent picks its own work and ships it"
> [Source: newsletter-rss-pragmatic-engineer-2026-12-16-building-ai-agents-with-angie-jones.md]
