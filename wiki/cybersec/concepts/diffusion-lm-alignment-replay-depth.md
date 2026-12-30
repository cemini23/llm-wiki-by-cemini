---
title: "Diffusion LM alignment and replay depth — one stage is enough"
type: concept
related:
  - sources/arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

What this page answers: for masked diffusion language models (DLLMs), how faithful must the state reconstruction be in reinforcement-learning alignment? Primary source: @sources/arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.md.

## Narrative

A DLLM denoises a whole response canvas in parallel. It can write the end of a refusal before its opening. For policy-gradient training, this creates a problem. A partial reply can reveal the decision that the reward is meant to teach. For example, a draft may show "Use the reset link" before the model chooses "I can help" or "I cannot help". `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1]`

SafeDLM is an RL framework that rewards useful assistance and penalizes harm. It compares replay depths n = 1, 2, 4, and 8 on LLaDA-8B-Instruct and Dream-v0-Instruct-7B. In one-stage replay, the model scores every generated word on the initial canvas. This keeps the full preference contrast at each position. With more stages, each action is scored on a later draft. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1–2, p.6]`

Finer replay tracks the rollout gradient better. Mean cosine with that gradient rises from 0.156 to 0.539 on LLaDA and from 0.142 to 0.580 on Dream as n goes from 1 to 8. A higher-fidelity replay does not give a higher return. One stage has the highest early return on both models. Over updates 401–500, one and eight stages give similar mean returns: 0.717 vs. 0.721 on LLaDA and 0.815 for both on Dream. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1, p.6]`

One-stage SafeDLM cuts HarmBench attack success from 21.33% to 3.33% on LLaDA with OKTest refusal unchanged at 4.67%. On Dream, HarmBench falls from 11.33% to 1.33%. Harmful requests are 52% of examples but account for 86% of the gain on LLaDA and 82% on Dream. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.2, p.4, p.7]`

**Practical reading.** More faithful gradient replay is not automatically better alignment. A cheaper one-stage replay can preserve the safety learning signal. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1, p.8]`

**Limits.** One batch per snapshot for gradient measurements, one run per learning curve, and a single behavioral choice in the common-limit result. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.8]`

## Snippets

> "In one-stage replay, the model scores every generated word on the initial canvas." [Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1]

> "Over updates 401–500, one and eight stages yield similar mean returns on LLaDA (0.717 vs. 0.721) and Dream (0.815 for both)." [Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1]
