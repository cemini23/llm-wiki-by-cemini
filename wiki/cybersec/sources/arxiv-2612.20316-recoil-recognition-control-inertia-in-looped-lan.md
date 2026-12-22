---
title: "ReCoIL: Recognition–Control Inertia in Looped Language Models (arXiv 2612.20316)"
type: source
related:
  - concepts/recognition-refusal-gap.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.20316-recoil-recognition-control-inertia-in-looped-lan.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ReCoIL: Recognition–Control Inertia in Looped Language Models |
| Authors | Wang Rui |
| Affiliation | Single-author preprint (corresponding email at Tsinghua domain) |
| Type | Preprint, arXiv 2612.20316v1 [cs.CL] |
| arXiv | 2612.20316v1, 12 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.20316-recoil-recognition-control-inertia-in-looped-lan.pdf` |
| URL | https://arxiv.org/abs/2612.20316 |
| Pages | 37 |
| Read status | read |

## Narrative

Calibrated abstention means that a model stops when a required premise is missing. This paper shows that a looped model can recognize the gap and keep reasoning toward an answer. The author calls this recognition–control inertia. Recognition is local and surfaces early in the trace; control is carried by the accumulated prefix. Once the trace repeats a direction, every later position favours continuation over abstention. `[Source: arxiv-2612.20316 p.1]`

### Evidence

The model is Ouro-2.6B-Thinking (48 layers, hidden size 2048, default depth D = 4). At the commitment point the teacher model itself continues the answer with probability 0.775, and the best abstention token stays below 10^-5. The trace can name the missing premise in the first fifty tokens and still reason several hundred tokens later. `[Source: arxiv-2612.20316 p.1, p.4]`

| Result | Value |
|--------|-------|
| Five on-policy baseline configurations | zero clean abstentions |
| Teacher on 151 obviously-missing GSM8K items | 149 clean abstentions at depth 4 |
| Pre-Commitment Distillation (PCD) on training item | clean abstention, zero infinite loops |
| Clean abstention on 50 MiP paired items | 40x rise |
| MMLU maths insufficient hit-cap rate (768-token cap) | 96% to 10% |
| False abstention on held-out AbstentionBench answerable items | 2.4% |
| Depth modulation (adapter trained at depth 4) | near-zero abstention at readout depth 1; saturates at depths 2–4 |

`[Source: arxiv-2612.20316 p.1, p.2]`

### Method

PCD cuts the student's own trace at the first repeated 8-gram, splices on the teacher's refusal tail, and trains with response-only cross-entropy and an EOS-weighted termination signal. A cut-position ablation shows that cutting inside the student's own trace keeps answerable-item behaviour, while removing the student prefix raises abstention but degrades that behaviour. `[Source: arxiv-2612.20316 p.1, p.2]`

### Why it matters for this wiki

@concepts/recognition-refusal-gap.md collects cases where a model sees the harm and still complies. This paper adds an abstention version in looped reasoning: the model sees that a premise is missing, and the trace still commits. The practical rule is that supervision placed after commitment has no signal left to teach abstention. Place it before lock-in.

### Limits

- One looped model family (Ouro-2.6B-Thinking) and one training item. `[TENTATIVE]`
- The teacher's refusal is read from top-1 distribution measurements, not full-distribution KL.
- The method targets long-trace reasoning models; short-answer models fall outside scope.
- Multi-step agent evaluation is left to future work.

## Snippets

> "in our traces a model may name the missing premise within the first fifty tokens and still be reasoning several hundred tokens later, when the first repeated 8-gram appears." [Source: arxiv-2612.20316 p.1]

> "At that point the inertia is fully set – the teacher itself continues the answer at p = 0.775 while abstention tokens stay below 10−5" [Source: arxiv-2612.20316 p.1]

> "on 50 MiP paired items clean abstention on insufficient variants rises 40×, and on the MMLU maths insufficient subset the hit-cap rate falls from 96% to 10% at the 768-token cap used throughout." [Source: arxiv-2612.20316 p.1]
