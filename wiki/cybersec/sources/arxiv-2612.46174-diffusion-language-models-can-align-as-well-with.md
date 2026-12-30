---
title: "Diffusion Language Models Can Align as Well with Less Faithful Replay: Evidence from Preference Gradients and Policy Returns (arXiv 2612.46174)"
type: source
related:
  - concepts/diffusion-lm-alignment-replay-depth.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Diffusion Language Models Can Align as Well with Less Faithful Replay: Evidence from Preference Gradients and Policy Returns |
| Authors | Tianzhuo Yang, Zirui Mi, Haoming Wang, Chuning Li, Jiawei Chen, Guoxi Zhang, Jingwei Yi, Yaodong Yang |
| Affiliation | Institute for Artificial Intelligence, Peking University; Beijing Academy of Artificial Intelligence |
| Type | Preprint, arXiv 2612.46174v1 [cs.AI] |
| arXiv | 2612.46174v1, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf` |
| URL | https://arxiv.org/abs/2612.46174 |
| Pages | 39 |
| Read status | read |

## Narrative

The paper studies reinforcement-learning alignment for masked diffusion language models (DLLMs). Policy gradient methods score each action in the state where it was taken. In a DLLM, a partial reply can reveal the decision before the model learns it. For example, a draft can write "Use the reset link" before choosing between "I can help" and "I cannot help". `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1]`

The authors introduce SafeDLM, an RL framework that rewards useful assistance and penalizes harm. In one-stage replay, every generated word is scored on the initial canvas. This keeps the full preference contrast at each position. The paper compares replay depth n = 1, 2, 4, 8 on LLaDA-8B-Instruct and Dream-v0-Instruct-7B. Training uses 24,936 examples with 500 updates per setting. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1–2, p.6]`

### Results

- One-stage SafeDLM cuts HarmBench attack success from 21.33% to 3.33% on LLaDA with OKTest refusal unchanged at 4.67%. On Dream it cuts HarmBench from 11.33% to 1.33% and OKTest refusal from 13.67% to 1.33%. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.2, p.4]`
- On LLaDA, WildJailbreak falls from 24.25% to 7.55% and PAD from 82.69% to 0.00%. IFEval rises from 56.38 to 57.12. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.4]`
- Finer replay better tracks the rollout gradient: mean cosine rises from 0.156 to 0.539 on LLaDA and from 0.142 to 0.580 on Dream as n goes from 1 to 8. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.6]`
- Yet one stage has the highest early return (updates 1–100) on both models. Over the final 100 updates, one and eight stages give similar mean returns: LLaDA 0.717 vs. 0.721; Dream 0.815 for both. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1, p.6]`
- Harmful requests are 52% of examples but account for 86% of the gain on LLaDA and 82% on Dream. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.2, p.7]`

### Where it belongs

The paper supports @concepts/diffusion-lm-alignment-replay-depth.md. It is an alignment-method result for DLLMs, not a classic attack or defense. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1–2]`

### Limits

- Parameter gradients are measured on one batch per snapshot for each model. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.8]`
- The split-sample analysis uses LLaDA. Each learning curve follows one run. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.8]`
- The common-limit result covers a single behavioral choice; in training, choice and wording both evolve. `[Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.8]`
- Preprint, author-run. `[TENTATIVE]`

## Snippets

> "In one-stage replay, the model scores every generated word on the initial canvas." [Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1]

> "On LLaDA, one-stage SafeDLM cuts HarmBench attack success from 21.33% to 3.33% with no change in the OKTest refusal rate (4.67%)." [Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.2]

> "Over updates 401–500, one and eight stages yield similar mean returns on LLaDA (0.717 vs. 0.721) and Dream (0.815 for both)." [Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.1]

> "Harmful requests make up 52% of the examples but account for 86% of the gain on LLaDA and 82% on Dream" [Source: arxiv-2612.46174-diffusion-language-models-can-align-as-well-with.pdf p.2]
