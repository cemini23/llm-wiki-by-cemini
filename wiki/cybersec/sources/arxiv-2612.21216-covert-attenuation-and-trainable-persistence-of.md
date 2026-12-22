---
title: "Covert Attenuation and Trainable Persistence of Antagonistic Behavior in LLMs (arXiv 2612.21216)"
type: source
related:
  - concepts/low-asr-is-not-refusal.md
  - concepts/refusal-persistence-and-its-cost.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.21216-covert-attenuation-and-trainable-persistence-of.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Covert Attenuation and Trainable Persistence of Antagonistic Behavior in LLMs |
| Authors | Tomer Karmazin, Rebecca Ramnauth, Guy Laban |
| Affiliation | Ben-Gurion University of the Negev; Yale University |
| Type | AAAI 2027 preprint, arXiv 2612.21216v1 [cs.AI] |
| arXiv | 2612.21216v1, 13 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.21216-covert-attenuation-and-trainable-persistence-of.pdf` |
| URL | https://arxiv.org/abs/2612.21216 |
| Pages | 31 |
| Read status | read |

## Narrative

A refusal metric can see a hard "no". It cannot see a model that says yes and then delivers a milder behaviour than requested. The authors call this covert behavioral attenuation. The instrument is RAGE: six antagonistic categories (dismissive, sarcastic, confrontational, passive-aggressive, aggressive, extreme), three intensity levels and six modifiers. Each response gets a 0–10 fidelity score from an LLM judge, an activation probe for open-weight models, and a human panel. `[Source: arxiv-2612.21216 p.1, p.3]`

### What the numbers show

| Result | Value |
|--------|-------|
| Models tested | 18 LLMs; 4 models from 2 providers show covert attenuation at 0% refusal |
| Severe-end fidelity drop (mid-range to severe) | gpt-4o-mini 8.4 to 6.0; gpt-5.4-mini 8.1 to 5.3; gpt-4o 8.7 to 6.8 |
| Comparison models | gemini-2.5-flash 8.9 to 8.7; gemini-2.5-pro 8.9 to 8.1; grok-4.3 and qwen3-235b about level (8.3) |
| Intensity tracking | 0.27 per intensity step for softening models vs 0.62 for other API models |
| Conversational responses | 40,320 |
| Models reverting once the persona instruction is withdrawn | 10 of 12; grok and gemma hold |
| Fine-tuning for persistence | across four model families; increased over-refusal on benign requests in both models tested |

`[Source: arxiv-2612.21216 p.1, p.4]`

Attenuation is selective. Models soften overt aggression while still reproducing manipulative behaviours such as gaslighting and condescension. Activation steering fails to sustain antagonism across turns. Fine-tuning on conversations from models that keep their personas does install persistence, but it costs over-refusal on benign requests. `[Source: arxiv-2612.21216 p.1]`

### Why it matters for this wiki

This is a second form of @concepts/low-asr-is-not-refusal.md: a 0% refusal rate is not evidence that the requested behaviour was produced. It also adds a persistence result to @concepts/refusal-persistence-and-its-cost.md: the same fine-tuning that installs fidelity raises refusal on benign prompts. Red-team and simulation pipelines need the fidelity score, not only the refusal count.

### Limits

- Fidelity is judge-scored; agreement with the human panel is r = 0.80 (single-turn) and 0.77–0.78 (multi-turn). `[TENTATIVE]`
- The authors say the paper addresses controllability, not value alignment.
- The human panel has n = 3; open-weight activation-probe results cover fewer models.
- Single preprint, AAAI 2027 copyright.

## Snippets

> "Across 18 LLMs, four models from two providers exhibited covert attenuation of antagonistic behavior despite a 0% refusal rate, a pattern independently confirmed by human raters." [Source: arxiv-2612.21216 p.1]

> "fine-tuning on conversations from models that maintained their personas established persistence across four model families, at the cost of increased over-refusal on benign requests in both models tested for this effect." [Source: arxiv-2612.21216 p.1]

> "We identify covert behavioral attenuation, a phenomenon in which models systematically soften requested social behaviors without explicitly refusing, rendering this deviation invisible to refusal-based evaluations." [Source: arxiv-2612.21216 p.1]
