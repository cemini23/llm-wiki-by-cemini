---
title: "ENGRAM: Associative Recall for Prolonged Test-Time Adaptation (arXiv:2612.24945)"
type: source
related:
  - concepts/associative-memory-test-time-adaptation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | ENGRAM: Associative Recall for Prolonged Test-Time Adaptation |
| Authors | Dwarikanath Mahapatra, Abhijit Das, Sudipta Roy, Zongyuan Ge, Jiancheng Yang, Xiaoxiao Li, Imran Razzak, Behzad Bozorgtabar |
| Affiliation | Khalifa University; MBZUAI; UNSW; Monash University; ELLIS Institute Finland / Aalto University; University of British Columbia / Vector Institute; Aarhus University |
| Type | Preprint, arXiv 2612.24945v1 [cs.CV] |
| arXiv | 2612.24945, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf` |
| URL | https://arxiv.org/abs/2612.24945 |
| Pages | 38 |
| Read status | read |

## Narrative

ENGRAM is not an image-generation paper. It is a test-time adaptation (TTA) method for perceptual models under recurring distribution shifts. It belongs here as a peripheral inventory item: the shift-return problem could arise when a deployed vision or aesthetic classifier drifts, but nothing here changes a generator.

### The problem

Deployment conditions return: fog, then night, then fog again. A single TTA model overwrites useful adaptations when the condition changes. Test-time mixtures of experts store separate parameter states and need input-dependent routing.

### Method

ENGRAM is a plug-in associative memory that wraps an existing TTA "host" without changing its objective.

- A visual style descriptor of each test batch queries a linear map of shared parameter-adjustment directions learned online.
- The memory read + a compensating residual initialise the host's working model, exactly preserving the adapted parameters.
- After the host update, an error-correcting write (delta rule) stores part of the completed adjustment; the residual retains the rest.
- An append-only basis grows directions up to a fixed rank budget. No domain labels, no per-condition parameter copies. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]

### Results

- Recurring corruption benchmarks (CIFAR-10-C, CIFAR-100-C, ImageNet-C; 15 corruptions x 20 recurrences): ENGRAM improves over the matched expert-based ReservoirTTA baseline in 26 of 30 comparisons, and attains the lowest final error in all six settings. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]
- On CIFAR-100-C, TENT + ENGRAM reaches 44.4% error (host collapse: 86.4% on CIFAR-10-C, 99.3% on ImageNet-C) and EATA + ENGRAM reaches 27.3%; the paper cites 27.2% for ROID* + ENGRAM. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.5]
- With LoRA adaptation on Cityscapes->ACDC segmentation, +2.7 mIoU over the matched expert baseline at comparable compute and peak GPU memory. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]
- Recall holds over 100 recurrences and transfers to unseen corruptions without further adaptation. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]
- Style shifts (DomainNet-126, PACS) are also tested. [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]

### Limits

- Conditions with similar visual descriptors can interfere in memory.
- Limited capacity misses some newly arriving adjustments.
- The memory can retain host errors and adds resource cost.
- The theory bounds parameter error, not accuracy.
- Weak domain fit for an image-generation wiki. [TENTATIVE — author-only numbers]

## Snippets

> "We propose ENGRAM, a plug-in associative memory that recalls earlier adaptations without changing the host objective." [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]

> "In recurring corruption tests, ENGRAM improves over matched expert-based baselines in 26 of 30 comparisons and attains the lowest final error in all six settings, including 27.2% on CIFAR-100-C." [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]

> "With LoRA adaptation, it improves ACDC segmentation by 2.7 mIoU points over the matched expert baseline at comparable computation and peak GPU memory" [Source: arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.pdf p.1]
