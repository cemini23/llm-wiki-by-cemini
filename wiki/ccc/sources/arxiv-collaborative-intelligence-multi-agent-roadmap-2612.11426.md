---
title: "Towards Collaborative Intelligence — a roadmap survey of LLM multi-agent collaboration"
type: source
maturity: draft
read_status: skimmed
updated: 2026-12-08
related:
  - concepts/multi-agent-framework-landscape-2026-11.md
  - concepts/decentralized-multi-agent-harness-scaling.md
  - concepts/coordination-cost-invariant.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Towards Collaborative Intelligence: A Roadmap of Multi-Agent Collaboration |
| Authors | Yuanyu Fu, Ruicheng Ma et al. (Jilin University and co-authors) |
| arXiv | 2612.11426 [cs.AI] |
| File | `arxiv-2612.11426-towards-collaborative-intelligence-a-roadmap-of.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.11426-towards-collaborative-intelligence-a-roadmap-of.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 62 |
| URL | https://arxiv.org/abs/2612.11426 |
| Resources | https://github.com/DEEP-JLU/Awesome-Multi-Agent-Collaboration |
| Read status | skimmed (abstract, contents, framework definition, Section 2.3) |

## Narrative

A survey, not an experiment. It maps LLM multi-agent work along three axes:

| Axis | Covers |
|------|--------|
| Collaborative organization | system architecture (centralised, decentralised), collaboration patterns, interaction modes |
| Runtime coordination | organisation selection, inter-agent communication, runtime state management |
| System evolution | how execution feedback changes individual agents, the team, and the policies that govern both |

It also reviews datasets and benchmarks by evaluation target (task performance, collaboration, communication, system evolution) and lists application domains.

### The one definition worth keeping

The survey defines **collaborative intelligence** as the system-level capability to solve long-horizon tasks through specialised roles, parallel exploration and cross-verification. It then makes the claim testable with a comparison baseline: the team against its strongest member, at the same total budget.

ΔCI = U(team; task, budget) − max over members of U(member; task, budget)

A positive ΔCI means the team beat its best soloist. A zero or negative value means the coordination overhead ate the gain. This is a cleaner statement than most multi-agent papers offer, and it agrees with the cost thesis already recorded in `@concepts/coordination-cost-invariant.md`.

### Numbers it cites from others

- 80 clinical tasks: one worker per task pooled to 65.3% accuracy; a single agent on the whole batch reached 16.6%. [TENTATIVE: secondary citation inside a survey]
- On agent governance, the best trade-off came from centralised governance, instructor-selected speakers, ordered interaction and instructor-curated context. [TENTATIVE: secondary citation]

### The problems it names

Communication overhead, state inconsistency and cascading error propagation. These are the same costs this wiki already tracks in the harness lane; the survey adds no measurement of them.

### Honest assessment

As a map, it is useful: 62 pages, a stable vocabulary, and a public resource list. As evidence, it adds nothing new. Read it when you need the taxonomy or a citation for the ΔCI framing. Do not cite it for a performance claim, because it does not run one.

## Snippets

> "Multi-agent systems address these limitations through collaborative intelligence, defined as the system-level capability to solve complex tasks via specialized roles, parallel exploration, and cross-verification." [Source: arxiv-2612.11426-towards-collaborative-intelligence-a-roadmap-of.pdf p.1]
