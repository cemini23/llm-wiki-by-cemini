---
title: "OpenPhysics-Bench: Measuring Autonomous AI Research at the Frontier of Physics (arXiv 2612.18501)"
type: source
related:
  - concepts/verifiable-deterministic-agent-benchmarking.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18501-openphysics-bench-measuring-autonomous-ai-resear.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | OpenPhysics-Bench: Measuring Autonomous AI Research at the Frontier of Physics |
| Authors | Yixiong Chen (JHU), Yue Ma (UCSD), Shujia Liang (Stanford), Bo Liu (Stanford) et al. |
| Affiliation | Johns Hopkins, UCSD, Stanford, UW, Cornell, HKU, UC Berkeley and others (multi-institution) |
| Type | Preprint, arXiv:2612.18501v1 [cs.AI] |
| arXiv | 2612.18501, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18501-openphysics-bench-measuring-autonomous-ai-resear.pdf` |
| URL | https://arxiv.org/abs/2612.18501 |
| Pages | 28 |
| Read status | read |

## Narrative

### What the paper is

OpenPhysics-Bench tests whether autonomous AI agents can make verifiable progress on open physics problems [Source: arxiv-2612.18501-openphysics-bench-measuring-autonomous-ai-resear.pdf p.1]. It has **50 research tasks** across seven physics subdomains: 41 open problems and nine reproduction tasks. Each task starts from a literature research reference and uses a programmatic verifier.

### Method

- Agents get a six-hour budget and eight CPU cores per task.
- Progress is scored on graded milestones L0-L4 (10, 15, 20, 50, 100 points): valid submission, baseline, reference, improvement, advance target.
- The benchmark was validated by domain-expert review, adversarial verifier testing and trajectory audits.
- Evaluation covers 20 model-harness configurations and 1,200 autonomous runs [p.1].

### Key results

- Agents advance beyond the established research reference on **30 of the 41 open problems** [p.1].
- Agents improve the reference (L3+) in **58.0%** of certified-computation evaluations and **54.0%** of proof evaluations, against **36.9%** for construction and **37.5%** for optimization [p.8]. Only 7.3% of optimization evaluations reach the L4 advance target [p.8].
- Independent verification confirms 38 of 45 documented results; literature comparison identifies **35 new scientific results** [p.10].
- Examples: a 134-sphere periodic packing at density **0.2516** (below the 0.4937 conjecture), computer-assisted existence proofs for periodic three-body orbits, a five-equal-charge configuration with **18 equilibria** against Maxwell's bound of 16, and quantum-code lower bounds improved for **20 entries** of Grassl's tables [p.10].
- Among leading configurations, 78% of first improvements arrive within the first hour [p.8].

### Why it matters and where it belongs

This is a ccc benchmark-methodology source for @concepts/verifiable-deterministic-agent-benchmarking.md. It shows how to grade open-ended research progress with programmatic verifiers and graded milestones. Author-only numbers are [TENTATIVE].

### Limits

The benchmark is physics-specific and programmatic verification covers only verifiable progress. The discussion states that identifying productive research directions and improving construction/optimization remain open [p.11].

## Snippets

> "AI agents advance beyond established research references on 30 of the 41 open problems." [Source: arxiv-2612.18501-openphysics-bench-measuring-autonomous-ai-resear.pdf p.1]

> "Beyond benchmark performance, these experiments yield 35 new scientific results identified through independent verification and literature comparison." [Source: ... p.1]

> "Agents improve upon the research reference (L3+) in 58.0% of certified computation evaluations and 54.0% of proof evaluations, compared with 36.9% for construction and 37.5% for optimization." [Source: ... p.8]
