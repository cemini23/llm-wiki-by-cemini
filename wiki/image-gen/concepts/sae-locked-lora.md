---
title: SAE-locked LoRA (sparse-feature gradient routing for knowledge editing)
type: concept
related:
  - sources/arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: can a frozen sparse autoencoder be used as an edit-specific coordinate system, so a LoRA update changes one fact without disturbing the rest of a language model? The evidence base is Rafiuddin and Subah (Oklahoma State; University of Asia Pacific; Cambridge), arXiv:2612.31107 — @sources/arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.md.

## Narrative

**Peripheral fit.** This page is peripheral to the image-generation wiki. The paper edits facts in text LLMs (Llama-family models). It is kept as a reference for sparse-autoencoder-guided LoRA updates and low-interference editing.

**The problem.** Knowledge edits should change one requested behavior without perturbing unrelated behavior. A LoRA adapter updates few parameters, but it can still move activations along broad internal directions.

**The construction.** A frozen sparse autoencoder trained at layer-16 MLP down_proj supplies the coordinates. For one edit request, normalized edit-loss gradients select the smallest bounded latent feature set covering a target attribution mass. A forward-identity hook routes only the edit-loss gradient through the selected coordinates; preservation gradients use a separate unmasked pass. LoRA adapts only the hooked layer (241,664 trainable parameters). [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]

**Results.** On CounterFact: success 99.6 vs 99.8 for vanilla LoRA; locality 89.5 vs 63.7; KL drift 0.16 vs 0.65. A matched PCA control shows +7.5 locality points for the SAE routing. On matched ReCoE it reaches 49.8 exact match and 28.5 micro correct_flip. After 100 sequential edits it retains 91.8% success vs 18.2% for MEMIT and 8.4% for vanilla LoRA. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]

**Scope.** The claim holds for the evaluated layer-16 no-bypass placement. It does not establish feature monosemanticity or an architecture-independent guarantee. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.9] [OPEN QUESTION 2026-12-22] The same SAE-routed LoRA idea is untested on diffusion adapters.

## Snippets

> "It retains 91.8% success after 100 sequential edits, versus 18.2% for MEMIT and 8.4% for vanilla LoRA." [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]
