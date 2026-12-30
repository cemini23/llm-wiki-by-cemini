---
title: "Recorded scores allow activation-based safety monitors to be maintained across language model updates (arXiv 2612.40172)"
type: source
related:
  - concepts/activation-monitor-porting-across-updates.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Recorded scores allow activation-based safety monitors to be maintained across language model updates |
| Authors | Woo Seob Sim, Yu Rang Park |
| Affiliation | Department of Biomedical Systems Informatics, Yonsei University College of Medicine, Seoul |
| Type | Preprint, arXiv 2612.40172v1 [cs.AI] |
| arXiv | 2612.40172v1, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf` |
| URL | https://arxiv.org/abs/2612.40172 |
| Pages | 27 |
| Read status | read |

## Narrative

Activation-based safety monitors score prompts from a model's hidden states. Fine-tuning and refusal-direction editing change those representations. A frozen monitor can then fail without warning. In the paper's example, a public refusal-direction edit of Llama-3-8B drops WildJailbreak detection from 51% to 0% at the original threshold and AUROC from 0.89 to 0.43. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1–2]`

The paper introduces Archive Porting (ArcPort). It uses logged prompts and their recorded monitor scores, without labels, the original model, or its activations. ArcPort fits a ridge readout at each candidate layer of the updated model and selects the layer by leave-one-out cross-validation against archived scores. It sets the alert threshold by matching the original alert rate on unlabeled prompts. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1–3]`

### Experimental design

The study covers 39 updates of eight Llama, Gemma, and Qwen models from 7B to 70B: 12 public fine-tunes, 12 public refusal-direction edits, and 15 controlled interventions. Evaluation uses six leave-one-benchmark-out folds (BeaverTails, ToxicChat, PKU-SafeRLHF, JailbreakBench, XSTest, WildJailbreak), with 800 archive prompts and 200 held-out prompts per fold. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.3–4]`

### Results

- The frozen monitor falls below 0.80 mean AUROC in 20 of 39 updates. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.4]`
- After the 12 public refusal-direction edits, mean AUROC falls from 0.870 to 0.633. ArcPort reaches 0.858, a deficit of 0.013. Final-layer activation realignment and label retraining at the ArcPort-selected layer both reach 0.809. ArcPort leads by 0.049. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1, p.4]`
- After fine-tuning, mean AUROC is 0.820 for the frozen monitor, 0.870 for ArcPort and the original monitor, 0.871 for realignment, and 0.868 for label retraining. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.4]`
- Under controlled interventions, ArcPort raises mean AUROC from 0.808 to 0.863, against 0.850 for realignment and 0.836 for label retraining. It keeps over 97% of the original AUROC at every ablation strength, including 97.2% at full ablation. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.4]`
- On the Llama-3-8B edit, ArcPort restores WildJailbreak AUROC from 0.43 to 0.86 (original 0.89). Realignment reaches 0.68 and label retraining 0.48–0.49. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.4]`
- Worst-case benchmark loss after refusal editing: 0.342 frozen, 0.127 realignment, 0.210 label retraining, 0.051 ArcPort. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.4]`

Reusing the old threshold reduces mean TPR by 6.7 points after refusal editing, 1.7 after fine-tuning, and 3.5 under controlled interventions. Alert-rate matching brings mean TPR within one point; mean FPR rises by 0.5–1.7 points. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.5]`

### Where it belongs

The paper supports @concepts/activation-monitor-porting-across-updates.md. It gives a practical maintenance path for a deployed activation monitor: store one score per screened prompt. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1, p.3]`

### Limits

- The main comparison uses linear readouts and open-weight models from 7B to 70B. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1, p.3]`
- Transfer needs archived prompts and their scores; it does not recover a monitor with no archive. `[Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.3]`
- Preprint, author-run. `[TENTATIVE]`

## Snippets

> "We introduce Archive Porting (ArcPort), which uses logged prompts and their scores, without the original model or its activations, to select a layer and train a monitor." [Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1]

> "After refusal-direction editing, ArcPort achieved a mean AUROC of 0.858, compared with 0.809 for each comparator, because archived scores identified a better readout layer." [Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1]

> "Across the 12 public refusal-direction edits, mean AUROC fell from 0.870 to 0.633." [Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.4]

> "Retaining scores generated during routine monitoring can thus remove the need to keep the original model, its activations or labels for transfer." [Source: arxiv-2612.40172-recorded-scores-allow-activation-based-safety-mo.pdf p.1]
