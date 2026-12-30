---
title: CPU-backed lexical adapters (LexA)
type: concept
related:
  - sources/arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: can post-training capacity scale through CPU memory instead of growing GPU-resident adapter parameters? The evidence base is LexA (KAIST; Together AI; Amazon AGI, arXiv:2612.45385) — @sources/arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.md.

## Narrative

**The trade-off.** Parameter-efficient fine-tuning adapts a frozen backbone with small trainable modules. More adaptation capacity usually means a larger adapter and more GPU memory. LexA moves the capacity to a large CPU-resident bank of learnable lexical embeddings while keeping a compact gated module on the GPU. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

**How it works.** LexA selects informative n-grams (unigrams, bigrams, trigrams) from the adaptation corpus and assigns each a dedicated embedding. Because the addresses come directly from input tokens, embeddings can be prefetched before the layers that use them. A context-dependent gate integrates retrieved vectors into the frozen backbone. During training the bank stays in CPU memory; sparse access and deferred optimizer updates avoid touching the whole bank each step. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

**Results.** On a synthetic biography benchmark with Qwen3-0.6B-Base, expanding the bank from 4K to 128K entries raises QA accuracy from 26.65% to 88.76% while GPU-resident adapter parameters remain at 10.10M. This beats BoRA's 71.81% with 43.59M parameters and LoRA (r=128) at 72.28% with 80.74M. On WikiDYK with Qwen2.5-1.5B-Base, LexA reaches 33.63% vs 25.64% for LoRA. Scaling the bank from 16K to 256K keeps throughput near 25.6K supervised tokens/s and cuts peak GPU memory from 72.0 to 63.8 GiB relative to a GPU bank. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

**Relation to the wiki.** This is a text-model adaptation paper and a peripheral fit for image-gen. It offers a scaling axis distinct from LoRA ranks. The routing cannot be folded into fixed backbone weights, and unmerged inference throughput is comparable to LoRA. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.9]

## Snippets

> "expanding the lexical bank from 4K to 128K entries improves QA accuracy from 26.65% to 88.76% while keeping GPU-resident adapter parameters fixed at 10.10M." [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

> "At 256K entries, CPU-bank training achieves similar throughput to GPU-bank training (25.628K versus 25.810K supervised tokens/s), while reducing peak GPU memory from 72.0 to 63.8 GiB." [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.7]
