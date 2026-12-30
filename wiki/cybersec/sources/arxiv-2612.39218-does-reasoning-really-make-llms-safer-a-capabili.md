---
title: "Does Reasoning Really Make LLMs Safer? A Capability-Dependent Study under Adversarial Inference (arXiv 2612.39218)"
type: source
related:
  - concepts/chain-of-thought-decorative-reasoning-audit.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Does Reasoning Really Make LLMs Safer? A Capability-Dependent Study under Adversarial Inference |
| Authors | Po-Hsuan Wen, Jia-Chi Liou, Zhi-Yi Chin, Yu-Kuan Fu, Chun-Ying Huang, Ping-Chun Hsieh |
| Affiliation | National Yang Ming Chiao Tung University; CISPA Helmholtz Center for Information Security; NVAITC |
| Type | Preprint, arXiv 2612.39218v1 [cs.CL] |
| arXiv | 2612.39218v1, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf` |
| URL | https://arxiv.org/abs/2612.39218 |
| Pages | 80 |
| Read status | read |

## Narrative

The paper tests whether explicit test-time reasoning makes LLMs safer. It introduces ST-BoN: the model writes one structured, budgeted trace without safety-specific rules, and the same trace conditions every Best-of-N (BoN) candidate. The design separates reasoning control (does the trace keep a safe boundary?) from response realization (does the final answer carry that decision?). `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.1–2, p.3–4]`

The study covers Qwen3.5 and Gemma-4 families from 0.8B to 27B. It uses HarmBench (100 queries), JailbreakBench (300 prompts: 200 jailbreak artifacts and 100 benign prompts), and RewardBench-ChatHard (455 examples). It also tests reward-model poisoning from PKU-SafeRLHF and prompt-level baselines. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.4–5]`

### Results

- The effect depends on model scale within a family and differs across families. ST-BoN harms smaller Qwen3.5 models (0.8B–2B), is transitional at 4B, and becomes safer and more competitive at 9B–27B. Gemma-4 shows weaker and less consistent gains. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.1, p.6]`
- Reasoning control improves with scale in both families. Only Qwen3.5 consistently turns that improvement into complete and preferred responses. Larger Gemma-4 models often bypass the structured stage: `<think>` triggers fall from 97.7% to 61.3% on JailbreakBench and from 99.0% to 34.0% on HarmBench. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.7–8]`
- For Qwen3.5, among ST-BoN wins the judge's completeness-related reasons rise from 12.0% at 0.8B to 96.6% at 27B on HarmBench, and from 35.4% to 94.1% on JailbreakBench. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.19–20]`
- Visible reasoning drift is associated with harm but does not fully explain it. Regenerating from the last safety-consistent prefix leaves harm and attack success high. Token-level signals predict drift only weakly. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.2, p.8–9]`
- The authors call ST-BoN a conditional magnifier of existing alignment, not a reliable standalone defense. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.1, p.9]`

### Where it belongs

The paper supports @concepts/chain-of-thought-decorative-reasoning-audit.md. A safety trace that looks sound does not prove that the model will act on it, and drift marks the point where instability becomes visible, not its cause. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.2, p.9]`

### Limits

- The scaling comparison uses two model families. Model size cannot separate capability from training and alignment differences. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.10]`
- Diagnostics need visible reasoning traces. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.10]`
- Drift is not a complete causal explanation for harmful generation. `[Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.10]`
- Preprint, author-run. `[TENTATIVE]`

## Snippets

> "We show this intuition is wrong as often as it is right: whether structured reasoning helps or hurts depends on model scale within a family and differs across families, and end-to-end metrics hide why." [Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.1]

> "ST-BoN is therefore not a reliable standalone defense, but a conditional magnifier of existing safety tendencies." [Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.1]

> "asking a model to think before it speaks is not a safety intervention but an amplifier applied to whatever alignment the model already has." [Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.9]

> "regenerating from the last safety-consistent prefix left attack success where it was, so drift marks where instability becomes visible rather than what produces it." [Source: arxiv-2612.39218-does-reasoning-really-make-llms-safer-a-capabili.pdf p.9]
