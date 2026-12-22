---
title: "BanDiT: Pruning Frozen Diffusion Transformers Once for Any Budget (arXiv:2612.25139)"
type: source
related:
  - concepts/budget-aware-diffusion-caching.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | BanDiT: Pruning Frozen Diffusion Transformers Once for Any Budget |
| Authors | Walter Simoncini, Dheeraj Varghese, Pedro M. P. Curvo, Gertjan J. Burghouts, Cees G. M. Snoek |
| Affiliation | University of Amsterdam; TNO, Intelligent Imaging |
| Type | Preprint, arXiv 2612.25139v1 [cs.CV] |
| arXiv | 2612.25139, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf` |
| URL | https://arxiv.org/abs/2612.25139 |
| Pages | 25 |
| Read status | read |

## Narrative

BanDiT makes a pretrained Diffusion Transformer elastic while its weights stay frozen. One ranking of the network's units serves any compute budget, and the budget can change from step to step.

### Method

- **Endpoint saliency.** Each MLP neuron and attention head is scored by its effect on the generated sample (the endpoint of the sampling trajectory), from a second-order expansion estimated with random probes through the full sampling trajectory. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.1]
- **One ranking for every budget.** A greedy pass keeps within-projection interactions and produces a single nested ordering of units. Any budget removes the lowest-ranked units of the same frozen weights. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.1]
- **Budget-conditioned adapter.** A small adapter with 0.9% of the parameters offsets the adaLN scales, shifts, and gates and rescales surviving units, conditioned on timestep and budget. Pretrained weights stay unchanged. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.1]

### Results

- On ImageNet 256x256, a single frozen DiT-XL/2 with 40% of compute removed reaches FID 2.32, close to the dense 2.28, and below Diff-ES (2.93) and MosaicDiff (3.24). The gap widens at fewer steps. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.2]
- At about 40% removed compute and 20 steps, BanDiT reaches FID 3.90 against 7.37 for Diff-ES and 10.01 for MosaicDiff. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.9]
- Pruned models need stronger guidance: DiT-XL/2 stays within 2.37 FID of dense up to 30% sparsity; SiT-XL/2 within 1.49. At 60% sparsity DiT rises to FID 32.11. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.8]
- Up to the cost of 30 dense steps, pruning and taking more steps beats dense sampling with fewer steps. At the cost of 8 dense steps, taking 12 steps with a third of compute removed lowers FID from 8.44 to 4.90. [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.9]
- Serving cost: 5.3 A6000 GPU-hours for one model covering any sparsity up to 40%; 2.73 GB storage for every sparsity (+0.03 GB over dense). [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.9]

### Limits

- Quality degrades gracefully up to 30% removed, then drops quickly with a constant budget.
- BanDiT reduces compute, not memory: all weights remain resident to serve every budget.
- Author-only numbers on ImageNet DiT-XL/2 and SiT-XL/2. [TENTATIVE]

## Snippets

> "We propose BanDiT (Budget-adaptive nested DiT), which makes a pretrained DiT elastic while keeping its weights frozen." [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.1]

> "On ImageNet at 256×256, a single frozen DiT-XL/2 with 40% of its compute removed, mostly in the noisiest steps, reaches an FID of 2.32, close to the dense model's 2.28 and below Diff-ES (2.93) and MosaicDiff (3.24)." [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.2]

> "Furthermore, as BanDiT keeps all of its weights to serve every budget, it reduces computation but not memory." [Source: arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.pdf p.11]
