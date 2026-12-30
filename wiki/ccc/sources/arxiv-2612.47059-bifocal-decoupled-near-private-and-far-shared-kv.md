---
title: "BiFocal: Decoupled Near-Private and Far-Shared KV Drafting for Long-Context Speculative Decoding (arXiv 2612.47059)"
type: source
related:
  - concepts/kv-cache-working-set-serving.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.47059-bifocal-decoupled-near-private-and-far-shared-kv.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | BiFocal: Decoupled Near-Private and Far-Shared KV Drafting for Long-Context Speculative Decoding |
| Authors | Jikai Wang, Mingliang Zhang, Haolin Chu, Zixv Jiang, Tianyu Liu, Jiacheng Li, Jianchao Tan, et al. |
| Affiliation | Meituan LongCat Team |
| Type | Preprint, arXiv:2612.47059v1 [cs.CL] |
| arXiv | 2612.47059, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.47059-bifocal-decoupled-near-private-and-far-shared-kv.pdf` |
| URL | https://arxiv.org/abs/2612.47059 |
| Pages | 14 |
| Read status | read |

## Narrative

### What the paper is

BIFOCAL is a long-context speculative-decoding drafter that keeps an O(1) private KV ring for nearby tokens and reads distant KV directly from the target model's cache [p.1]. One target layer acts as a parameter-free selector [p.1].

### Method

- An MLA-target drafter shares one compressed layout across near and far states [p.1].
- A GQA-target variant, BIFOCAL-ANCHOR, aligns near and far subspaces with learned local residuals on the target KV basis [p.1].
- A fused Triton kernel merges both attention branches online [p.2].
- Evaluated on LongCat-Flash-Lite (MLA target; 68.5B-A3B) and Qwen3-4B/8B (GQA targets) [p.1].

### Key results

- At 128K tokens, both designs cut private draft KV by over 99.6% without host offload. Baseline Qwen3-8B five-layer GQA drafter uses 2.50 GiB per 128K request; BIFOCAL-ANCHOR holds 10.31 MiB [p.1–2].
- On MLA targets, 1.74 MiB per request, 99.9% reduction [p.2].
- LongCat-Flash-Lite: highest acceptance across five long-context retrieval and agent benchmarks; serves 96 concurrent 64K–128K requests faster than host-offloaded HiDraft [p.1, p.6].
- On LongCat-Flash-Lite (B = 48): 1.94× target AR throughput vs 2.5% (GPU) and 13.2% (host) for HiDraft [p.6].
- At pool fraction 0.50, BIFOCAL keeps 51.8% more target KV slots per rank than GPU HiDraft, enabling B = 96 concurrent requests where GPU HiDraft is limited to B = 72 [p.6].
- On Qwen3-4B/8B, BIFOCAL-ANCHOR leads bounded-KV drafters on eight benchmarks and improves concurrent 128K serving [p.1, p.6].
- Ablation: removing Re-RoPE drops 5-Bench acceptance from 5.69 to 3.47 and 5-B throughput from 556.61 to 335.68 tok/s [p.6].

### Why it matters and where it belongs

This is the ccc source for @concepts/kv-cache-working-set-serving.md. It is an inference-serving paper: the relevant idea is that private drafter KV competes with target KV for the same GPU memory pool, and bounding it preserves concurrency.

### Limits

The paper has no separate limitations section. Gains are measured on two target families with trained drafters; MLA drafting can add compute-bound overhead at large batch sizes [p.1]. Author-only numbers are [TENTATIVE].

## Snippets

> "At 128K tokens, both designs cut private draft KV by over 99.6% without host offload." [Source: arxiv-2612.47059-bifocal-decoupled-near-private-and-far-shared-kv.pdf p.1]

> "BIFOCAL keeps both private KV storage and draft attention width strictly O(1) across MLA and GQA targets, cutting 128K private storage by 99.6%–99.9% without host offload." [Source: arxiv-2612.47059-bifocal-decoupled-near-private-and-far-shared-kv.pdf p.2]

> "At pool fraction 0.50, BIFOCAL preserves 51.8% more target KV slots per rank than GPU HiDraft, enabling B = 96 concurrent requests ... whereas GPU HiDraft is memory-limited to B = 72." [Source: arxiv-2612.47059-bifocal-decoupled-near-private-and-far-shared-kv.pdf p.6]
