---
title: "ChipArc — auditable multi-agent RTL generation with verifier-gated memory"
type: source
related:
  - concepts/verifier-gated-shared-agent-memory.md
  - concepts/harness-completion-gate-progress-effect.md
  - concepts/agent-completion-verification-gates.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ChipArc: Auditable Multi-Agent RTL Generation, Repair and Optimization with Verifier-Gated Memory |
| Authors | Kaili Wang, Ben Stoffelen, Alejandra Lopez de Aberasturi Gomez, Diederik M. Roijers, Ludovic Denoyer, Joyjit Kundu |
| Affiliation | imec, AI-Labs |
| arXiv | 2611.37679 [cs.AR] |
| Posted | 2026-11-27 |
| Pages | 7 |
| File | `arxiv-2611.37679-chiparc-auditable-multi-agent-rtl-generation-rep.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.37679-chiparc-auditable-multi-agent-rtl-generation-rep.pdf` |
| Read status | read (first 8 pages) |

## Narrative

A hardware-design paper with the cleanest statement in this batch of **who is allowed to accept a change**.

### The split that carries the design

The model proposes. A **deterministic controller** decides. The controller uses the benchmark's own verifier and promotes a candidate only when the verifier-measured result **strictly improves**. Every decision is content-addressed and recorded, so a full run can be replayed and re-verified offline without the model. [Source: arxiv-2611.37679 p.1]

That is the whole idea. The rest is engineering around it.

### Results

- With Kimi K3, ChipArc solves **89 of 92** tasks in the CVDP non-commercial agentic code-generation subset, at the lowest mean model cost per pass among the evaluated systems.
- On the 43 verifier-valid ChipBench Verilog tasks, mean **38** solved, against 34 for ACE-RTL and 27 for MAGE.
- A controlled ablation shows the shared memory raises repair coverage by about **12%**.
- On a GCD/RSA accelerator, the RTL-to-layout loop cuts mapped area by 67.6%, latency by 74.0%, and energy per transaction by 83.4%, closing at 1.47 ns.

All figures are from the paper. `[TENTATIVE]`

### The memory rule is the interesting part

One **verifier-gated global memory** is shared across concurrent agents. Each entry is a bounded record of an evaluated repair: the hypothesis, the change, and the verifier-measured outcome. Three constraints:

1. A record is written **only after verification**.
2. The record excludes the agent's **own current task**.
3. The record excludes hidden assets such as golden references.

This is the answer to the usual objection about cross-task memory: that it leaks task answers and causes negative transfer. Bounded provenance plus a verifier gate limits both.

### Why a passing test suite was not enough

The physical-design case study exposes a protocol bug that both the functional harness and a separate 24-test regression suite missed. A bounded formal check found it. [Source: arxiv-2611.37679 p.1]

That is a direct caution for any "tests pass, therefore accept" rule: the tests define the acceptance boundary, so the boundary is as good as the tests.

### Fit here

- The propose/verify split maps onto the `/route` implementer-and-reviewer pattern.
- The memory constraints are a template for any shared skill or memory store: write only after verification, exclude the current task, exclude hidden assets.

## Snippets

> "Models propose RTL and diagnoses failures while a deterministic controller verifies each candidate and promotes only strictly verified improvements, recording every decision for offline audit." [Source: arxiv-2611.37679 p.1]

> "Each stores a bounded record of an evaluated repair—hypothesis, change, and verifier-measured outcome—so agents reuse one another's verified experiences across tasks, while excluding current-task and hidden assets." [Source: arxiv-2611.37679 p.1]

## Dead Ends

- **Porting the RTL domain.** The benchmarks and the verifier are hardware-specific. Only the controller pattern transfers.
