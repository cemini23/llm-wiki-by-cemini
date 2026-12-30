---
title: "MedRule: Rethinking rule-based medical image analysis in the era of large language models (arXiv 2612.45907)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MedRule: Rethinking rule-based medical image analysis in the era of large language models |
| Authors | Chulong Zhang, Chenghao Qiu, Feiyang Du, Zhenyu Yang |
| Affiliation | The Hong Kong Polytechnic University; City University of Hong Kong; Duke Kunshan University; Westlake University |
| Type | Preprint, arXiv:2612.45907v1 [cs.CV], 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf` |
| URL | https://arxiv.org/abs/2612.45907 |
| Pages | 42 |
| Read status | read (abstract, intro, results, discussion, conclusion) |

## Narrative

MedRule tests whether LLM agents can design classical medical image predictors. Agents receive whole images and class labels. They revise both feature-extraction code and statistical classifiers over multiple feedback rounds. The final programs run without an LLM or a neural feature extractor. The authors compare open-ended search with hypothesis-driven search at 5, 12, and 50 feedback rounds. They lock **190** prediction sets over seven source and three external cohorts before scoring.

**Key results:**
- **Melanoma (ISIC 2020).** The 50-round open-ended program reaches **0.882** AUROC (0.1455 AP); the best network trained from scratch reaches **0.874**. The development-selected VGG-style reference scores 0.8628 on both. [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.1, p.6]
- **Chest CT (STOIC2021).** The 50-round program reaches **0.770** AUROC (0.7925 AP); the best scratch network reaches **0.763**. The best network AP is higher than the program AP on both tasks. [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.1, p.6]
- **Fixed-feature baseline.** Five-round open-ended programs beat the fixed-feature references on AUROC and AP in all seven source cohorts. [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.1, p.6]
- **External transfer.** On external chest CT, five-round open-ended and hypothesis-driven programs reach **0.783** and **0.792** AUROC; transfer to cardiac MRI is weak. [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.1]
- **Search usage.** Six retained searches used 130 feedback rounds and 910 task reports, covering 228 distinct program versions. [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.12]

**SEO relevance — no SEO link.** This is a medical-imaging paper (cs.CV). It has no search, ranking, citation, or marketing surface.

**Limits.** Repeated feedback can favor sample-specific solutions; patterns can shift across institutions. The paper reports weak transfer on cardiac MRI. `[TENTATIVE]`.

## Snippets

> "The 50-round open-ended programs achieved areas under the receiver operating characteristic curve (AUROC) of 0.882 for melanoma on dermoscopy and 0.770 for SARS-CoV-2 PCR positivity on chest CT." [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.1]

> "Both programs achieved slightly higher test AUROC than any network trained from scratch, while the highest network AP was greater on both tasks" [Source: arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.pdf p.6]
