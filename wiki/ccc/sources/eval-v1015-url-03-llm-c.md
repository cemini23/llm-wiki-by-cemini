---
title: "eval v10.15 URL 3 — karpathy/llm.c (LLM pretraining in raw C and CUDA)"
type: source
related:
  - sources/eval-v1015-url-17-micrograd.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | karpathy/llm.c |
| URL | https://github.com/karpathy/llm.c |
| License | MIT |
| Stars / commits / issues | About 31k stars. Last commit May 10, 2025 (PR #801 merge on master); largely dormant since late 2024. 95 open issues, 138 open PRs. |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A minimalist pure C and CUDA implementation of LLM pretraining. It reproduces GPT-2 at 124M, 774M, and 1.6B, and the GPT-3 miniseries. It does not use PyTorch or the cPython runtime.

The repository includes a ~1,000-line single-file CPU fp32 reference (`train_gpt2.c`), a parallel PyTorch reference (`train_gpt2.py`), cuDNN frontend integration, and multi-node NCCL / OpenMPI / Slurm training scripts.

### Why it is Context and not a candidate

Every active project consumes hosted APIs or pre-trained inference weights. None trains a GPT-2-class architecture from scratch in C or CUDA. The evaluation records no product, revenue, or workstation-harness gap that this repository beats.

The harness track records nothing either. There is no harness fit, no leverage claim, and no bloat delta, because nothing would be installed.

### Reading value

The repo is a low-level GPU systems reference: how a transformer forward and backward pass looks without a framework, and how a kernel optimisation changes throughput. That is the whole of its value here.

### Maintenance signal

One merge on master in 2025. Open memory-safety and CUDA kernel issues (#855, #868) sit unaddressed. Do not treat it as maintained code.

### Pair

Taken with @sources/eval-v1015-url-17-micrograd.md, the two Karpathy repositories cover the two ends of the same subject: scalar autograd in about 100 lines, and full pretraining in C and CUDA.
