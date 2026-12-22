---
title: "Behavior Gradient Fields: The Geometry and Steering of Inducing Datasets (arXiv 2612.29203)"
type: source
related:
  - concepts/behavior-gradient-fields-data-steering.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.29203-behavior-gradient-fields-the-geometry-and-steeri.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Behavior Gradient Fields: The Geometry and Steering of Inducing Datasets |
| Authors | Alexis Fox (Duke University), David Alvarez-Melis (Microsoft Research, Harvard SEAS, Kempner Institute) |
| Affiliation | Duke University; Microsoft Research; Harvard SEAS; Kempner Institute |
| Type | Preprint, arXiv 2612.29203v1 [cs.LG] |
| arXiv | 2612.29203v1, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.29203-behavior-gradient-fields-the-geometry-and-steeri.pdf` |
| URL | https://arxiv.org/abs/2612.29203 |
| Pages | 37 |
| Read status | read |

## Narrative

Many datasets can induce the same model behaviour. This paper studies the geometry of that set. It defines behavior gradient fields: a scalar behaviour objective is differentiated through the training map to model weights and to data. Sets of datasets with the target behaviour are level sets of the data field. Data steering maps follow the field to find diverse inducing datasets. The method is applied to spurious correlations in image classification and to refusal and sycophancy steering in language model post-training. `[Source: arxiv-2612.29203 p.1, p.3]`

### Findings

| Finding | Number |
|---------|--------|
| Dormant spurious correlations | appear as disjointness in the field; steering paths can avoid them |
| Refusal concentration | steering paths can be highly concentrated; non-safety sources such as scientific instruction carry a larger refusal signal than explicit safety data in Gemma |
| Sycophancy to refusal side effect | steering sycophancy with MG-DSM increases refusal by 9.9 points; steering refusal cuts sycophancy only 2.5 points |
| MG-DSM vs A-DSM sycophancy reduction | 12.4 points vs 0.7 points in Gemma |
| Refusal gain (Gemma / Llama) | MG-DSM 14.4 / 39.6 points; TracIn 15.5 / 18.9; A-DSM better in Qwen by 11.0 points |

`[Source: arxiv-2612.29203 p.1, p.8, p.10]`

Metagradient data steering (MG-DSM) works for sycophancy, where activation-based steering fails. The two steering directions have asymmetric side effects. The data-field measure also has a concentration statistic: A-DSM is less concentrated in refusal experiments than MG-DSM. `[Source: arxiv-2612.29203 p.1, p.8, p.10]`

### Why it matters for this wiki

This is a data-centric complement to refusal-direction work. If refusal can be induced by a small, concentrated change in non-safety instruction data, then a safety evaluation on one dataset says little about the behaviour of models trained on nearby data. It adds a term to @concepts/behavior-gradient-fields-data-steering.md and is useful for red-teaming post-training pipelines that optimize helpfulness or sycophancy.

### Limits

- Post-training reweighting of a fixed pool; not training from scratch. `[TENTATIVE]`
- Language experiments use small open models (Olmo-2 1B, Qwen2.5 1.5B, Gemma-2 2B, Llama-8B class) with four seeds.
- Attribution cost is measured on one GPU; large-model scaling is not shown.
- Preprint, author-run; no adversarial robustness evaluation.

## Snippets

> "steering paths can be highly concentrated, with refusal sensitive to changes even in non-safety data" [Source: arxiv-2612.29203 p.1]

> "metagradient data steering is effective for behaviors —notably sycophancy— where activation-based methods fail." [Source: arxiv-2612.29203 p.1]

> "Steering sycophancy with MG-DSM also increases refusal by 9.9 percentage points, whereas steering refusal reduces sycophancy by only 2.5." [Source: arxiv-2612.29203 p.8]
