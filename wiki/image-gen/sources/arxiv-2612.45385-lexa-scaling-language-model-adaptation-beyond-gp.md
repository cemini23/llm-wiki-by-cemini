---
title: "LexA: Scaling Language Model Adaptation Beyond GPU Memory (arXiv 2612.45385)"
type: source
related:
  - concepts/cpu-backed-lexical-adapters.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | LexA: Scaling Language Model Adaptation Beyond GPU Memory |
| Authors | Woomin Song, JB Kim, Daewon Choi, Saket Dingliwal, Jinwoo Shin, Aram Galstyan |
| Affiliation | KAIST; Together AI; Amazon AGI |
| Type | Preprint, arXiv 2612.45385v1 [cs.CL] |
| arXiv | 2612.45385, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf` |
| URL | https://arxiv.org/abs/2612.45385 |
| Pages | 15 |
| Read status | read |

## Narrative

LexA is a CPU-backed lexical adapter for parameter-efficient fine-tuning. It scales trainable post-training capacity by keeping a large learnable lexical embedding bank in CPU memory and a compact gated adaptation module on the GPU. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

### Method

LexA selects informative lexical patterns from the adaptation corpus and gives each a dedicated embedding. Matching unigrams, bigrams, and trigrams gives predictable addresses, so embeddings can be prefetched before the layers that use them. A context-dependent gate integrates the retrieved embeddings into the frozen backbone. During training, the bank stays in CPU memory; only the required embeddings move to the GPU. Sparse access and deferred optimizer updates avoid processing the whole bank on every step. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1] [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.2]

### Key numbers (Qwen3-0.6B-Base unless noted)

- Synthetic biography benchmark: expanding the lexical bank from 4K to 128K entries raises QA accuracy from 26.65% to 88.76% while the GPU-resident adapter stays fixed at 10.10M parameters. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]
- Beats BoRA's 71.81% with 43.59M parameters and LoRA (r=128) at 72.28% with 80.74M GPU-resident parameters. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.2]
- WikiDYK knowledge acquisition: 33.63% vs 25.64% for LoRA. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]
- Scaling the bank from 16K to 256K entries expands total trainable parameters from 69.9M to 840.6M while training throughput stays near 25.6K supervised tokens/s and peak GPU memory grows from 61.2 to 63.8 GiB. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.6]
- At 256K entries, CPU-bank training uses 25.628K supervised tokens/s vs 25.810K for a GPU bank, and cuts peak GPU memory from 72.0 to 63.8 GiB. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.7]
- Lexical steering: swapping lexical embeddings within a name redirects answers to a donor person's facts in all 24 primary-attribute entity pairs and 22 of 24 second-attribute pairs. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.9]

### Why it matters

It treats CPU memory as a capacity source for adaptation, separate from GPU-resident adapter parameters. It is a text LLM adaptation paper, so its fit to an image-generation wiki is peripheral. It relates to LoRA and PEFT adapter work because it offers an alternative scaling axis. [TENTATIVE — author-reported results; backbone models are Qwen3-0.6B-Base for the biography benchmark, Qwen2.5-1.5B-Base for WikiDYK, and Qwen3-1.7B-Base for downstream tasks]

### Limits

- Larger models and large-scale training setups remain untested. [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.9]
- The routing step cannot be folded into fixed backbone weights. With adapters unmerged, LexA throughput is comparable to LoRA rather than faster.
- The authors note memorization and privacy risks from expanded adaptation capacity.

## Snippets

> "expanding the lexical bank from 4K to 128K entries improves QA accuracy from 26.65% to 88.76% while keeping GPU-resident adapter parameters fixed at 10.10M, outperforming BoRA's 71.81% with 43.59M parameters." [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

> "LexA also improves knowledge acquisition on WikiDYK (33.63% vs. 25.64% for LoRA)." [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.1]

> "At 256K entries, CPU-bank training achieves similar throughput to GPU-bank training (25.628K versus 25.810K supervised tokens/s), while reducing peak GPU memory from 72.0 to 63.8 GiB." [Source: arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.pdf p.7]
