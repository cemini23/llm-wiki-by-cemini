---
title: "Blaze — plain loops, separate schedules, and a bounded agent tuning lane"
type: source
related:
  - concepts/agent-kernel-schedule-search-ceiling.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Blaze: Portable ML Compilation From Plain Loops for Humans and Agents |
| Author | Manjeet Singh |
| Type | arXiv preprint 2612.13627v1 [cs.PL] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.13627-blaze-portable-ml-compilation-from-plain-loops-f.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 23 |
| Read status | read |

## Narrative

### What it is

Blaze is a compiler stack with three parts:

- `.blz`: a typed loop language for ML operators;
- `.lum`: a declarative schedule language;
- an MLIR compiler that targets six native backends: NVIDIA CUDA/PTX, AMD ROCm/HSACO, Apple Metal, Arm SME, x86-64/NEON, and the Apple Neural Engine.

Operators are written once as scalar loops over typed views. They lower to one hardware-neutral tile program before any backend runs. The 23-format quantization registry is declarative.

### Verification

Four stages guard compilation:

1. checkpoint header checks (`verify-spec`);
2. 22 hash-anchored Lean 4 theorems over compiler rewrites;
3. per-compile Z3 and IR checks (`--verify`);
4. dual-emitted float64 shadow runs.

Modules compile to standalone C-ABI shared libraries. `@graph` capture and replay cuts per-kernel launch cost by 2.3x to 5.5x on NVIDIA GPUs.

### Performance

| Platform | Result |
|---|---|
| B200/B300 decode | 1.14x–1.42x llama.cpp; 1.20x–1.32x vLLM/SGLang |
| MI350X | 1.18x–1.61x llama.cpp; 1.02x–1.05x Modular MAX |
| torch.compile backend | 22/22 HuggingFace and TorchVision configs; 1.00x–1.85x |
| FLUX.3-Klein | 0.926 s on B200 |

All vendor math libraries are absent by design.

### Agent evaluation

The paper runs clean-room coding-agent evaluation across six backends. The result is a useful boundary:

- agents write **1.6x to 4.9x less code** in Blaze;
- they reach strong Iteration-1 speed with zero register spills;
- on irregular gather and scan kernels, raw HIP and Triton agents **overtake Blaze by Iteration 3**.

The cause is scope. `.lum` controls outer tiles and pipeline depth. Intra-tile lane layouts and irregular prefetching stay inside the backend emitters. An agent can tune the schedule safely, but it cannot reach the hardware detail that irregular kernels need.

### Agent-tooling bearing

This is compute and runtime work, not agent-harness work. Its one transferable claim is about agent contracts: a typed, verified schedule language makes agent tuning safe and compact, and it has a measured ceiling. The separation of operator math from schedule is the mechanism that lets an agent change performance without changing semantics.

## Snippets

> "Because .lum is separate from .blz, a tuning agent can modify .lum freely without any risk of altering the operator's math." [Source: arxiv-2612.13627-blaze-portable-ml-compilation-from-plain-loops-f.pdf p.3]

> "raw HIP and Triton agents overtake Blaze by Iteration 3 on irregular gather and scan kernels" [Source: same, p.3]
