---
title: On the science of autonomous research and discovery — MARS scaling (2026-12-12)
type: source
tags: [source, arxiv, multiagent, autoresearch, scaling, ccc-primary]
keywords: [mars, nk-landscape, idea-diversity, diversity-collapse, compute-efficiency]
related:
  - "@game-dev-wiki/concepts/agent-harness-castle-project.md"
read_status: read
source_type: arxiv-paper
source_url: https://arxiv.org/abs/2612.15488
maturity: draft
updated: 2026-12-12
---

## Raw Concept

**arXiv:2612.15488** — A framework to evaluate Multiagent Autonomous Research Systems (MARS), where one agent or a team of agents hill-climbs code optimisation tasks. Tianze Jiang, Dayal Kalra, Dhruva Karkada, Ethan Lake, Noam Levi, Boris Shigida, Sanae Lotfi and Andrey Gromov. Meta Superintelligence Labs and Princeton University. Submitted 9 December 2026. Category cs.AI. First paper in a series.

Location: `research to be indexed/game-dev/arxiv-2612.15488-on-the-science-of-autonomous-research-and-discov.pdf`.

**Home wiki: CCC.** The paper is multiagent orchestration and research-automation measurement. It has no game-development content. This page inventories the source and records one harness-design lesson for @concepts/agent-harness-castle-project.md.

## Narrative

### The decomposition [CONFIRMED]

The framework splits MARS performance into three measurable quantities:

1. **Continual learning** — does the system improve over time?
2. **Idea diversity** — does it keep producing distinct ideas?
3. **Multiagent speedup** — does a team beat a single agent per unit of compute and time?

The study uses a synthetic physics-style model (NK landscape) and real optimisation tasks: bin packing, circle packing, network pruning on DINOv3, matrix multiplication and protein design. Frontier LLMs run in a simple harness loop.

### Findings [TENTATIVE]

Single paper; no independent replication.

| Finding | Detail |
|---------|--------|
| Continual learning saturates | Growth is monotone up to a scale, then saturates and switches to extremal-value behaviour driven by novel ideas |
| Diversity collapses | Core diversity metrics cluster ideas into families and measure the collapse |
| Speedup has a power law | Compute efficiency and acceleration scale as a power law with agent count |
| One tuned agent wins on compute | A tuned single agent is almost always more compute-efficient than a multiagent team |
| Communication costs | The price of parallel speedup depends on the communication pattern, the agent strategy and the task |

### Why game-dev keeps a copy [TENTATIVE]

The castle harness uses a plan → swarm → verify loop. This paper is a caution against assuming that the swarm is the efficient part. The transferable rule: measure cost per verified output for the team against one tuned agent, and do not count parallel wall-clock time as a gain without the compute bill. See @concepts/agent-harness-castle-project.md.

A second idea matters for harness eval: a diversity metric. A set of agents that all produce the same plan is a team in name only.

### Cross-wiki

- Primary: @ccc-wiki, for agent orchestration and multiagent measurement.
- Related CCC-primary stub already in this wiki: @concepts/tycho-arc-agi-active-abstraction-stub.md.

## Snippets

```
"a tuned single agent is almost always more compute efficient than a multiagent team"
"compute efficiency and acceleration exhibit a power law scaling with the agent count"
```

## Dead Ends

- No game, engine or game-asset content. The tasks are bin packing, pruning, matrix multiplication and protein design.
- Not distributed from this wiki. Route to CCC.
