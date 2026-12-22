---
title: "CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels (arXiv 2612.29125)"
type: source
related:
  - concepts/formal-verification-faithfulness-gap.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29125-cuverflo-an-agentic-harness-for-generating-forma.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels |
| Authors | Mahadi Hasan, Anamul Hoque Emtiaj, Xiayan Ji, Wenxi Wang |
| Affiliation | University of Dhaka; BUET; University of Pennsylvania; University of Virginia |
| Type | Preprint, arXiv:2612.29125v1 [cs.SE] |
| arXiv | 2612.29125, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29125-cuverflo-an-agentic-harness-for-generating-forma.pdf` |
| URL | https://arxiv.org/abs/2612.29125 |
| Pages | 8 |
| Read status | read |

## Narrative

### What the paper is

CuVerFlo is an agentic harness that generates formally verified Rust CUDA kernels and proofs in Verus [Source: arxiv-2612.29125-cuverflo-an-agentic-harness-for-generating-forma.pdf p.1]. Bugs in agent-generated kernels can silently corrupt numerical results.

### Method

- The harness combines **kfloat** (trusted floating-point axioms) with a trusted GPU execution model, **klaunch**.
- Verus feedback guides the agent as it refines the kernel and its proof.
- The harness rejects specification changes and unauthorized assumptions, scans compiled PTX for instructions the model does not cover, and runs verified kernels on the GPU against a verified oracle.
- It also runs KernelBench and KernelBench-Verified tests.
- Evaluated on **30 KernelBench tasks** in five operation groups, with at most 10 verifier calls per task.

### Key results

- The best of four agents produces a verified and confirmed kernel for every one of the 30 tasks, and each also passes KernelBench-Verified hardened inputs [p.2].
- Opus and Sol produce a confirmed kernel for 30 and 28 of the 30 tasks [p.6]. Opus needs the fewest calls: median acceptance at call 4 and all 30 verified by call 9.
- The other three agents have no task verified before call 4 or 5, and their curves are still rising at call 10.
- More than half of failing proof attempts fail on a klaunch obligation rather than on the kernel specification [p.2].
- 17%-38% of failing proof calls are rejected by Verus before verification for syntax or type errors.

### Why it matters and where it belongs

This is a ccc formal-verification harness source for @concepts/formal-verification-faithfulness-gap.md. It closes the gap between an agent's proof and the compiled GPU program: it checks specifications cannot be edited, assumptions cannot be added, and PTX stays inside the modeled semantics.

### Limits

The initial proof base is deliberately simple and limited; the authors list support for all KernelBench operations as future work [p.8]. Each agent attempted each task once, so stability is not established.

## Snippets

> "With a fixed budget of verifier calls per task, the best agent solves all tasks, producing kernels that are formally verified and pass hardened tests designed to catch reward hacking." [Source: arxiv-2612.29125-cuverflo-an-agentic-harness-for-generating-forma.pdf p.1]

> "With it, opus and sol produce a confirmed kernel for 30 and 28 of the 30 tasks" [Source: ... p.6]

> "More than half of the failing proof attempts fail on an obligation of klaunch rather than on the kernel's specification." [Source: ... p.2]
