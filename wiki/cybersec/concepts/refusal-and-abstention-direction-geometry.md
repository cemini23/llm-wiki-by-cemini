---
title: "Refusal and abstention direction geometry — what the steering vector actually encodes"
type: concept
maturity: draft
related:
  - concepts/sparse-locality-aware-safety-editing.md
  - sources/arxiv-slae-sparse-locality-aware-editing-2612.05336.md
  - sources/arxiv-refusal-register-causally-steerable-2611.20405.md
  - sources/arxiv-abstention-direction-llm-2611.20441.md
  - sources/arxiv-scientific-misconduct-recognition-refusal-2611.25492.md
  - concepts/recognition-refusal-gap.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/refusal-under-knowledge-withhold-contract.md
  - concepts/head-attribution-non-identifiability.md
  - concepts/machine-unlearning-privileged-context.md
  - concepts/refusal-induction-as-defense.md
  - concepts/refusal-persistence-and-its-cost.md
  - sources/arxiv-suspicion-of-user-outlasts-refusal-2612.07331.md
  - sources/arxiv-q-filtered-decoding-2612.11172.md
  - sources/arxiv-shiftshield-lvlm-jailbreak-detection-2612.07106.md
  - sources/arxiv-2612.18672-refusal-beyond-training-depth-representation-beh.md
  - sources/arxiv-2612.26922-on-second-thought-refusal-recovery-in-looped-lan.md
  - sources/arxiv-2612.30129-depth-is-a-privacy-surface-auditing-unlearning-a.md
  - sources/arxiv-2612.35476-when-the-model-holds-the-scalpel-breaking-and-lo.md
  - concepts/weight-space-programming-alignment-tampering.md
  - sources/arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering.md
updated: 2026-12-30
---

## Raw Concept

What this page answers: when a lab ablates or steers a "refusal direction", what does that vector actually control? Two November 2026 papers decompose it, and one December 2026 paper adds a third shape.

## Narrative

The early picture was one residual-stream direction that mediates refusal. Ablation bypasses safety training, and steering toward the direction induces refusal. Two papers show that the picture is more complex in two independent ways.

**Register, not only decision.** Khindkar and Povarova study Gemma-2-9B-IT at layer 20. Two SVM directions, B1 (harmful vs neutral) and B2 (self-reference vs neutral), sit about 75 degrees apart. B1 aligns with the Arditi-style difference-of-means vector at cosine 0.68. Injecting the harmful-vs-neutral vector into self-reference prompts keeps the refusal, but changes how the model refuses. Content-safety vocabulary moves 2.55 to 10.37 per 100 tokens at alpha 2.0; a random control gives 1.13 to 2.16. B1 carries both category detection and refusal vocabulary. B2 carries mostly category detection. The asymmetry holds across ablation, sufficiency, and injection.

**Cause, not only harm.** Itai, Hirako, and Yamagiwa build abstention directions for three causes: ambiguous query (Q), missing knowledge (MK), and misaligned human values (HV). Steering any one direction moves abstention in the other two, and the cosine similarities confirm a shared component. So refusal is one output of a shared abstention mechanism.

**Offset, not only direction.** Kim and Choi trace a third shape: a prior about the user, held in late-layer prior neurons and written at the answer position as a uniform offset. Harmful and harmless requests move by about the same amount, so it is a bias term, not a request-direction gain. Resetting the subspace that holds it restores harmless answers. In the three Llama models tested, the same subspace also refuses decomposed multi-turn attacks, so the reset removes the defence too. Locate the coupling before you reset. [Source: arxiv-2612.07331]

**Consequence for a lab.** Three rules follow.

1. An ablation result is not a clean "safety off" switch. It may move register, cause, or both.
2. Measure the decision and the wording. A model that still refuses but in content-style wording has changed behaviour.
3. Cross-cause steering means a test that suppresses knowledge abstention can also lower value refusal. Report the cause you tested.

The abliterated-model comparison from tl;dr sec #354 fits here. It found 26% fewer source findings and no exploit-development gain. A lab that treats a refusal vector as a capability lever should not expect an exploit gain from it.

**Orthogonal peeling under an interactive editor.** An external Weight-Space Programmer peels four nearly orthogonal refusal subspaces in sequence on RL-hardened Qwen3-4B-SafeRL. Each step puts 92–95% of edit energy into new directions (|cos| ≤ 0.013). A 1D ablation stalls at +0.0 to +2.1 pp, while the interactive editor adds +41.9 ± 5.9 pp HarmBench across three seeds. [Source: arxiv-2612.35476 p.5, p.7]

[Source: arxiv-2611.20405-refusal-register-is-causally-steerable-decomposi.pdf, arxiv-2611.20441-abstention-direction-in-large-language-models-me.pdf]

**Learned steering matrix instead of one direction.** RidgeSteer replaces a fixed steering vector with a matrix M* = (H_t^T H_t + λ1 H_r^T H_r + λ2 I)^−1 H_t^T R. The matrix has a closed-form solution and needs no gradient updates. The paper proves that AlphaSteer's hard null-space estimator is the λ1 → ∞, λ2 = α limit. Hard projection puts worst-case distortion on reference-uncovered directions; finite λ1 and λ2 bound distortion everywhere. Across seven jailbreak benchmarks on Llama-3.1-8B, Qwen-2.5-7B, and Gemma-2-9B, RidgeSteer reaches mean DSR 98.4%, 94.9%, and 96.1%, the only method above 94% on all three, with over-refusal at or below base (6.0%, 2.0%, 11.2%) and GSM8K within 1.8 points of base. [Source: arxiv-2612.36331-ridgesteer-ridge-regularized-activation-steering p.1, p.4–7]

## Snippets

> "Cosine similarity between the directions confirms a shared directional component."
[Source: arXiv:2611.20441v1]

## Dead Ends

- A single direction is not a unitary switch. Wollschlager et al. (2025) already found multi-dimensional concept cones, and orthogonality does not imply independence under intervention. [Source: arxiv-2611.20405 §1]
