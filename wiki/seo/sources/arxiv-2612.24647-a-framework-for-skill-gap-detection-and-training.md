---
title: "A Framework for Skill Gap Detection and Training Recommendation Using Large Language Models and Reasoning (arXiv 2612.24647)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.24647-a-framework-for-skill-gap-detection-and-training.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | A Framework for Skill Gap Detection and Training Recommendation Using Large Language Models and Reasoning |
| Authors | Cédric Pruski, Célia da Costa Pereira, Marcos Da Silveira, Gabriele Marconi, Marie Gallais, Andrea G. B. Tettamanzi |
| Affiliation | Luxembourg Institute of Science and Technology; Université Côte d'Azur / I3S / CNRS; Agence pour le développement de l'emploi (ADEM) |
| Type | Preprint, arXiv:2612.24647v1 [cs.IR], 15 Dec 2026, 23 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.24647-a-framework-for-skill-gap-detection-and-training.pdf` |
| URL | https://arxiv.org/abs/2612.24647 |
| Pages | 23 |
| Read status | read (abstract, introduction, results) |

## Narrative

A hybrid generative + symbolic framework for workforce skill-gap detection and training recommendation. LLMs annotate job ads, résumés and course descriptions with ESCO taxonomy concepts; graph-based disambiguation maps free-form outputs to standard ESCO concepts; a logic-based recommendation engine ranks training offers by skill gap and labour-market criteria ("search as learning").

**Key results:**
- DLLM (disambiguated LLM) vs fine-tuned Sentence-BERT: accuracy on the **35 most frequent skills 0.686 vs 0.670**; exact-match skill accuracy **0.872 vs 0.867**. s-BERT produces about 38 annotations per document vs 15 for DLLM.
- User validation (161 skill extractions, 15 documents): DLLM **recall 72.60%**, **precision 32.92%**. Main errors: over-extraction of generic skills and wrong-domain ESCO mappings.
- Expert assessment: strong inter-evaluator agreement in **85.9%** of cases; of the algorithm's Top-2 recommendations, **67%** were judged truly relevant.

**SEO relevance — none.** This is labour-market NLP and recommender systems. It does not touch web search visibility, rankings, AI citations, local business or content marketing. Filed through @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — author-reported. Small gold standard (35 job offers manually validated); low precision is acknowledged; expert panel is four HR specialists.

## Snippets

> "For the top 35 most frequent skills, the DLLM achieved an accuracy of 0.686, slightly higher than s-BERT’s 0.670." [Source: arxiv-2612.24647-a-framework-for-skill-gap-detection-and-training.pdf p.17]

> "the DLLM achieved a Recall of 72.60%, demonstrating its ability to find the vast majority of terms required by the users." [Source: arxiv-2612.24647-a-framework-for-skill-gap-detection-and-training.pdf p.18]

> "Experts agreed strongly (Full + High + Medium) in 85.9% (31.5% + 34.6% + 19.8%) of cases." [Source: arxiv-2612.24647-a-framework-for-skill-gap-detection-and-training.pdf p.19]

## Dead Ends

**No SEO link.** Workforce skill-gap NLP and training recommendation. No SERP, crawl, ranking or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
