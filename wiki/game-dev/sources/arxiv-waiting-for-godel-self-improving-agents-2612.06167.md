---
title: "Waiting for Gödel: Do Self-Improving Agents Improve at Improving?"
type: source
related:
  - concepts/agent-harness-castle-project.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Waiting for Gödel: Do Self-Improving Agents Improve at Improving? |
| Authors | Anja Surina, Thomas Foster, Louis Kirsch, Edward Hughes |
| Affiliation | Inherent Laboratories; EPFL |
| Type | arXiv preprint, cs.AI |
| arXiv | 2612.06167v1 (3 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/game-dev/arxiv-2612.06167-waiting-for-g-del-do-self-improving-agents-impro.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 29 |
| Read status | read |

## Narrative

The paper separates two things that a rising benchmark score hides. A self-improving agent plays two roles: the **editor** that makes a change, and the **target** that receives the change. A better score shows the agent got better at the task. It does not show the agent got better at improving.

The authors isolate the second effect. They compare an initial agent and a self-modified agent as editors of the same fixed target, under matched budgets. The difference in gain is the **editor advantage**. They apply this method to self-modification of agent harnesses, across five models and three benchmarks.

Results:

- Self-modification improves validation task performance for every model.
- Evolved editors do **not** consistently produce better edits than their initial form, even when the loop selects for editor advantage.
- Evolved editors do, however, generate fewer tokens per edit.
- When the authors revisit earlier, apparently positive evidence, a simple prompt change narrows the reported advantage of evolved editors.

The authors argue that accelerating benchmark output is neither necessary nor sufficient evidence of recursive self-improvement. Shrinking headroom can hide a better improver. Axis rescaling can create acceleration without one.

**Relevance to game development: harness methodology only.** The paper has no game content. It matters to the castle-sim agent harness in one way. The harness evolves: prompts, tools, and control flow change over the project. This paper says a harness that scores higher on tasks is not proof that the harness edits itself better. The practical rule: when the harness changes, measure the change against a fixed target set, and do not read a task-score rise as proof that the next edit will be better. It reads with rule H11 (certify a verifier on a fixed reference set) and rule H14 (admit a rule change only on deterministic replay).

[TENTATIVE — single source; five models and three benchmarks, but the harness setting is the authors' own]

## Snippets

> "Our results show that self-modification improves validation task performance across all models, but evolved editors do not consistently produce better edits than their initial counterparts, even with explicit selection for editor advantage."
[Source: arxiv-2612.06167-waiting-for-g-del-do-self-improving-agents-impro.pdf p.1]
