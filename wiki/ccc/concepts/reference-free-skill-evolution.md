---
title: "Reference-free skill evolution — separate critique from validation"
type: concept
related:
  - sources/arxiv-reference-free-skill-evolution-2612.13587.md
  - concepts/validation-ratchet-skill-evolution.md
  - concepts/self-verification-failure-taxonomy.md
  - concepts/curated-vs-self-generated-skills.md
updated: 2026-12-10
maturity: draft
---

## Raw Concept

Question this page answers: can an agent learn reusable skills from its own trajectories when no verifier can label success?

From SkillOpt-GDP (`@sources/arxiv-reference-free-skill-evolution-2612.13587.md`, Google Cloud AI).

## Narrative

### The loop

1. Run a batch of tasks with the current skill document.
2. For each trajectory, ask an LLM for a success critique and a failure critique. No outcome label is used.
3. Propose atomic edits to the skill.
4. Run held-out tasks with the candidate skill.
5. Ask an LLM judge to compare candidate and incumbent in both orders.
6. Retain the candidate if its mean win score is at least 0.5.

### Two jobs, two capacities

The paper's main result is that critique and validation are **different capacities**, and a model good at one is not necessarily good at the other.

| Job | Good property | Evidence |
|---|---|---|
| Critique | Net Grounded Coverage: cover real failures, avoid contradictory guidance | Sonnet 5 NGC 25.6; correlated with gain r = 0.31 |
| Validation | Tie accuracy: abstain when trajectories are equivalent | Sonnet 5 tie accuracy 44.6 / 41.4; correlated with gain r = 0.13 |

The counterexample is decisive. Gemini 3.7 Flash has the best decisive accuracy, but as a validation gate it lowers performance below using no gate (83.7 to 80.6). It invents a strict preference on about three quarters of true ties.

### Transfer

Skills learned on GDPval transfer to the unseen JobBench benchmark: +4.3 points. That is the test that the skill captured procedure, not benchmark quirks.

### The harness side

The agent harness contributes two mechanisms:

- a short narrative before each tool call;
- summarisation when the context passes 70%.

Narratives make the trace readable to the critic. Without them, critique recall drops 6.7 points and contradictions rise 4.5 points.

### Cemini reading

For any skill library that evolves from session traces:

- keep the critic and the validator separate;
- score ties;
- treat a forced ranking as a defect;
- add a step narrative at the point of action, not only at the end.

The weakest evidence is external validity: two benchmarks, four models, one small validation split. `[TENTATIVE]`

## Snippets

> "critique quality determines the usefulness of candidate skill updates, and validation determines whether the updates are retained correctly." [Source: arxiv-2612.13587-reference-free-skill-based-self-evolution-for-pr.pdf p.1]

> "When a candidate critique produces no measurable improvement, the validator must abstain rather than manufacture a preference." [Source: same, p.8]
