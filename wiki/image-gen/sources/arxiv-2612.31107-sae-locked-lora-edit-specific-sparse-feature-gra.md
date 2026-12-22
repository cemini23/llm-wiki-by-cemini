---
title: "SAE-Locked LoRA: Edit-Specific Sparse-Feature Gradient Routing for Low-Interference Knowledge Editing (arXiv:2612.31107)"
type: source
related:
  - concepts/sae-locked-lora.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | SAE-Locked LoRA: Edit-Specific Sparse-Feature Gradient Routing for Low-Interference Knowledge Editing |
| Authors | Rifat Rafiuddin, Faria Zarin Subah |
| Affiliation | Oklahoma State University; University of Asia Pacific; University of Cambridge |
| Type | Preprint, arXiv 2612.31107v1 [cs.AI] (accepted at ICLR 2027) |
| arXiv | 2612.31107, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf` |
| URL | https://arxiv.org/abs/2612.31107 |
| Pages | 52 |
| Read status | read |

## Narrative

SAE-Locked LoRA is a language-model knowledge-editing method. It is a weak fit for an image-generation wiki: it targets Llama-family LLM fact edits, not diffusion models. It is filed as a peripheral LoRA/safety inventory item.

### Method

- A frozen sparse autoencoder (SAE) at a fixed layer-16 MLP down_proj provides an edit-specific coordinate system.
- For one edit request, normalized edit-loss gradients select the smallest bounded latent feature set that covers a target attribution mass.
- A forward-identity hook routes only the edit-loss gradient through the selected SAE coordinates; preservation (locality) gradients use a separate unmasked backward pass.
- LoRA adapts only the hooked layer (241,664 trainable parameters), so every edit path crosses the mask. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]

### Results

- CounterFact: success 99.6 vs 99.8 for vanilla LoRA, locality 89.5 vs 63.7, KL drift 0.16 vs 0.65. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]
- Objective-matched control: +7.5 locality points over PCA (95% CI [6.7, 8.3]); a mask-regularizer factorial shows routing adds 7.4 points with preservation losses held fixed. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]
- ReCoE: 49.8 exact match, 28.5 micro correct_flip. After 100 sequential edits: 91.8% success vs 18.2% for MEMIT and 8.4% for vanilla LoRA. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]
- Three-backbone replication, parameter-matched bypass tests, and causal ablations support the routing mechanism while delimiting its scope. [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.9]

### Why it matters

It shows an SAE as an operational coordinate system for routing gradient updates, not as a human explanation. The idea of routing an edit gradient through a sparse feature fixed set could transfer to concept or identity editing in diffusion LoRA, but the paper does not test image models.

### Limits

- Scope is the layer-16 no-bypass LoRA placement; not an architecture-independent guarantee.
- Does not establish feature monosemanticity or a unique causal decomposition.
- Text LLMs only; weak domain fit for image-gen. [TENTATIVE — author-only numbers]

## Snippets

> "We introduce SAE-LOCKED LORA, which uses a frozen sparse autoencoder as an edit-specific coordinate system for LoRA optimization." [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]

> "On CounterFact, the method retains comparable success to vanilla LoRA (99.6 versus 99.8), improves locality (89.5 versus 63.7), and reduces KL drift (0.16 versus 0.65)." [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]

> "it retains 91.8% success after 100 sequential edits, versus 18.2% for MEMIT and 8.4% for vanilla LoRA." [Source: arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.pdf p.1]
