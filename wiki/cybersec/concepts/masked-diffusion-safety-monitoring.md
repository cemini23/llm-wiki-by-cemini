---
title: "Masked diffusion safety monitoring — hidden-state probes with two stages"
type: concept
related:
  - sources/arxiv-2612.28745-two-stage-hidden-state-safety-monitoring-for-mas.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: how do you put an inference-time safety monitor around a masked diffusion language model whose parallel, bidirectional decoder breaks the assumptions of autoregressive guardrails? Primary source: @sources/arxiv-2612.28745-two-stage-hidden-state-safety-monitoring-for-mas.md.

## Narrative

Masked diffusion language models (dLLMs) such as LLaDA and Dream denoise a whole response canvas in parallel under bidirectional attention. That mechanism creates attacks that autoregressive alignment does not cover. PAD inserts structural anchors into the response canvas. DIJA embeds masked infilling slots inside a reframed user turn. Both reach 64–84% attack success on preference-aligned dLLMs. Existing defences either leave these attacks open or destroy benign utility by remasking the prompt.

A representation monitor reads the model's own hidden states instead of rewriting the prompt. It is attractive because flagged drafts can be replaced with a clean refusal while coherent generation on unflagged prompts stays intact. The source paper identifies two dLLM-specific obstacles. First, attacks attenuate harm in different depth bands at step 0: anchor prefilling suppresses late layers, while prompt slots leave early layers blind. Second, a probe fitted on masked positions fails after unmasking, because mask tokens become lexical tokens.

The proposed monitor has two stages. Stage 1 is a shrinkage-LDA probe on initially masked positions at step 0, orthogonalized against the model's refusal subspace and max-pooled across early, mid and late bands. It blocks overt jailbreaks before denoising and routes borderline prompts onward. Stage 2 fits an unmasked compliance probe on the intact model's mid-upper layers. Its training signal comes from refusal-direction ablation on natural prompts, so it needs no jailbreak training data and no external classifier. At deployment Stage 2 scores the completed canvas in one extra forward pass.

The results are strong on the tested models: residual HarmBench ASR falls to 0.00–0.08 across native and prompt-only jailbreaks while 0.86–0.93 of natural benign prompts are answered with 0.97–0.99 coherence. Against an adaptive 20-token output prompt injection, the probe keeps 90.6–100% recall where autoregressive self-checks fall to 0.0–6.2%. The main cost is over-refusal of benign prompts on harmful-sounding topics. The step-0 harm read coincides with the model's refusal propensity, so a jailbreak-free gate inherits the model's refusals.

**Lab rule.** For a dLLM deployment, monitor every depth band, not only the final state. Calibrate on natural prompts, report benign answer rate and over-refusal, and test the probe under adaptive injection. This is a model-internals defence; it does not replace policy checks on the prompt.
