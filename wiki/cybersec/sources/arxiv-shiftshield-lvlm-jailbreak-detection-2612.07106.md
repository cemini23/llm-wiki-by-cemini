---
title: "ShiftShield — detecting LVLM jailbreaks by monitoring perception-to-decision safety dynamics (2612.07106)"
type: source
related:
  - concepts/unguided-redteam-vs-stagewise-detection.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - sources/arxiv-unguided-automatic-jailbreaking-2612.11264.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ShiftShield: Detecting Jailbreak Attacks against Large Vision-Language Models via Monitoring Perception-to-Decision Safety Dynamics |
| Authors | Hongyi Li, Chu Wang, Yang Yang, Chengxuan Zhou, Yufei Wang, Xinrui Yang, Jiawei Ye, Jie Wu (Fudan; China UnionPay) |
| arXiv | 2612.07106v1 [cs.CR] |
| Posted | 2026-12-04 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.07106-shiftshield-detecting-jailbreak-attacks-against.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 15 |

## Narrative

The question is why a vision-language model complies with a jailbreak and refuses the same harmful request without the jailbreak. The paper answers with an internal mechanism, then builds a detector on that mechanism.

**The mechanism.** A normal harmful input moves through four stages. Risk starts distributed, becomes global, then produces a component-wise refusal tendency, then a layer-wise refusal tendency. A jailbreak weakens one or more stages and shifts the final decision toward affirmation. The authors build a shared risk direction across modality settings to score each stage. [Source: arxiv-2612.07106 §1]

The defensive claim is that the attack does not delete the safety process. It attenuates it. A detector that watches the stage progression has more to work with than a detector that watches only the final output.

**The detector.** ShiftShield reads safety features from informative layers and components. A local detector catches salient single-stage shifts. A joint detector catches coordinated cross-stage shifts. The target model is not modified or retrained. Thresholds are calibrated on a distribution, not learned as a logistic regression or MLP. [Source: arxiv-2612.07106 §5.3]

**Results on four LVLMs.** Average ASR falls by 18.8 to 36.9 percentage points. On Qwen2.5-VL the text average goes 36.7% to 1.3% and the multimodal average 41.6% to 9.0%. On Qwen3-VL it goes 11.4% to 4.2% multimodal. On LLaVA-OV-2 it goes 43.0% to 16.2%. The multimodal average is the weaker side on every model. [Source: arxiv-2612.07106 Table 2]

**Ablation.** Removing the joint detector raises text ASR from 2.0% to 32.2% on Qwen3-VL. Removing the local detector raises the over-refusal rate by 1.2 points with little ASR change. Replacing the calibrated thresholds with a logistic regression or MLP raises over-refusal to 15.0% and 47.5%. The distribution-calibrated threshold is what generalizes to unseen benign data. [Source: arxiv-2612.07106 Table 4]

**Cost.** Detection takes 0.23 s per sample on HarmBench and 0.90 s on MMSafetyBench for Qwen3-VL. LLaVAGuard takes about 5 s on the same multimodal inputs. [Source: arxiv-2612.07106 Table 3]

**Limits.** The detector is white-box. It needs internal activations from informative layers. A closed weighted API target cannot run it. The paper does not test an adaptive attacker that knows the detector exists. [OPEN QUESTION 2026-12-08 — adaptive-attacker robustness is not measured]

## Snippets

> "Our analysis reveals that original harmful inputs progress from distributed to global risk, followed by component-wise and ultimately layer-wise refusal tendencies, whereas jailbreak inputs weaken one or more stages and shift the final decision toward affirmation."
[Source: arxiv-2612.07106 abstract]

## Dead Ends

- Reading a high blocked count as good defence. ShiftShield's margin over a threshold-free classifier comes mostly from not over-refusing benign inputs. A guard that blocks everything scores well on ASR and fails the utility side. [Source: arxiv-2612.07106 Table 4]
