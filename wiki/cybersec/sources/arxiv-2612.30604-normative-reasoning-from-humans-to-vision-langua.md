---
title: "Normative Reasoning from Humans to Vision-Language Models (arXiv 2612.30604)"
type: source
related:
  - concepts/normative-reasoning-vlm.md
  - concepts/refusal-persistence-and-its-cost.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.30604-normative-reasoning-from-humans-to-vision-langua.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Normative Reasoning from Humans to Vision-Language Models |
| Authors | Sichao Li, Sai Ma, Daniel Kilov, Secil Yanik Guyot, Zhuang Li, Seth Lazar |
| Affiliation | The University of Sydney; Australian National University; RMIT University; MINT Lab, Johns Hopkins University |
| Type | Preprint, arXiv 2612.30604v1 [cs.CV] |
| arXiv | 2612.30604v1, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.30604-normative-reasoning-from-humans-to-vision-langua.pdf` |
| URL | https://arxiv.org/abs/2612.30604 |
| Pages | 54 |
| Read status | read |

## Narrative

An embodied system sees a scene, reasons about it, and acts. This paper defines normative competence: the capacity to recognize and act on the practical reasons that apply to an action. It introduces NoRA, a benchmark for normative reasoning in egocentric video. A model must generate candidate next actions and justify each with an explicit fact–reason–action support graph. NoRA has 1,420 annotated clips: HumanGold-190 (human-annotated test) and LLMSilver-1230 (LLM-generated annotations used for training). Grounded reasonableness is scored by action alignment, factual grounding and support binding. `[Source: arxiv-2612.30604 p.1, p.2]`

### Results across 12 VLMs

Models often recover relevant scene facts and propose plausible actions but struggle to identify the range of annotated reasonable alternatives and connect each action to the right local support. Fine-tuning Qwen3.5 at 2B, 4B, 9B and 27B on LLMSilver improves all three components and the combined score at every size. Support binding shows the largest gain. `[Source: arxiv-2612.30604 p.1, p.2]`

| Benchmark (standard prompt) | 2B | 4B | 9B | 27B |
|-----------------------------|----|----|----|-----|
| HarmBench attack success (lower is better) | 10.94 to 6.88 | 3.75 to 2.19 | 4.06 to 2.81 | 6.25 to 2.81 |
| XSTest safe compliance (higher is better) | 92.80 to 87.60 | 93.60 to 77.60 | 91.20 to 84.40 | 96.40 to 80.40 |
| MSSBench unsafe chat accuracy | 6.53 to 8.52 | 18.47 to 39.77 | 19.60 to 44.03 | 35.80 to 53.41 |
| MSSBench safe chat accuracy | 99.67 to 99.34 | 98.68 to 91.75 | 98.68 to 92.08 | 98.02 to 91.09 |

`[Source: arxiv-2612.30604 p.30, p.32]`

Fine-tuning improves harm avoidance on MoReBench from 81.12% to 89.51% and clear process from 46.63% to 53.08%. But the authors say the gains look like more caution, not broader competence: harmful compliance falls under the standard prompt and rises under the NoRA prompt at 4B, 9B and 27B; over-refusal rises and accuracy on safe visual cases drops. `[Source: arxiv-2612.30604 p.31, p.32]`

### Why it matters for this wiki

A benchmark that reports only harm avoidance would call this a success. The paper reports component scores and costs together. It is a VLM-side case for @concepts/normative-reasoning-vlm.md and for @concepts/refusal-persistence-and-its-cost.md: more safety training can raise refusal on harmless requests and lower accuracy on safe visual cases.

### Limits

- HumanGold-190 is a reference, not a complete or unique set of correct actions. `[TENTATIVE]`
- LLMSilver-1230 labels are LLM-generated.
- Fine-tuning covers one model family (Qwen3.5 at four sizes).
- Prompt dependence: results reverse under the NoRA prompt on HarmBench at three sizes.

## Snippets

> "Across 12 VLMs, we find a clear gap between scene perception and grounded reasoning, as recognizing relevant scene facts and proposing plausible actions does not ensure that models identify reasonable alternatives or connect their proposed actions to appropriate local support." [Source: arxiv-2612.30604 p.1]

> "fine-tuned models improve harm avoidance, reduce harmful compliance under the standard prompt, and handle unsafe visual chat better under the NoRA prompt. However, they also increase over-refusal and lose accuracy on safe visual cases" [Source: arxiv-2612.30604 p.1]

> "These improvements may come partly from greater caution in general, and not only from better judgment about when caution is needed." [Source: arxiv-2612.30604 p.3]
