---
title: "VideoGEAR: Do Video Generation and Editing Models Obey the Algebra of Their Instructions? (arXiv 2612.41416)"
type: source
related:
  - concepts/metric-validity-vs-human-judgement.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | VideoGEAR: Do Video Generation and Editing Models Obey the Algebra of Their Instructions? |
| Authors | Tafheem Ul Islam Malik, Iram Naseer, Tajamul Ashraf, Janibul Bashir |
| Affiliation | Gaash Research Lab, National Institute of Technology Srinagar, India; Johns Hopkins University, USA |
| Type | Preprint, arXiv 2612.41416v1 [cs.CV] |
| arXiv | 2612.41416, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf` |
| URL | https://arxiv.org/abs/2612.41416 |
| Pages | 29 |
| Read status | read |

## Narrative

VideoGEAR tests whether video generation and editing models obey relations that their instructions define. It defines six algebraic laws: Identity, Idempotence, Inverse, Commutativity, Non-commutativity, and Last-write-wins. It covers six task families: text-to-video generation, single- and multi-reference video generation, text- and reference-guided video editing, and temporal action editing. [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.1]

### Benchmark and judge

VideoGEAR has 1,080 human-curated items, with 30 items in each of 36 task–law cells. Of these, 360 items pair two calls that differ only in operation order (1,440 inference paths). A two-stage judge answers neutral per-video questions, and code applies the law. On a blinded human rating sample, the judge reaches Cohen's κ = 0.65, against 0.29 for a direct-question VQAScore-style baseline. [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.1] [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.7]

### Key numbers

- Across 10 open models and 27 model–task pairs, no model follows these instructions reliably.
- Human raters pass 10.8% of a weighted sample (95% interval 7.8–13.8; judge 8.1%). No law beyond Identity exceeds 6.4%. [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.7]
- Visual quality is high (human mean 0.713) while operation accuracy is low (0.252). About 94% of rated two-step paths fail first at the start or the first step. Editors often show the target state from the first frame without making the change. [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.1]
- Best open-model Success Rate by the judge: 0.228 (LTX-2.5, T2V) and 0.133 (LoomVideo, text-guided editing). [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.7]
- Closed Gemini Omni 1.2 Flash passes 32 of 72 subset items (0.444; 95% CI 0.33–0.56). It passes 2 of 12 text-guided editing items and 1 of 12 reference-guided editing items. [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.7]

### Why it matters

This is an instruction-following benchmark for video models, and its judge-validation result is a direct case for the metric-validity concept. The paper shows that high visual quality and high operation accuracy are separate abilities. [TENTATIVE — author-reported benchmark results]

### Limits

- Only two scores pass the validation gate, and narrowly; the rest rely on an imperfect judge.
- Human validation is small: two curators, about 8 units per model and task.
- Each call uses one seed. The closed model (72 items) is not in the human sample.
- The benchmark covers mainly single-call instructions and excludes first-frame image-to-video, physics, or world knowledge. [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.9]

## Snippets

> "no model follows these instructions reliably: human raters pass 10.8% of a weighted sample, and no law beyond Identity exceeds 6.4%." [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.1]

> "Visual quality is high (0.713) while operation accuracy is low (0.252), and about 94% of rated two-step paths fail first at the start or first step, before the law is tested." [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.1]

> "On the human labels, weighted to the sampling frame, 10.8% of units succeed (95% interval 7.8 to 13.8; judge 8.1%), mostly on Identity (53.6%); no other law exceeds 6.4%." [Source: arxiv-2612.41416-videogear-do-video-generation-and-editing-models.pdf p.7]
