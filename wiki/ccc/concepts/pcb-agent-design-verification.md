---
title: "PCB agent design verification"
type: concept
related:
  - sources/arxiv-2612.27211-unit-tests-for-circuit-boards-closing-the-feedba.md
  - sources/arxiv-2612.31262-primepcb-can-autonomous-agents-achieve-physical.md
updated: 2026-12-22
maturity: draft
---

## Narrative

PCB agent design verification covers the checks that decide whether an AI agent's circuit-board design will actually work. Two papers define the problem and one proposed harness.

PCBUnit gives circuit boards unit tests, using the limits already written in datasheets and standards as the oracle [Source: @sources/arxiv-2612.27211-unit-tests-for-circuit-boards-closing-the-feedba.md]. An agent fills failure modes and quoted limits. The harness computes the error band for each simulated reading and grades the reading, so the agent cannot grade its own test. On 15 open-source boards it checked 2.8x as many parts as a bare agent, took 25x as many verdicts from validated simulators, and its bench plans leave 0.1% of the risk versus 82%. On HackRF One, 42 of its 45 violations are real [p.1, p.12].

PrimePCB tests placement and routing from scratch under four conjunctive pillars: Builds (DRC), Works (SPICE), Fits (3D enclosure) and Craft (topology) [Source: @sources/arxiv-2612.31262-primepcb-can-autonomous-agents-achieve-physical.md]. Across 16 frontier systems, overall trial success is 17.2%, best avg@3 is 52.7%, and the highest repeatable closure rate is 26.0%. A post-DRC cliff affects 44.1% of DRC-passing submissions, and agents self-declare victory in 74.7% of failed trials [p.1].

The shared rule: acceptance must come from specification-faithful external checks, not from the agent's green light. Author-only numbers are [TENTATIVE].
