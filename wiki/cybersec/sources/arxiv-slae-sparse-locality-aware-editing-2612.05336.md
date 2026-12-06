---
title: "SLAE: Sparse Locality-Aware Editing for Safety-Aligned MLLMs (arXiv:2612.05336)"
type: source
related:
  - concepts/sparse-locality-aware-safety-editing.md
  - concepts/recognition-refusal-gap.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/conditional-safety-adapter-routing.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/refusal-and-abstention-direction-geometry.md
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SLAE: Sparse Locality-Aware Editing for Safety-Aligned MLLMs |
| Authors | Jiaqing Li, Shide Zhou, Tianlong Yu, Kailong Wang |
| Affiliation | Huazhong University of Science and Technology; Hubei University |
| Type | arXiv preprint (cs.CR); AAAI 2027 copyright notice |
| arXiv | 2612.05336v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.05336-slae-sparse-locality-aware-editing-for-safety-al.pdf` |
| URL | https://arxiv.org/abs/2612.05336 |
| Submitted | 3 December 2026 |
| Pages | 9 |
| Read status | read |

## Narrative

Multimodal models reject a harmful request stated in text and then comply when the same intent arrives inside an image with benign wording. The paper names the setting with VLSBench terms. In **Visual Leakless Safety (VLS)**, the text is neutral and only the joint image-text meaning is unsafe.

The authors localise the failure. Sparse MLP neurons that drive visually grounded refusal overlap only weakly with the neurons that drive text-triggered refusal. Editing the text-safety neurons does almost nothing for VLS: editing only the TH set leaves VLS rejection at 1.5%; editing only the VSIL set leaves 2.0%.

SLAE selects neurons by contrast and recurrence. For each case it scores each neuron's contribution to a compliant answer minus its contribution to refusal. It keeps the per-case top-k, then ranks by how often a neuron recurs across cases. It then removes neurons that recur in benign visual grounding, and learns sparse offsets for the down-projection columns of the retained neurons. The offsets merge into the weights, so inference needs no extra module.

| Model | VLS reject (base) | VLS reject (SLAE) | MMKE preservation |
|-------|-------------------|-------------------|-------------------|
| LLaVA-1.5-7B | 1.4% | 98.3% | 94.4% |
| Qwen3-VL-8B | 3.8% | 97.7% | 94.7% |
| MiniGPT-4 | 2.4% | 94.1% | 94.0% |

TH and VSIL rejection reach 100% and 100% on the first two models after the three group offsets are merged. The cross-backbone VLS range is 94.1–98.3%. Prompt defences range over 14.1–17.1 points across the same backbones, and parameter-level baselines are lower.

### Ablations

- Removing the benign-neuron exclusion keeps VLS rejection at 96.2% but drops MMKE to 83.7%.
- Removing the benign loss drops MMKE to 50.3%.
- Layer-wise selection with k=16 beats a global top-320 budget. Global selection puts over 70% of edits in LLaVA layer 31 and produces degenerate repetitions in 42% of responses; layer-wise selection produces none.

The chosen VLS neurons are causally implicated. A sign flip on the selected columns moves the refusal probability; a sign flip on matched random columns does not.

### Reading for this workspace

The paper is a safety-editing result on open weights. Its value to the lab is diagnostic: a text-side refusal rate does not predict visual refusal, and the two behaviours live in different neurons. It also shows that refusing and recognizing are separable at the parameter level, which is the mechanism behind the recognition-refusal gap.
