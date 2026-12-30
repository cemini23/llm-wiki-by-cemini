---
title: "FastRSI Technical Report: Fast, Non-Intrusive Recursive Self-Improvement on Production Inference Engines (arXiv 2612.45300)"
type: source
related:
  - concepts/inference-engine-recursive-self-improvement.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | FastRSI Technical Report: Fast, Non-Intrusive Recursive Self-Improvement on Production Inference Engines |
| Authors | Yifei Wu, Luping Wang, Jiyu Luo, Weigao Chen, Haoran Geng, Wenchao Wu, Rui Zhang, Yonghe Zhang |
| Affiliation | Alibaba Group |
| Type | Technical report, arXiv 2612.45300v1 [cs.DC] |
| arXiv | 2612.45300, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf` |
| URL | https://arxiv.org/abs/2612.45300 |
| Pages | 18 |
| Read status | read |

## Narrative

FastRSI is a closed-loop optimization system for unmodified production inference engines. It targets the cost of testing scheduler, memory-pool, and GPU-kernel edits: a serial cold restart reloads weights and captures CUDA graphs on every trial. It attaches through a five-method adapter without forking the engine. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1]

### Design

- **Generation-based runtime (R2/R3).** An engine generation (scheduler, memory pools, captured graphs) is rebuilt over resident workers, communicators, and weights. Rebuilds take 4.4–8.8 s on SGLang stress suites and 13.6–30.2 s on a 511 GB MoE. Incompatible edits use worker-group replacement with pre-CUDA staging and weight-vault reuse.
- **RevaFX performance model.** Replays the engine's unmodified Python scheduler on a virtual clock. It reports 73.2% chronological directional agreement on 120 of 164 eligible comparisons.
- **R4 certification.** Fresh upstream processes certify promoted artifacts with zero FastRSI dependencies. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1] [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.2]

### Key numbers

- 2.26x the trial rate of serial cold restarts in an 8-candidate replay.
- Certified online throughput +11.7%–42.9% over cold-restart search across five standard-checkpoint ablations (+6.6% online and +47.7% obs/h on a 4 h, 511 GB MoE run).
- Promoted artifacts reach 1.59–3.89x online LLM speedups (up to 5.30x at Batch-128, Qwen3.8-Flash on 8x PRO 5000: 809.8 -> 3,146.3 tok/s online; 4,281.4 tok/s Batch-128).
- Wan2.2-T2V-A14B on 4x H20 (SGLang-Diffusion): 10.75 -> 7.36 s/video, 1.46x faster with identical evaluated RGB frames.
- In an unscreened MoE campaign, 95 of 99 GPU-executed proposals (96.0%) faulted or yielded no gain. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1] [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.4] [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.11]

### Why it matters

This is a serving-systems paper, with a direct video-diffusion result (Wan2.2 1.46x). Its fit to an image-generation wiki is partial: it matters for inference-engine engineering and deployment of video diffusion transformers. [TENTATIVE — author-reported benchmarks across 51 campaigns on RTX PRO 5000, H20, and H800]

### Limits

- The study fixes one cost-efficient open-weight coding agent (DeepSeek-V4.1-Flash); stronger frontier agents are untested. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.16]
- Misestimated operator timings in RevaFX can perturb simulated queues; moderate in-loop underestimates can screen out valid candidates.
- The calibration metric ∆pcal is an empirical screening proxy, not a formal equivalence proof. FastRSI is a trusted experimentation runtime, not a sandbox for adversarial code. [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.16]

## Snippets

> "FastRSI reaches 2.26× the trial rate of serial cold restarts in an 8-candidate replay and lifts certified online throughput by 11.7%–42.9% over cold-restart search across five standard-checkpoint ablations." [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.1]

> "FastRSI achieves 1.59–3.89× online LLM speedups (1.66–5.30× at Batch-128) and 1.46× Wan2.2 video-diffusion speedup (7.36 s/vid, 489.1 vid/h, identical evaluated RGB frames)." [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.11]

> "95 of 99 GPU-executed proposals (96.0%) faulted or yielded no gain." [Source: arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.pdf p.4]
