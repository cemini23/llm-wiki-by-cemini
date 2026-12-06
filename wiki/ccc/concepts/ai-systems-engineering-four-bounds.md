---
title: "AI systems engineering — four bounds and the constraint toolkit"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-06-the-case-for-ai-systems-engineering.md
  - concepts/coordination-cost-invariant.md
  - concepts/budget-aware-multi-agent-routing.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: when an agent or an AI workflow fails, what class of problem is it, and what is the standard fix?

Source: @sources/newsletter-rss-latent-space-2026-12-06-the-case-for-ai-systems-engineering.md (Latent Space, 2026-12-06). A framework essay, not a benchmark. The framing is the author's; the underlying theory (Goldratt, Meadows, Little, Kingman) is established.

## Narrative

### The four bounds

The diagnostic step is to place the failure at exactly one bound. Each bound has a different toolkit, so a misdiagnosis sends you to the wrong fix.

| Bound | Test question | Fix class |
|---|---|---|
| Intelligence | Could the model do it with unlimited budget? If no, intelligence. | Better or larger model, open weights |
| Efficiency | Can it do the task, but too slowly or too expensively? | Routing to cheaper models, post-training, caching |
| Context | Does it lack the information it needs, at any budget? | RAG, knowledge graph, memory, continual learning |
| Throughput | Too little compute or infra to do all tasks in budget? | GPU capacity, rate-limit headroom, sandbox and memory limits, custom ASICs |

Reliability does not get its own bound. It folds into efficiency: add agents to raise reliability, then eval or post-train to bring the cost back down.

A practical consequence: most "the model is not good enough" complaints are context or efficiency problems. Test the intelligence bound first by asking what an unlimited budget would buy.

### The constraint discipline

Goldratt's five steps apply directly:

1. Identify the constraint.
2. Exploit it.
3. Subordinate everything else to it.
4. Elevate it.
5. Repeat, and prevent inertia once the constraint moves.

Most real constraints are policy, not hardware. Org charts, batching rules, review rituals and handoffs cap throughput. This is why the useful fix is often a process change, not a model change.

### The over-utilization trap

A bottleneck does not only show up as under-use of one resource. Flooding the system makes it worse:

- Little's Law: with throughput capped at the bottleneck, more work-in-progress raises cycle time, not output. If agents produce more PRs, prototypes and branches than review can absorb, the queue grows.
- Kingman's formula: cycle time rises non-linearly as utilization nears 100%, scaled by variance. Long-horizon agent tasks add variance.

This is the quantitative form of "implementation got cheap, coordination did not" on @concepts/coordination-cost-invariant.md. It also sets the ceiling that @concepts/budget-aware-multi-agent-routing.md works under: more agents can lower the cost per task and still raise total cost and latency.

### Leverage points

Meadows' twelve leverage points rank interventions from weakest to strongest: parameters, buffers, stock structure, delays, feedback loops, information flows, rules, self-organization, goals, paradigm, transcend paradigms.

Two matter for agent systems:

- **Information flows.** Giving the agent its own performance, build and token-efficiency logs is cheap and often self-correcting. The essay's example: a home electricity meter moved from the basement to the hallway cut use by 30% with no change to price or rules.
- **Self-organization.** Harnesses that write their own code, call themselves, research toward a goal and change goals when needed beat static workflows.

The ranking implies a priority order. Tuning parameters (temperature, reasoning effort) is low leverage. Changing what the agent can see about its own performance is higher. Changing the goal or the harness structure is higher still.

### Honest limit

The essay gives no measurements. It is a naming scheme plus a map to older theory. Use it to classify a problem and pick a toolkit, not to predict a number.

## Snippets

> "In theory if your agent isn't doing what you want, AI Engineers should be able to track it down to one of these, and use the standard toolkit of solutions to problem solve; or make new solutions." — [Source: newsletter-rss-latent-space-2026-12-06-the-case-for-ai-systems-engineering.md]
