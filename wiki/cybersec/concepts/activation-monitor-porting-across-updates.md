---
title: "Activation monitor porting across model updates — archive the scores"
type: concept
related:
  - sources/arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

What this page answers: how do you keep an activation-based safety monitor working after the monitored model is fine-tuned or edited, when the original weights, activations, and labels are gone? Primary source: @sources/arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.md.

## Narrative

An activation monitor is a logistic probe on hidden states. It scores each prompt for harmfulness. Deployment updates change those hidden states. The frozen probe then gives poor scores or wrong alerts, and it can keep doing so without any visible error. In one public refusal-direction edit of Llama-3-8B, WildJailbreak detection fell from 51% to 0% at the original threshold, and AUROC fell from 0.89 to 0.43. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1–2]`

Archive Porting (ArcPort) uses routine monitoring output as the transfer signal. During operation, the monitor already gives one score per prompt. ArcPort stores each prompt with that scalar from the old monitor. It then fits a ridge readout at each candidate layer of the updated model and selects the layer by leave-one-out error on the archived scores. It calibrates the alert threshold by matching the old alert rate on unlabeled prompts. The archive needs no labels, no old model, and no old activation vectors. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1–3]`

The evaluation covers 39 updates of eight Llama, Gemma, and Qwen models (7–70B): 12 public fine-tunes, 12 public refusal-direction edits, and 15 controlled interventions. Across six leave-one-benchmark-out folds, ArcPort reaches mean AUROC 0.870 after fine-tuning (frozen 0.820) and 0.858 after refusal-direction edits (frozen 0.633, realignment and label retraining 0.809). The gain after editing comes from a better readout layer. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.3–4]`

**Operational rule.** Log the prompt and the monitor score in production. Retain the archive across model updates. Match the old alert rate on unlabeled prompts after transfer; the old numeric threshold is not safe to reuse. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.5]`

**Limits.** The main evidence uses linear probes on open-weight models from 7B to 70B. Transfer needs an archive exists. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1, p.3]`

## Snippets

> "We introduce Archive Porting (ArcPort), which uses logged prompts and their scores, without the original model or its activations, to select a layer and train a monitor." [Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1]

> "Retaining scores generated during routine monitoring can thus remove the need to keep the original model, its activations or labels for transfer." [Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1]
