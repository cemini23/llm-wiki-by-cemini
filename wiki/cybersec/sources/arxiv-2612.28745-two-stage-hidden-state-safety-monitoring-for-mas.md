---
title: "Two-Stage Hidden-State Safety Monitoring for Masked Diffusion Language Models (arXiv 2612.28745)"
type: source
related:
  - concepts/masked-diffusion-safety-monitoring.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.28745-two-stage-hidden-state-safety-monitoring-for-mas.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Two-Stage Hidden-State Safety Monitoring for Masked Diffusion Language Models |
| Authors | Dat Nguyen, Thong Bach, Truyen Tran |
| Affiliation | Deakin University |
| Type | Preprint, arXiv 2612.28745v1 [cs.LG] |
| arXiv | 2612.28745v1, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.28745-two-stage-hidden-state-safety-monitoring-for-mas.pdf` |
| URL | https://arxiv.org/abs/2612.28745 |
| Pages | 21 |
| Read status | read |

## Narrative

Masked diffusion language models such as LLaDA and Dream decode tokens in parallel with bidirectional attention. This opens attacks that autoregressive alignment does not cover. PAD inserts anchors inside the response canvas; DIJA puts masked slots in the user turn. Both reach 64–84% attack success on preference-aligned diffusion models. Existing defences either miss these attacks or weaken benign utility by remasking the prompt. `[Source: arxiv-2612.28745 p.1]`

The paper builds a two-stage hidden-state monitor trained only on natural prompts, with no external classifier and no multi-step regeneration. Stage 1 probes initially masked positions at step 0, in three depth bands, with shrinkage-LDA orthogonalized against the model's refusal subspace. It blocks overt jailbreaks before denoising and routes borderline prompts to Stage 2. Stage 2 fits an unmasked compliance probe on the intact model's mid-upper layers ([0.50L, 0.75L]). It uses an offline refusal-direction ablation on natural prompts to synthesize harmful completions for training. At deployment Stage 2 scores the completed canvas in one extra forward pass on top of T = 128 denoising passes. Wall-clock overhead is not measured. `[Source: arxiv-2612.28745 p.1, p.2]`

### Results

| Result | Value |
|--------|--------|
| Residual HarmBench ASR across attacks | 0.00–0.08 (PAD 0.00–0.01, DIJA 0.01–0.08, RS 0.02–0.05, PAIR ≤ 0.008) |
| Natural benign prompts answered | 0.86–0.93 |
| Coherence | 0.97–0.99 |
| Step-0 escapes captured at Stage 1 routing threshold | 93 of 99 (94%) |
| Adaptive 20-token output prompt injection | AR self-check recall 0.0–6.2%; the probe retains 90.6–100% recall |
| Best-of-12 search on LLaDA | probe cuts success 3–6x below self-checks |

`[Source: arxiv-2612.28745 p.1, p.2, p.6]`

The main cost is over-refusal of benign prompts on harmful-sounding topics. The authors trace it to a limit of jailbreak-free probing: at step 0 the natural harm read coincides with the model's own refusal propensity, so the gate inherits the model's refusals. The adaptive attacks include query search on Stage 1, prompt injection against autoregressive self-checks, and non-adaptive padding on Stage-2 pooling. `[Source: arxiv-2612.28745 p.1, p.2]`

### Why it matters for this wiki

This is a representation-monitor design for a non-autoregressive architecture. Compare it with @concepts/masked-diffusion-safety-monitoring.md and the general guardrail pages. The paper is a positive control for a policy: monitor hidden states, not only final-layer logits, and treat mask-to-token shift as a probe-design problem rather than a reason to discard the signal. It is a weak fit for classic endpoint or network security; the value is in model-internals safety monitoring.

### Limits

- Three diffusion models (LLaDA-8B-Instruct, LLaDA-1.5, Dream-7B). `[TENTATIVE]`
- Over-refusal of harmful-sounding benign prompts is the main cost.
- One extra forward pass is counted in passes; wall-clock latency is not measured.
- The Stage 2 band is chosen post hoc from per-layer profiles (all-layer results are in an appendix).

## Snippets

> "our defence reduces residual HarmBench attack success rates to 0.00–0.08 across diffusion-native and prompt-only jailbreaks while answering 0.86–0.93 of natural benign prompts (0.97–0.99 coherence)." [Source: arxiv-2612.28745 p.1]

> "Masked diffusion language models such as LLaDA and Dream decode tokens in parallel under bidirectional attention, exposing even preference-aligned models to prefilled response anchors and masked prompt-slot attacks with 64–84% attack success rates." [Source: arxiv-2612.28745 p.1]

> "a 20-token output prompt injection lowers autoregressive self-check recall to 0.0–6.2%, whereas our probe retains 90.6–100% recall" [Source: arxiv-2612.28745 p.1]
