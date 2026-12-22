---
title: "Image Segmentation Under Weak Supervision with DNNs: New Augmentation Strategy for Analyzing Digitized Historical Documents (arXiv 2612.32396)"
type: source
related:
  - concepts/htr-segmentation-generalization.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Image Segmentation Under Weak Supervision with DNNs: New Augmentation Strategy for Analyzing Digitized Historical Documents |
| Authors | Rubén Martos, Alain Celisse, Stéphane Lamassé (Université Paris 1 Panthéon-Sorbonne; CNRS SAMM; CNRS LaMOP) |
| Type | Preprint, arXiv 2612.32396v1 [cs.CV] |
| arXiv | 2612.32396, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf` |
| URL | https://arxiv.org/abs/2612.32396 |
| Pages | 45 |
| Read status | read |

## Narrative

The paper introduces Informed Data Augmentation (IDA) for training instance segmentation under severe annotation constraints in statistical codicology. It uses a YOLO instance segmentation architecture and combines object-aware transformations with a progressive three-phase augmentation strategy (exhaustive augmentation, importance sampling, entropy-driven diversification) plus a custom early-stopping rule. [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf pp.1,8-13]

**Starting data.** The initial annotated set is only 27 folios across 22 scanned images, annotated into 18 codicological object classes; the target collection has 1,373 folios from 12 medieval Castilian legal manuscripts. [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf pp.17,25]

**Results (Phase III, Table 2).** Bounding-box detection: precision 0.9832, recall 0.9547, mAP50 0.9679, mAP50-95 0.8938. Mask segmentation: precision 0.9068, recall 0.8931, mAP50 0.89555, mAP50-95 0.667. Large classes (main_text, page, image, marginal_annotation) reach precision/recall/F1 near or above 0.9; rare small classes (interlinear_note, manicule, page_no, pilcrow, ref_brace, ref_mark, symbol) lag and fluctuate. [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf pp.19-20]

**Limits and fit.** Weak fit for osint/finance: it is a computer-vision / digital-humanities paper with no financial content. It belongs with `@concepts/htr-segmentation-generalization.md` and the archival/genealogy automation page `@concepts/computational-genealogy-archival-automation.md`. The authors state the contribution is the augmentation/data-construction workflow, not the architecture. [TENTATIVE] Authors' own validation set and manuscript corpus; no independent replication. [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf pp.28-29]

## Snippets

> "This paper introduces an Informed Data Augmentation (IDA) framework for training deep neural networks under severe annotation constraints in the context of Statistical Codicology." [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf p.1]

> "The resulting initial annotated dataset intentionally remains very small, comprising only 27 annotated folios distributed across 22 scanned images. In the application considered in this study (cf. Section 6), the corpus comprises 1373 folios." [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf p.17]

> "The contribution therefore lies not in a particular segmentation architecture, but in the combination of annotation-preserving object-aware transformations, progressive and adaptive dataset construction, diversity control, and application-specific training monitoring." [Source: arxiv-2612.32396-image-segmentation-under-weak-supervision-with-d.pdf p.28]
