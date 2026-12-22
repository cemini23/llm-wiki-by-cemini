---
title: "Thinker-RSI: A Self-Improving Agentic Harness for Humanoid Robot (arXiv 2612.18668)"
type: source
related:
  - concepts/agentic-robotics-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18668-thinker-rsi-a-self-improving-agentic-harness-for.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Thinker-RSI: A Self-Improving Agentic Harness for Humanoid Robot |
| Authors | Thinker Team, UBTECH |
| Affiliation | UBTECH |
| Type | Preprint, arXiv:2612.18668v1 [cs.AI] |
| arXiv | 2612.18668, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18668-thinker-rsi-a-self-improving-agentic-harness-for.pdf` |
| URL | https://arxiv.org/abs/2612.18668 |
| Pages | 28 |
| Read status | read |

## Narrative

### What the paper is

Thinker-RSI is an agentic harness for a humanoid robot. It unifies tabletop manipulation and whole-body loco-manipulation [Source: arxiv-2612.18668-thinker-rsi-a-self-improving-agentic-harness-for.pdf p.1]. The design has three systems: S2 is an LLM reasoning agent, S1 is a heterogeneous skill library (VLA, WAM, motion generation, perception tools), and S0 is real-time control.

### Method

- **Harness RSI** refines task strategies, skill orchestration and recovery behavior using accumulated experience in a historical memory reuse (HMR) module.
- **Policy RSI** improves action-generation and world-prediction models from execution feedback.
- The Action-to-Video module uses Thinker-WM to predict the effect of candidate actions before execution.
- It evaluates on RoboDojo, RoboColiseum, DexJoCo and UBTECH hardware.

### Key results

- Reference refinement reduces mean wrist reference error from 34.79 cm to 0.01 cm and executed wrist error from 36.33 cm to 3.41 cm [p.17].
- Executed wrist rotation error falls from 49.12 to 15.82 degrees [p.17].
- Pelvis descent error improves to 1.84 cm against 7.71 cm for a whole-body IK baseline; mean hold drift is 0.22 cm vs 0.30 cm [p.17].
- On RoboColiseum's 50 layouts, adding Harness RSI raises the process score from 44.13% to 48.53% (+4.40 pp) [p.28]. Task-level gains range from 0 to +15 pp.
- The paper reports 88% overall success on a 20-trial task set (17/20, 85% on one split) [p.17].

### Why it matters and where it belongs

This is a ccc robotics-harness source for @concepts/agentic-robotics-harness.md. It instantiates a dual-loop recursive self-improvement pattern: an advisory harness loop that edits memory and skills, plus a model loop that updates policies. Domain fit is robotics-specific; the transferable idea is the separation of S2 reasoning, S1 skill dispatch and S0 execution with approval-style action review [TENTATIVE].

### Limits

The authors note that reference accuracy does not guarantee execution accuracy; the 0.01 cm reference error still leaves 3.41 cm executed error [p.17]. Mobile pick-and-place results are pending. Benchmark rankings against other systems are not matched in all cases [p.28].

## Snippets

> "At its core is a dual-loop recursive self-improvement mechanism: Harness RSI refines task strategies, skill orchestration, and recovery behaviors through accumulated experience, while Policy RSI improves the underlying models through learning from execution feedback." [Source: arxiv-2612.18668-thinker-rsi-a-self-improving-agentic-harness-for.pdf p.1]

> "Relative to Generation Only, our method reduces mean wrist reference error from 34.79 to 0.01 cm and executed wrist error from 36.33 to 3.41 cm." [Source: ... p.17]

> "Overall (50 layouts) 44.13% 48.53% +4.40" [Source: ... p.28]
