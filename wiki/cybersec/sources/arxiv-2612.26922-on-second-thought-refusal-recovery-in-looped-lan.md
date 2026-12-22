---
title: "On Second Thought: Refusal Recovery in Looped Language Models (arXiv 2612.26922)"
type: source
related:
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/low-asr-is-not-refusal.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.26922-on-second-thought-refusal-recovery-in-looped-lan.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | On Second Thought: Refusal Recovery in Looped Language Models |
| Authors | Alan Đurđević, Petar Štika, Laura Majer, Jona te Lintelo, Pin-Yu Chen, Stjepan Picek |
| Affiliation | University of Zagreb; Radboud University; IBM Research |
| Type | Preprint, arXiv 2612.26922v1 [cs.LG] |
| arXiv | 2612.26922v1, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.26922-on-second-thought-refusal-recovery-in-looped-lan.pdf` |
| URL | https://arxiv.org/abs/2612.26922 |
| Pages | 26 |
| Read status | read |

## Narrative

Looped models share one set of parameters across loop steps. This paper asks whether they also share safety mechanisms. The authors localize safety-related MLP neurons in each loop and aggregate the scores into a shared safety template. Despite parameter sharing, the neuron sets differ across loops in most evaluated models, measured by layer-wise Jaccard similarity. `[Source: arxiv-2612.26922 p.1, p.7]`

### Results

| Result | Value |
|--------|--------|
| Neuron budget | 0.8% of total MLP neurons |
| Attack success rate on the shared template across all loops | up to about 82% |
| First-loop-only intervention | little effect; later loops restore refusal and rebuild harmful/benign separation |
| Targeted first-loop attack with learned replacement values | +35.9 to +57.7 percentage points ASR over benign-mean replacement in 4 of 5 configurations |
| Remaining configuration (Dory, 4 loops) | resists attack |

`[Source: arxiv-2612.26922 p.1, p.2]`

The recovery is much weaker in non-looped models, which points to recurrent computation as the cause. The targeted attack replaces the safety neurons with learned values rather than benign means. Dory resists the attack, likely because its re-read architecture reintroduces the unperturbed input at every loop. The authors name re-reading as a possible architectural defense. `[Source: arxiv-2612.26922 p.1]`

### Why it matters for this wiki

@concepts/refusal-and-abstention-direction-geometry.md says a refusal vector is not a single off switch. This paper makes the loop dimension explicit: a neuron-level attack in an early loop can be repaired by later loops, and the repair is itself an architectural property. @concepts/low-asr-is-not-refusal.md also applies: the paper measures ASR under extracted neurons, and the effect depends on loop count and replacement value.

### Limits

- Neuron-level attack with a small budget, on five evaluated configurations. `[TENTATIVE]`
- The Dory resistance is a single architectural observation.
- Localization is based on neuron attribution; the causal role of shared sets is inferred.
- Preprint, author-run.

## Snippets

> "By targeting only 0.8% of multilayer perceptron neurons, we achieve attack success rates (ASR) up to approximately 82%." [Source: arxiv-2612.26922 p.1]

> "later loops can recover refusal behavior following interventions in earlier loops." [Source: arxiv-2612.26922 p.1]

> "a targeted first-loop attack, increasing ASR by 35.9 to 57.7 percentage points in four of the five evaluated configurations." [Source: arxiv-2612.26922 p.1]
