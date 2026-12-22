---
title: "Unit Tests for Circuit Boards: Closing the Feedback Loop for AI Hardware Design (arXiv 2612.27211)"
type: source
related:
  - concepts/pcb-agent-design-verification.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27211-unit-tests-for-circuit-boards-closing-the-feedba.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Unit Tests for Circuit Boards: Closing the Feedback Loop for AI Hardware Design |
| Authors | Ruirong Huang, Ze Ou, Jienan Chen, Zihan Wang, Renjie Zhao |
| Affiliation | Johns Hopkins University; Abaka AI |
| Type | Preprint, arXiv:2612.27211v1 [cs.AI] |
| arXiv | 2612.27211, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27211-unit-tests-for-circuit-boards-closing-the-feedba.pdf` |
| URL | https://arxiv.org/abs/2612.27211 |
| Pages | 17 |
| Read status | read |

## Narrative

### What the paper is

PCBUnit is a harness that gives circuit boards **unit tests** [Source: arxiv-2612.27211-unit-tests-for-circuit-boards-closing-the-feedba.pdf p.1]. The key observation is that the test oracle is already written in datasheets and standards. Design-rule checks cover only geometry rules, not each part's datasheet limits.

### Method

- Each part gets a cell per physics category. An agent fills in failure modes and their quoted limits.
- Each simulated reading carries an error band. What simulation cannot decide becomes safe bench steps.
- The harness computes the error band and grades the reading, so the agent cannot grade its own test.
- Evaluated on 15 open-source boards.

### Key results

- PCBUnit checked **2.8x as many parts** as a bare agent given the same simulators and datasheets [p.1].
- It quoted every limit from the page it cited and took **25x as many verdicts** from validated simulators [p.1].
- Bench plans would leave **0.1% of the risk** (vs 82%) in less than half the person-minutes, with no damaging step [p.1, p.12].
- It used 39% of the bare agent's agent-minutes and 53% of its tokens per decided cell [p.12].
- On HackRF One, **42 of 45** violations are real [p.12]. On four private boards, it decided 91% of cells and found a fault missed on the built board.

### Why it matters and where it belongs

This is a ccc verification-harness source for the new concept @concepts/pcb-agent-design-verification.md. It is a strong example of an external oracle and a harness-computed error band that prevent an agent from declaring its own test passed.

### Limits

PCBUnit judges part-level failure modes, not whole-board effects such as EMC, trace heating, mechanical stress and aging. Placeholder parts and limited PCB benchmarks remain open [p.12]. Author-only numbers are [TENTATIVE].

## Snippets

> "The key observation is that the test oracle is already written in datasheets and standards." [Source: arxiv-2612.27211-unit-tests-for-circuit-boards-closing-the-feedba.pdf p.1]

> "The agent writes each simulation, but the harness computes the error band and grades the reading, so the agent cannot grade its own test." [Source: ... p.1]

> "Its bench plans would leave 0.1% of the risk (vs. 82%) in less than half the person-minutes, with no step that could damage the board." [Source: ... p.12]
