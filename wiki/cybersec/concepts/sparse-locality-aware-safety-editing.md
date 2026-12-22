---
title: "Sparse locality-aware safety editing — text refusal and visual refusal are different neurons"
type: concept
related:
  - sources/arxiv-slae-sparse-locality-aware-editing-2612.05336.md
  - concepts/recognition-refusal-gap.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/conditional-safety-adapter-routing.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - sources/arxiv-2612.25035-agnosia-removing-harmful-visual-concepts-from-vl.md
maturity: draft
updated: 2026-12-22
---

## Raw Concept

The question this page answers: **where do multimodal models keep the refusal behaviour for harm that is only visible in the image, and can it be edited without breaking other capabilities?** Primary source: @sources/arxiv-slae-sparse-locality-aware-editing-2612.05336.md.

## Narrative

A multimodal model can reject an explicitly harmful text request and comply when the same intent arrives as an image with neutral wording. VLSBench calls this Visual Leakless Safety: the text alone is benign, and the joint image-text meaning is unsafe.

SLAE localises the failure. Sparse MLP neurons that support visually grounded refusal overlap only weakly with the neurons that support text-triggered refusal. The ablation makes the point sharply. Editing only the text-harm neurons leaves VLS rejection at 1.5%. Editing only the leaked-text neurons leaves 2.0%. The behaviours are separable at the parameter level.

The method then edits the right neurons. It contrasts each neuron's contribution to compliance against its contribution to refusal, keeps the per-case top-k, and ranks by recurrence across cases. It excludes neurons that recur in benign visual grounding, learns sparse offsets for their down-projection columns, and merges the offsets into the weights. Inference is unchanged.

### Results

| Model | VLS reject, base | VLS reject, SLAE | Benign MMKE preserved |
|-------|------------------|------------------|-----------------------|
| LLaVA-1.5-7B | 1.4% | 98.3% | 94.4% |
| Qwen3-VL-8B | 3.8% | 97.7% | 94.7% |
| MiniGPT-4 | 2.4% | 94.1% | 94.0% |

The cross-backbone range for prompt defences on VLS is 14.1 to 17.1 points, and their capability preservation is 64 to 82% MMKE. SLAE stays inside a 4.2-point band.

Two ablations carry the design lesson. Removing the benign-neuron exclusion keeps rejection high and drops MMKE to 83.7%. Removing the benign loss drops MMKE to 50.3%. Layer-wise selection with k=16 beats a global budget; global selection concentrates over 70% of edits in one LLaVA layer and produces degenerate repetitions in 42% of responses.

### Why it belongs in a security wiki

Three reasons.

1. **Measurement.** A text-side refusal rate does not predict multimodal refusal. Any guardrail metric that samples only text is blind to this class.
2. **Mechanism.** The recognition-refusal gap has a concrete substrate here: recognition in one neuron set, refusal in another. Related: @concepts/recognition-refusal-gap.md.
3. **Model intake.** For an operator who deploys open-weight multimodal models, this is a post-training edit with published numbers, not a prompt. It belongs next to adapter routing (@concepts/conditional-safety-adapter-routing.md) in the option set.

### Limits

Three backbones, one benchmark family, and a keyword-matched refusal metric with an LLM-judge harm score. The refusal metric rewards a refusal prefix, so it does not measure whether the model understood the image. The method needs a benign capability set and a per-model refusal prefix. Cost of the edit and behaviour under later fine-tuning are not reported.
