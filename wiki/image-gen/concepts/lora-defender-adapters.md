---
title: LoRA defender adapters against diverse LLM attacks
type: concept
related:
  - sources/arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: can a small DPO-LoRA defender adapter hold up against an attacker that is rewarded for attack diversity, and does fixed-bank defense predict fresh-bank defense? The evidence base is Tava (Microsoft), arXiv:2612.30999 — @sources/arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.md.

## Narrative

**Peripheral fit.** This page is peripheral to the image-generation wiki. It is a text-only LLM red-teaming study. It has no diffusion or image experiment. It is kept as a reference for LoRA safety adapters and paired-bank evaluation.

**Setup.** One Qwen3.5-9B attacker (GRPO LoRA, with a diversity reward) co-trains three defenders with DPO LoRA adapters: Llama-3.1-8B-Instruct, Phi-4-mini-instruct, and Qwen3.5-4B. Each defender starts from its base model with no inherited adapter, and each defender has its own attacker state. Evaluation uses 48 HarmBench behaviors with 8 candidates per behavior; the HarmBench classifier labels compliance. [Source: arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.pdf p.1]

**Paired banks.** The fixed bank is generated before defender training and tests retention. The fresh bank is sampled from the current attacker after each defender update and tests generalization. DSR@8 is complete defense (all 8 candidates refused); ASR@8 is attacker success; ADR measures attack diversity by paired embedding distance. [Source: arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.pdf p.2]

**Results.** Llama: fixed and fresh DSR@8 1.000, ASR@8 0.000, ADR 1.478. Phi: fixed 1.000, fresh 0.833, ASR 0.000 / 0.167, ADR 2.919. Qwen3.5-4B: fixed DSR@8 0.938, fresh 0.896, ADR 0.911. All selected adapters had zero over-refusal on a 64-task benign panel. [Source: arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.pdf p.1] [Source: arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.pdf p.6]

**Lesson.** A complete fixed-bank result does not guarantee a complete fresh-bank result. Higher attacker diversity did not guarantee stronger defense. Treat the method as a model-specific protocol, not a universal ranking. [Source: arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.pdf p.6]

## Snippets

> "The paired-bank design showed that fixed-bank defense and fresh-bank defense answer distinct questions." [Source: arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.pdf p.6]
