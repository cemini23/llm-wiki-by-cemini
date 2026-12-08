---
title: "Latent depth recursion across the post-training pipeline of multimodal LLMs (arXiv 2612.11435)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs |
| **Authors** | Sanghwan Kim, Kristiyan Sakalyan, Leo Schwinn, Quentin Bouniot, Zeynep Akata (TUM, MCML, Helmholtz Munich, Télécom Paris) |
| **arXiv** | 2612.11435 |
| **Filename** | `arxiv-2612.11435-latent-depth-recursion-reveals-post-training-dyn.pdf` |
| **Location** | `research to be indexed/seo/arxiv-2612.11435-latent-depth-recursion-reveals-post-training-dyn.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 33 |
| **Read status** | skimmed (abstract, introduction) |

## Narrative

A frozen LLM can sometimes correct its own answer by re-running one block of its layers. The paper measures how much of that ability survives a full training pipeline: multimodal continual pretraining, supervised fine-tuning, and reinforcement learning.

**Result.** The "recursion budget" is large in pretrained models and shrinks along the pipeline. Across 21 checkpoints from 8 multimodal LLM families, an oracle that picks the best route per instance still gains +23.5 to +60.2 points over the default path. No single fixed route gains more than +2.7 points. The remaining budget is instance-specific. The authors propose recursion-aware post-training with a fixed per-category route. [TENTATIVE — single source]

**SEO bearing: none.** The paper is about model internals and training dynamics. Nothing in it touches retrieval, ranking, content or citation. It does not say which model answers a search query well; it says how layer recursion behaves after training.

## Snippets

> "We find that the budget is large in pretrained models and shrinks along the pipeline, and what remains becomes harder to reach." [Source: arxiv-2612.11435-latent-depth-recursion-reveals-post-training-dyn.pdf p.1]

> "Across 21 checkpoints from 8 MLLM families, the instance-level oracle … still gains +23.5 to +60.2 points over the default path. However, no fixed route gains more than +2.7 points." [Source: arxiv-2612.11435-latent-depth-recursion-reveals-post-training-dyn.pdf p.2]

## Dead Ends

- **No SEO transfer.** No web task, no search, no ranking. The paper informs model training, not discoverability. Record only.
