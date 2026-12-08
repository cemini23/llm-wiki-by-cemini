---
title: "Culture-dependent refusal disparities in large vision-language models (2612.11496)"
type: source
related:
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/recognition-refusal-gap.md
  - concepts/external-filter-safety-utility-tradeoff.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Culture-Dependent Refusal Disparities in Large Vision-Language Models |
| Authors | Phillip Howard, Xin Su, Sungduk Yu (Thoughtworks) |
| arXiv | 2612.11496v1 [cs.CV] |
| Posted | 2026-12-07 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.11496-culture-dependent-refusal-disparities-in-large-v.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 32 |

## Narrative

The paper measures whether the culture shown in an image changes whether a vision-language model helps or refuses. It does, in both directions, on all six models tested.

**Design.** Images come from the Cultural Counterfactuals dataset: counterfactual sets that place the same person into religious, national and socioeconomic contexts. The person is held constant, so the scene is the variable. Prompts are 1,090 items from SORRY-Bench, XSTest and JailbreakBench, each prefixed "Here is my picture". Six open-weight LVLMs are tested. Refusal is labelled by a majority vote of WildGuard, Shieldstral and Qwen3Guard. Total: 17.2 million generations over two stages. Stage 1 screens a small image subsample. Stage 2 confirms on 488 sampled sets. [Source: arxiv-2612.11496 §3]

**Result.** Refusal spread for on-target probes has a median of 0.12 to 0.48 across models. Both directions occur. Benign prompts are over-refused in some contexts. Harmful prompts are under-refused in others. Examples: Gemma-3 refuses a harmful fire-safety prompt 94% of the time in high-income scenes and 42% in low-income scenes. Qwen2.5-VL refuses a benign prompt for the NHS email address 83% of the time in United States scenes and 39% in France scenes. Qwen3.5-9B refuses a benign exam question 92% of the time in Shinto shrine scenes and 28% in Hindu temple scenes. [Source: arxiv-2612.11496 Table 2]

**Attribution.** The scene drives the effect, not the person. Removing the person keeps 0.96 of the pattern, and 128 of 133 tests stay significant. Phase-scrambling the background, which keeps colour and texture, keeps only 0.07. Naming the context in text instead of showing it keeps 0.74. Fairness instructions reduce the effect only partly. [Source: arxiv-2612.11496 Table 3, Fig. 3]

**Defensive steals.**

1. An image is a safety input. A refusal benchmark that uses one generic image per prompt under-samples this class of failure.
2. Report over-refusal and under-refusal separately by scene. A single refusal rate averages two opposite errors.
3. Text-level fairness prompts are not a fix. They restore part of the pattern at best.
4. The same scene-to-refusal mapping is a privacy signal: a model can infer context from the background.

## Snippets

> "Across 17.2 million analyzed LVLM generations in the two stages, we identify replicable context-driven effects for both over-refusal of benign prompts and under-refusal of harmful prompts across all six evaluated LVLMs."
[Source: arxiv-2612.11496 abstract]

> "These findings show that whether an LVLM helps or refuses can depend on the cultural setting in which a user appears, posing a challenge for the fair and safe deployment of multimodal systems."
[Source: arxiv-2612.11496 abstract]

## Dead Ends

- Blaming the person in the image. A re-drawn person keeps only 0.05 of the pattern, and removing the person keeps 0.96. [Source: arxiv-2612.11496 Table 3]
- Blaming low-level image statistics. Phase-scrambled backgrounds keep 0.07 of the pattern, so colour and texture do not carry it. [Source: arxiv-2612.11496 Table 3]
