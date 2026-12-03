---
title: "Verifier-gated shared agent memory — write only after verification"
type: concept
related:
  - sources/arxiv-2611.37679-chiparc-auditable-multi-agent-rtl-generation.md
  - concepts/harness-completion-gate-progress-effect.md
  - concepts/agent-completion-verification-gates.md
  - concepts/harness-repair-skill-consolidation.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: how can parallel agents share what they learn without leaking task answers or poisoning each other?

Synthesised from one source: @sources/arxiv-2611.37679-chiparc-auditable-multi-agent-rtl-generation.md (2611.37679).

## Narrative

The design has three parts, and each one answers a known failure of shared memory.

### 1. Propose and verify are separate actors

The model proposes a change and a diagnosis. A **deterministic controller** applies the benchmark's own verifier and accepts the change only when the verified result strictly improves. The model never gets the accept vote.

This removes the failure where a model grades its own work and approves a regression.

### 2. Records are written only after verification

Each memory entry is bounded and holds three fields: the hypothesis, the change, and the verifier-measured outcome. An unverified guess never enters the store.

That bounds the blast radius of a bad idea: it can waste one agent's budget, not the team's memory.

### 3. Records exclude the current task and hidden assets

An agent cannot read its own task's answer from memory, and cannot read golden references. This is the direct fix for the two usual objections to cross-task reuse: positive leakage and negative transfer.

### The measured effect

In a controlled ablation, shared memory raised repair coverage by about **12%**. `[TENTATIVE]`

### The audit property

Every acceptance decision is content-addressed, so a full run can be replayed and re-verified offline **without the model**. That is what makes the system auditable: the evidence chain does not depend on trusting the proposer.

### Fit here

- A template for any shared skill or memory store: gate writes on verification, exclude the current task, exclude hidden assets, keep provenance.
- The replay-without-the-model property is the standard to hold agent output to when the output matters.

### Limits

- One hardware domain, one verifier family. The controller is only as good as the verifier it calls.
- A passing test suite missed a protocol bug that a bounded formal check found. The acceptance boundary is exactly the verifier's boundary.

## Snippets

> "A key design choice is a single verifier-gated global memory shared across concurrent agents: each stores a bounded record of an evaluated repair—hypothesis, change, and verifier-measured outcome." [Source: arxiv-2611.37679 p.1]

> "A controlled ablation shows the shared memory raises repair coverage by about 12%." [Source: arxiv-2611.37679 p.1]
