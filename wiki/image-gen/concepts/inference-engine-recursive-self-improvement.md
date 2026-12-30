---
title: Inference-engine recursive self-improvement (FastRSI)
type: concept
related:
  - sources/arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: how can a coding agent run fast closed-loop optimization trials on an unmodified production inference engine without forking it or paying a full worker restart per edit? The evidence base is FastRSI (Alibaba Group, arXiv:2612.45300) — @sources/arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.md.

## Narrative

**The bottleneck.** Testing a scheduler, memory-pool, or GPU-kernel edit on a serving engine usually costs minutes of cold restart. Workers reload unchanged weights and recapture CUDA graphs. In one unscreened MoE campaign, 95 of 99 GPU-executed proposals (96.0%) faulted or gave no throughput gain, and serial host work left 8-GPU servers below 20% compute utilization for most wall-clock time. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1]

**The design.** FastRSI attaches through a five-method adapter and treats an engine generation (scheduler, memory pools, captured graphs) as the replacement unit. R2 rebuilds a generation over resident workers, communicators, and weights in 4.4–8.8 s on SGLang stress suites and 13.6–30.2 s on a 511 GB MoE. R3 replaces incompatible worker groups with pre-CUDA staging and weight-vault reuse. RevaFX replays the engine's unmodified Python scheduler on a virtual clock to rank candidates. Fresh upstream processes (R4) certify promoted artifacts with zero FastRSI dependencies. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1]

**Results.** FastRSI reaches 2.26x the trial rate of serial cold restarts in an 8-candidate replay. Certified online throughput rises 11.7%–42.9% over cold-restart search across five ablations. Promoted artifacts reach 1.59–3.89x online LLM speedups (up to 5.30x at Batch-128) and 1.46x faster Wan2.2 video diffusion (10.75 to 7.36 s/video) with identical evaluated RGB frames. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.11]

**Relation to the wiki.** This is primarily a serving-systems paper. It touches image-gen only through the SGLang-Diffusion / Wan2.2 result and the inference-engine context for video DiTs. It is a trusted experimentation runtime, not an adversarial-code sandbox. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.16]

## Snippets

> "FastRSI reaches 2.26× the trial rate of serial cold restarts in an 8-candidate replay and lifts certified online throughput by 11.7%–42.9% over cold-restart search across five standard-checkpoint ablations." [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1]

> "1.46× Wan2.2 video-diffusion speedup (7.36 s/vid, 489.1 vid/h, identical evaluated RGB frames)." [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.11]
