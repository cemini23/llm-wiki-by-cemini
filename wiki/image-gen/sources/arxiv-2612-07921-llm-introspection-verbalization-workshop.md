---
title: "LLM introspection via verbalization is a shortcut (arXiv 2612.07921) — off-topic"
type: source
tags: [source, arxiv, interpretability, llm, off-topic, shelf]
keywords: [introspection, verbalization, decorrelation test, direction-following index, LoRA, causal ablation, NeurIPS workshop]
related:
  - concepts/corpus-overflow-out-of-scope.md
maturity: draft
read_status: skimmed
created: 2026-12-08
updated: 2026-12-08
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.07921-formatting-instructions-for-workshop-on-neural-n.pdf
verdict: OFF-TOPIC — LLM interpretability; no image or video generation
---

## Raw Concept

| Field | Value |
|-------|-------|
| **arXiv** | [2612.07921](https://arxiv.org/abs/2612.07921) |
| **Title** | Formatting Instructions For Workshop on Neural Network Artifacts as a New Data Modality |
| **Author** | Amartya Hatua (Fidelity Investments) |
| **Venue** | NeurIPS 2026 workshop (cs.CL) |
| **Pages** | 11 |
| **Retrieved** | 2026-12-08 |

## Narrative

The title looks like a formatting template. It is not. Behind the title is a real empirical paper on **LLM introspection**: can a model truthfully report its own internal state, or does it just read the prompt?

**Method.** The author edits a concept direction at an intermediate layer, then trains a small LoRA adapter to report the edited concept. Under standard training the prompt, the edit and the target are correlated. So the author adds a **decorrelation test**: make the prompt conflict with the edited direction. A model that truly reads the direction should follow the direction, not the prompt.

**Finding.** On GPT-2 (124M), Qwen2-0.5B-Instruct and Llama-3.1-8B-Instruct, reporting accuracy is near-perfect under correlated training. Under decorrelation it collapses: direction-following accuracy falls to 0% and the direction-following index reaches −1.0. Ablating the edited direction does not change accuracy, so the verbalization channel is **non-causal**. Llama-3.1-8B also collapses held-out concepts onto nearby trained ones. A safety-oriented prompt-injection variant does produce genuine direction-following on held-out phrasings.

**Relevance.** **None for image or video generation.** This is LLM interpretability and safety. It concerns language models, not diffusion or generation models. It makes no images and trains no generator.

**Tag:** off-topic shelf entry, recorded for the audit trail. No concept page, no entity page, no cross-wiki route. If it belongs anywhere, it is an LLM-interpretability domain, not this one.

## Snippets

> "High verbalization accuracy alone is insufficient evidence of introspection." [Source: arxiv:2612.07921 abstract]

> "Under a decorrelation test in which prompt content conflicts with the edited direction … direction-following accuracy falls to 0%, input-following reaches 100%." [Source: arxiv:2612.07921 abstract]

## Dead Ends

- Filing this under image generation because it arrived in the image-gen inbox. The subject is language-model introspection.
- Reading the title as a template. The body is substantive.
