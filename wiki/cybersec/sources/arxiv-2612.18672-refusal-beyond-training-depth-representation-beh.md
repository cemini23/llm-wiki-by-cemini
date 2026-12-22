---
title: "Refusal Beyond Training Depth: Representation–Behavior Dissociation in Looped Language Models (arXiv 2612.18672)"
type: source
related:
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/low-asr-is-not-refusal.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.18672-refusal-beyond-training-depth-representation-beh.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Refusal Beyond Training Depth: Representation–Behavior Dissociation in Looped Language Models |
| Authors | Mohan Wang, Yanran Li, Fengxiang He, Fengshuo Liu, Jing Wang, Atsushi Suzuki, Xiaosong Yang, Jian Jun Zhang, Lu Yin |
| Affiliation | Shanghai UnitaryLab Quantum Technology; University of Bedfordshire; University of Edinburgh; Imperial College London; University of Greenwich; University of Hong Kong; Bournemouth University; University of Surrey |
| Type | Preprint, arXiv 2612.18672v1 [cs.LG] |
| arXiv | 2612.18672v1, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.18672-refusal-beyond-training-depth-representation-beh.pdf` |
| URL | https://arxiv.org/abs/2612.18672 |
| Pages | 36 |
| Read status | read |

## Narrative

Looped language models reuse one block of weights for each loop step. Inference depth is therefore a free knob. This paper tests whether safety alignment survives depth extrapolation, where the loop count T is above the training depth T_train. It studies native looped Ouro models and dense models converted to looped form, across five model families.

### The dissociation

Refusal information is a low-dimensional linear direction in the residual stream. That information stays linearly decodable at depths where refusal behaviour has failed. In Ouro-1.4B at T = 24, attack success is 6% or less, but generation failure D is 96.5% and effective refusal Q is 7.5% while raw refusal R is 72%. The low ASR is an artefact of degenerate text, not a sign of safe refusal. `[Source: arxiv-2612.18672 p.1, p.2]`

| Measurement | Value |
|-------------|-------|
| Harmful/benign separability vs MMLU option correctness | 0.910 to 0.556 refitted linear AUC |
| Ouro-1.4B at T = 16 | harmful vs benign AUC 0.929, but predicting effective refusal AUROC 0.407 (projection) and 0.460 (first-token log-odds) |
| Readout alignment to frozen refusal axis | cos 0.97 at T = 4, 0.10 at T = 24, 0.07 at T = 32 |
| Mean projection retained at T = 24 | 2.9% in Ouro-1.4B; 84.5% in Ouro-2.6B |
| Final-loop release | refusal AUC recovers 0.5383 to 0.9938; effective refusal 14.5% vs 60.0% baseline, 23.5% of the gap |
| SafeLoop gain | +29 percentage points effective refusal in Ouro-1.4B at six times training depth |

`[Source: arxiv-2612.18672 p.1, p.10, p.11]`

### Mechanisms and intervention

Two mechanisms are proposed. First, the readout frame rotates before linear information collapses. Second, the refusal coordinate and its orthogonal complement couple in both directions: after a single-loop erasure the signal repairs within one loop, but repeated suppression distorts the orthogonal state. Restoring the final-loop coordinate therefore recovers readability, not behaviour. SafeLoop is a training-free, input-adaptive 1-D anchoring correction at each loop. It helps when the frame rotates or the coordinate drifts while generation stays intact. Gains shrink in converted Qwen, Gemma and Llama models, and it can increase over-refusal. `[Source: arxiv-2612.18672 p.1, p.2, p.3]`

### Why it matters for this wiki

This paper extends @concepts/refusal-and-abstention-direction-geometry.md to recurrent depth. A linear refusal probe is not proof of refusal behaviour. It is direct evidence for @concepts/low-asr-is-not-refusal.md: at depth, low ASR coexists with 96.5% generation failure. The depth knob is also an evaluation variable, not only a compute setting.

### Limits

- Author-run evaluation on a small set of looped models and converted checkpoints. `[TENTATIVE]`
- SafeLoop uses a shallow reference state and a chosen β; over-refusal cost is reported, not fully bounded.
- The 1-D refusal-direction account follows prior work and may not cover multi-dimensional concept cones.

## Snippets

> "information distinguishing harmful from benign requests can remain linearly decodable even when coherent refusal breaks down, with generation degeneration masking behavioral failure behind low attack success rates." [Source: arxiv-2612.18672 p.1]

> "deep in Ouro-1.4B, ASRs of 6% or less coexist with generation failure above 90%." [Source: arxiv-2612.18672 p.2]

> "restoring linear separability at the final loop recovers less than a quarter of the lost effective refusal rate in Ouro-1.4B." [Source: arxiv-2612.18672 p.1]
