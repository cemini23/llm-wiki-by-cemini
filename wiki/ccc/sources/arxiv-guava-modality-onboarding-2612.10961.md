---
title: "GUAVA — teaching a pre-trained model a modality it has never read"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - concepts/modality-onboarding-harness.md
  - concepts/agentic-robotics-harness.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | GUAVA: GUiding Adaptation to Virtually Any Modality |
| Authors | Michelle Li, Milan Ganai, Marco Pavone (Stanford University; NVIDIA) |
| arXiv | 2612.10961 [cs.LG] |
| File | `arxiv-2612.10961-guava-guiding-adaptation-to-virtually-any-modali.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.10961-guava-guiding-adaptation-to-virtually-any-modali.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 27 |
| URL | https://arxiv.org/abs/2612.10961 |
| Read status | read (abstract, introduction, results figures) |

## Narrative

Five tasks, each a different shape of unfamiliarity:

| Task | Input | Output |
|------|-------|--------|
| REASSEMBLE | Robotic force sensing over 11 s | success / no success |
| NaviTrace | Embodied navigation trajectory | score |
| emg2pose | Electromyography | 16 hand joint angles over time |
| NewYorkSmells | 32-sensor smellprint, passed to the LLM as numbers | which of 10 candidates matches |
| ClinTox | Molecular SMILES | toxic / not toxic |

Seven adaptation methods are compared against specialist baselines, from 16 labelled examples up to full datasets: in-context learning, RAG, RAG with learned retrieval, LoRA, KV-prefix tuning, RAG fine-tuning, and an **agentic harness**.

### Findings

1. **In-context methods alone give limited benefit.** The usual assumption — that a large model's general knowledge will carry a new modality — does not hold when the inputs are unfamiliar.
2. **Parametric methods and agentic harnesses give substantially stronger adaptation** across all five modalities.
3. **Scaling curves differ a lot by modality.** The paper fits learning curves and reports R² values of 0.83 (force), 0.64 (navigation), 0.89 (molecular toxicity), 0.86 (olfaction) and 0.27 (EMG-to-pose). Low R² means the curve is a poor guide to what one more annotation buys. [TENTATIVE: single paper]
4. **Representation choice matters.** The olfaction task needs the smellprint written as numbers for the language model to read at all.

## Honest assessment for ccc

This is a machine-learning paper about low-data adaptation. It is not about coding agents or harness tooling. Two of its five tasks are robotic; three are life-science or chemoinformatics.

Its one harness claim is modest but real: an **agentic harness is a competitive adaptation strategy** alongside LoRA and KV-prefix tuning, and it does not require weight updates. That is worth recording, because it puts a harness in the same comparison table as fine-tuning, which is rare.

What it does not show: that an agentic harness wins on every task, that it is cheaper, or that any of this transfers to text-based agent work. The paper's own guidance is that the method choice depends on the modality.

See `@concepts/modality-onboarding-harness.md` for the transferable frame.

## Snippets

> "in-context methods alone provide limited benefits, while parametric methods and agentic harnesses enable substantially stronger adaptation" [Source: arxiv-2612.10961-guava-guiding-adaptation-to-virtually-any-modali.pdf p.2]
