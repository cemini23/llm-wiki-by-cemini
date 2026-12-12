---
title: "FM-Pochi-32B — a fully open IMO-medal model, weights and harness (2612.17241)"
type: source
related:
  - concepts/model-vs-harness-performance-variance.md
  - concepts/operator-model-selection.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning |
| Authors | Yi-Chia Chen, Kha Vu Chan, Manh Nguyen, Geremie Yeo, Jacob Morrison, and others |
| Organisations | Fields Model Initiative, Solvea AI, Allen Institute for AI, NII, UCL |
| arXiv | 2612.17241v1 [cs.AI] |
| Version date | 2026-12-10 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.17241-fm-pochi-32b-beyond-open-weights-with-a-fully-op.pdf` |
| Retrieved | 2026-12-12 |
| Pages | 120 |
| URL | https://arxiv.org/abs/2612.17241 |
| Website | fieldsmodel.org/fm-pochi-32b |
| Read status | skimmed (abstract, intro, openness table, pipeline section) |

## Narrative

### What it is

A 32B-parameter model built on Olmo-3.1-32B-Think. The team reports the first fully open
model to reach IMO-medal level: weights, training data, code, intermediate checkpoints,
complete reasoning traces, grading records, and a **containerised inference harness**.

Method: supervised fine-tuning, multi-agent on-policy full-vocabulary distillation, then a
proof-search procedure that generates, verifies, refines, and selects candidate solutions.

Scores, all from expert human assessment `[TENTATIVE]`:

- IMO 2026: **21/42**, full credit on problems 1, 4, and 5. Bronze threshold is 16/42.
- IMO 2025: **28/42**, silver level.
- Weights were released before the IMO 2026 exam began. The paper calls this a verifiable
  cutoff against training on the released problems.

### Why a CCC reader should care

This is a **model release**, not a harness technique. It does not change local inference
practice on its own: 32B at bf16 needs about 64 GB, and the paper gives no quantised build.

One part is genuinely relevant. The paper asks a question the workspace also asks: *does a
gain come from a better base model or from a better harness?* It answers by publishing the
two separately and scoring the pipeline in a 20-field comparison table.

In that table, FM-Pochi-32B is the only system that scores "yes" on **separation** of model
and harness. It earns 17 of 20 assessment points; the next best is 12 (GLM-5.2 with
AutoFyn) and 10 (DeepSeek V4 Pro). Systems that report higher raw scores share neither
weights, checkpoints, harness, nor proofs.

That is the transferable claim: **a harness result means little unless the harness is
published apart from the model.** Compare
`concepts/model-vs-harness-performance-variance.md`, where most harness comparisons cannot
separate the two.

### Limits

- The release is a research artifact. The authors say so directly.
- The model is tuned for Olympiad proof search, not agentic tool use. No agent benchmark is
  reported.
- The inference harness is containerised for the evaluation, not for general agent work.

## Snippets

> "Does the increase in performance come from a better base model or from an improved
> harness? Can another research group inspect the intermediate work and rerun the same
> procedure?" [Source: `arxiv-2612.17241-fm-pochi-32b-beyond-open-weights-with-a-fully-op.pdf` p.1, retrieved 2026-12-12]

> "We release model weights, intermediate checkpoints, training data and code, selected
> proofs, complete reasoning traces, grading records, and a containerized inference
> harness." [Source: same, p.1]
