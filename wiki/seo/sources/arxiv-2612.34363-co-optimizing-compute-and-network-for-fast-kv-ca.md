---
title: "Co-Optimizing Compute and Network for Fast KV Cache Migration Across LLM Agents (arXiv 2612.34363)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Co-Optimizing Compute and Network for Fast KV Cache Migration Across LLM Agents |
| Authors | Zixuan Chen (corresponding), Haiping Wang, Yuxin Qi, Zirui Wan, Hao Wang, Hao Mei |
| Affiliation | Cloud Computing Research Institute, China Telecom; Fudan University |
| Type | Preprint; accepted to IEEE INFOCOM 2027 (preview version only); arXiv:2612.34363v1 [cs.DC], 21 Dec 2026 |
| arXiv id / date | 2612.34363v1, 2026-12-21 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf` |
| URL | https://arxiv.org/abs/2612.34363 |
| Pages | 10 |
| Read status | read (abstract, introduction, evaluation, conclusion) |

## Narrative

Handoff is an inference-serving system for **KV cache migration between specialized LLM agents** that share a long prefix. Existing cross-model reuse methods (ICaRus, Cache-to-Cache, DroidSpeak) repair the cache on the receiver only, so the sender GPU sits idle while the transfer is on the critical path. Handoff co-schedules sender compute, network transfer, and receiver compute. For each layer it chooses among four routes: direct KV reuse, sender-side projection (SP), receiver-side projection (RP), or receiver recomputation; projection turns a retained sender hidden state into a receiver-compatible KV state `[Source: arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf p.1, p.4]`.

**Planner.** CROSS (Cache-Ready Operation Selection and Scheduling) screens unsafe choices with single-layer profiles, runs a cost-guided branch-and-bound search, and validates complete plans end to end against a task-score gate. The planning problem is strongly NP-hard, so CROSS plans offline per model pair and resource regime; runtime only executes the compiled plan `[Source: arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf p.1, p.6-7]`.

**Setup and results.** Implementation on vLLM; two-node cluster with **16 NVIDIA A100-80GB GPUs**; **9 model pairs from 0.5B to 70B** parameters; links from 10 to 400 Gbps `[Source: ... p.1, p.7]`.

- At **100 Gbps**, Handoff cuts time-to-first-token (TTFT) by **51.2% to 86.7%** vs full recomputation across the nine pairs, and by up to **80.7%** vs DroidSpeak on O2-7B → Instruct. Throughput is **2.1–7.6×** full recompute and the highest on every pair `[Source: ... p.1, p.8]`.
- Quality: across **21 cases** (7 model pairs, 3 datasets), at most **2.1%** absolute task-score loss vs full recompute; it matches or beats DroidSpeak in 17 cases `[Source: ... p.1, p.8]`.
- KV projection weights use at most **0.04%** of GPU memory (BF16, 32 concurrent 4K-token requests) `[Source: ... p.1, p.8]`.
- On Llama-3.1-70B at 400 Gbps, throughput reaches about **21×** full recompute (full recompute of 2.7K-token prefixes takes about 2 s across 80 layers). Ablation on Mistral-7B → OpenHermes: without SP 1.2–3.1× throughput; with SP 2.5–5.5× `[Source: ... p.8]`.

**SEO relevance — none.** This is an LLM-serving systems paper about GPU/network scheduling and KV cache transfer. It has no web search, crawl, ranking, citation, or marketing surface. Filed via @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — same-family model pairs with layer correspondence; offline plans can go stale under abrupt resource changes (the authors name this as future work).

## Snippets

> "We present Handoff, which co-schedules sender compute, network transfer, and receiver compute to achieve high-performance KV cache migration." [Source: arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf p.1]

> "At 100 Gbps, Handoff reduces time to first token (TTFT) by up to 80.7% relative to the state-of-the-art methods." [Source: arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf p.1]

> "Across 21 cases spanning seven model pairs and three datasets, Handoff loses at most 2.1% in absolute task score, while KV projection weights use at most 0.04% of GPU memory." [Source: arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf p.1]

> "Handoff brings sender compute into the plan via CROSS to co-optimize compute and network for fast KV cache migration across multi-LLM agents." [Source: arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.pdf p.9]
