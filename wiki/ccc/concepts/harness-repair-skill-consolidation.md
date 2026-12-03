---
title: "Harness repair and verified skill consolidation — the three-route loop"
type: concept
related:
  - sources/arxiv-roboevo2-harness-policy-co-evolution-2611.34675.md
  - concepts/continual-harness-online-self-improvement.md
  - concepts/harness-policy-co-evolution-safety.md
  - concepts/curated-vs-self-generated-skills.md
  - concepts/agent-completion-verification-gates.md
  - concepts/verifier-gated-shared-agent-memory.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: when an agent fails a task, what should the harness do with the failure?

Synthesised from one source: `@sources/arxiv-roboevo2-harness-policy-co-evolution-2611.34675.md` (2611.34675, RoboEvo2). The paper is robotics-domain; only the loop structure is general.

## Narrative

RoboEvo2 runs two loops in alternation. The pattern is the transferable part, not the robot numbers.

**Loop 1 — Policy-to-Harness (P2H).** Failed rollouts go to a coding agent as repair tasks. That agent searches **three parallel routes** for the same failure:

- `Code` — edit the harness code directly.
- `Code+ICL` — code plus in-context examples of the task.
- `Code+Policy` — code that defers part of the decision to the policy.

Verified repairs are consolidated into three stores: **skills** `L`, **memory** `M`, and **routing rules** `ρ`. Unverified repairs are not kept.

**Loop 2 — Harness-to-Policy (H2P).** Verified trajectories from successful runs feed supervised fine-tuning of the policy, plus a counterfactual step. The improved policy runs the next batch of rollouts. [Source: arxiv-2611.34675-roboevo-2-recursive-robot-self-improvement-via-h.pdf p.1]

**The three general lessons.**

1. **Route diversity beats one repair style.** Plain code, code plus examples, and code plus policy cover different failure kinds. Trying all three in parallel is cheap relative to a failed round.
2. **Verification gates consolidation.** Only verified repairs become skills. This is the same gate this wiki records in `@concepts/agent-completion-verification-gates.md`. A repair that is not verified must not enter the skill store.
3. **Harness work can substitute for data.** On the real robot, a harness evolved in simulation and transferred reached 85.0% with auto-collected data, against 80.0% for a policy trained on 200 human teleop demonstrations. Harness repair bought the demonstrations it then trained on. [Source: same p.1]

**Reported numbers** (all from Figure 1, all `[TENTATIVE]`): LIBERO-PRO 11.0% to 84.1% policy over 8 rounds, with API cost down 77%. RoboTwin 46.0% to 77.5% over 5 rounds, cost down 55%. MolmoSpaces 21.0% (prior best agent) to 57.0% policy. [Source: same p.1]

**Why it is not a full ccc result.** The domain is robot control, the results are the authors' own, and the cost reduction follows from fewer repair rounds rather than from a routing policy. Use the loop structure; do not import the numbers.

**Relation to nearby work.** Where `@concepts/continual-harness-online-self-improvement.md` improves a harness online against a stream of tasks, RoboEvo2 adds a policy that learns from the harness's own verified output. Where `@concepts/harness-policy-co-evolution-safety.md` bounds co-evolution for safety, RoboEvo2 shows the same loop used for capability on a physical system.
