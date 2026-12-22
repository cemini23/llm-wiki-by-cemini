---
title: "INTELLECT-4 (arXiv 2612.35428)"
type: source
related:
  - concepts/rlm-continual-harness.md
  - concepts/harness-native-agent-rl-training.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35428-intellect-4.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | INTELLECT-4 |
| Authors | Prime Intellect Team |
| Affiliation | Prime Intellect |
| Type | Preprint, arXiv:2612.35428v1 [cs.LG] |
| arXiv | 2612.35428, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35428-intellect-4.pdf` |
| URL | https://arxiv.org/abs/2612.35428 |
| Pages | 53 |
| Read status | read |

## Narrative

### What the paper is

INTELLECT-4 is a 284B-total, 13B-active Mixture-of-Experts model post-trained from DeepSeek-V4-Flash-Base for long-running agentic work [Source: arxiv-2612.35428-intellect-4.pdf p.1, p.3]. It has a 1M-token context window and three reasoning efforts: low, high, and max. The report open-sources the weights and documents the post-training stack: prime-rl, verifiers, and Prime Agent [p.1].

### Method

- SFT on 136B tokens, then asynchronous RL for 1,130 steps over 9.5 days on 456 B200 GPUs [p.1, p.3]. The RL mix has about 21,400 verifiable agentic tasks with more than 20,000 concurrent rollouts; the SFT dataset has 5.2M sequences (74B tokens) [p.3].
- The model is trained inside Prime Agent as a recursive language model (RLM): it writes Python in a persistent kernel, calls tools from code, compacts context beyond the window, and delegates to sub-agents [p.1].
- The inference stack delivers 3.37× the output throughput per GPU of vLLM's default setup on identical hardware [p.3, p.27]. Mismatch KL stays below 0.007 over more than 1,000 steps with rollouts up to 64 steps stale [p.27].

### Key results

- Across 14 agentic benchmarks, INTELLECT-4 beats DeepSeek-V4-Flash-0731 on 13 of 14 suites, ranks first overall and on seven individual suites among six open-weight models, and defines the overall score-versus-inference-cost Pareto frontier [p.1, p.24, p.27].
- Table 6 selected scores (INTELLECT-4 vs DeepSeek-V4-Flash-0731): SWE-sweep 2.35 vs 0.47, ProgramBench 16.5 vs 6.5, AutomationBench v1.0.6 74.5 vs 65.3, APEX-Agents 1.1 64.3 vs 55.3, HLE-Diamond 68.3 vs 63.9, DeepSWE 1.1 58.0 vs 54.4, and Terminal-Bench 2.1 81.0 vs 82.7 [p.24]. Mean overall score is 54.3% [p.1].
- Holding INTELLECT-4 weights fixed, Prime Agent reaches 71.6% pass rate at $0.067 mean cached episode cost, versus Pi 63.0% at $0.054 and Claude Code 66.7% at $0.192 on a Terminal-Bench subset [p.26].

### Why it matters and where it belongs

This is a ccc source on model-harness co-training and RLM harnesses for @concepts/rlm-continual-harness.md, @concepts/harness-native-agent-rl-training.md, and @concepts/model-vs-harness-performance-variance.md. It is direct evidence that training inside the target harness changes the model's score-versus-cost position.

### Limits

INTELLECT-4 is text-only and keeps the knowledge cutoff of DeepSeek-V4-Flash-Base [p.27]. With top-p = 1 it sometimes enters degenerate repetition loops, so the authors recommend top-p = 0.95 [p.27]. All benchmark numbers are author-reported; treat them as [TENTATIVE].

## Snippets

> "We present INTELLECT-4, a 284B-parameter Mixture-of-Experts model post-trained from DeepSeek-V4-Flash-Base on a single unified stack spanning data generation, supervised fine-tuning, asynchronous RL (1,130 steps, 9.5 days on 456 B200 GPUs), and evaluation." [Source: arxiv-2612.35428-intellect-4.pdf p.1]

> "Under the same weights, Prime Agent reaches the highest pass rate while staying near the low-cost end of the frontier, with Pi occupying the lowest-cost point and Prime Agent occupying the highest-accuracy point." [Source: arxiv-2612.35428-intellect-4.pdf p.26]

> "Across 14 agentic benchmarks (Table 6), INTELLECT-4 outperforms DeepSeek-V4-Flash-0731 on 13 of 14 suites and ranks first among six open-weight models on seven benchmarks, including SWE-sweep (2.35% vs. 0.47%), ProgramBench (16.5% vs. 6.5%), AutomationBench v1.0.6 (74.5% vs. 65.3%), APEX-Agents 1.1 (64.3% vs. 55.3%), and HLE-Diamond (68.3% vs. 63.9%)." [Source: arxiv-2612.35428-intellect-4.pdf p.27]
