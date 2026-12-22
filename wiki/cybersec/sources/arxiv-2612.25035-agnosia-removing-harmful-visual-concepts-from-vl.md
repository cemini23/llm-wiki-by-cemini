---
title: "Agnosia: Removing Harmful Visual Concepts from VLMs without Fine-tuning (arXiv 2612.25035)"
type: source
related:
  - concepts/sparse-locality-aware-safety-editing.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.25035-agnosia-removing-harmful-visual-concepts-from-vl.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agnosia: Removing Harmful Visual Concepts from VLMs without Fine-tuning |
| Authors | Luca Zhou, Alessandro Zirilli, Donato Crisostomi, Amil Dravid, Emanuele Rodolà |
| Affiliation | Sapienza University of Rome; Independent; UC Berkeley; Paradigma |
| Type | Preprint, arXiv 2612.25035v1 [cs.CV] |
| arXiv | 2612.25035v1, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.25035-agnosia-removing-harmful-visual-concepts-from-vl.pdf` |
| URL | https://arxiv.org/abs/2612.25035 |
| Pages | 32 |
| Read status | read |

## Narrative

Refusal training tells a VLM to decline a harmful request. It does not remove the harmful concept from the image features that reach the language model, so a jailbreak or an adversarial image can bring it back. Agnosia edits the vision encoder only, in closed form, with no fine-tuning. Step 1 removes harmful text-defined directions from the visual features passed to the language model while preserving other visual information. Step 2 edits one weight matrix in each later encoder block so that the average feature of each harmful concept matches other images, weakening the concept in hidden states. `[Source: arxiv-2612.25035 p.1, p.2]`

### Results

Seven VLMs from six families, 4B to 32B, are compared at a matched capability budget: no method may lose more than 2 POPE F1 points on a development split. `[Source: arxiv-2612.25035 p.1, p.6]`

| Result | Value |
|--------|--------|
| Harmful concept mentions in neutral captions at matched budget | falls from 48–62% to 1–23% |
| Best removal baseline at same budget | still leaves 21–46% |
| Mentions under strongest of five jailbreak prompts | 14% vs 42–62% for safety instruction or refusal training |
| Comparison combinations | fewer mentions in 67 of 69; lower P(yes) in 69 of 69 |
| Combined with refusal training (PO+PD) | concept mentions 2–18% vs 29–54% |
| UnsafeBench mentions | down by a factor of 3 on Gemma 3 |

`[Source: arxiv-2612.25035 p.1, p.2, p.6, p.7]`

When the harm comes only from the image, Agnosia gives general tips rather than refusing outright. It still describes the rest of the image and answers most harmless questions. The paper reports it is the most robust on average to white-box input attacks. `[Source: arxiv-2612.25035 p.2]`

### Why it matters for this wiki

@concepts/sparse-locality-aware-safety-editing.md establishes that visual refusal and text refusal use different neurons. Agnosia attacks the other side: instead of adding refusal neurons, it removes the visual concept from the encoder. The two results share a lesson. A vision-side intervention and a language-side refusal policy cover different failure paths, and the strongest reported result stacks them.

### Limits

- Requires access to vision-encoder weights. `[TENTATIVE]`
- Capability is matched only on POPE F1 with a fixed budget rule; other capabilities are not exhausted.
- Harmful concept set and five jailbreak prompts are fixed in advance.
- Author-run evaluation across open VLMs; single preprint.

## Snippets

> "Under the strongest of five jailbreak prompts, it reduces harmful concept mentions to 14%, less than half the rate of any other defense." [Source: arxiv-2612.25035 p.1]

> "Agnosia complements refusal training by reducing mentions of targeted visual concepts while preserving the model's high refusal rate on harmful requests." [Source: arxiv-2612.25035 p.1]

> "Agnosia leaves the fewest concept mentions of any method at the same budget, on every model. Mentions in neutral captions fall from 48–62% to 1–23%." [Source: arxiv-2612.25035 p.6]
