---
title: "Confidence-Routed Cascades from Encoders to Large Language Models for Fast Detection of Unsafe and Jailbreak Prompts (arXiv 2612.24715)"
type: source
related:
  - concepts/external-filter-safety-utility-tradeoff.md
  - concepts/calibrated-decision-models-pentest-harness-jev.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.24715-confidence-routed-cascades-from-encoders-to-larg.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Confidence-Routed Cascades from Encoders to Large Language Models for Fast Detection of Unsafe and Jailbreak Prompts |
| Authors | Abdulazeez Mohammed, Narin Bilal, Buse Yaren Kazangirler, Alimata Olabissi, Dini Zinatou, Ammar Mohammed |
| Affiliation | Department of Computer Engineering, Karabuk University, Türkiye |
| Type | Preprint, arXiv 2612.24715v1 [cs.CR] |
| arXiv | 2612.24715v1, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.24715-confidence-routed-cascades-from-encoders-to-larg.pdf` |
| URL | https://arxiv.org/abs/2612.24715 |
| Pages | 23 |
| Read status | read |

## Narrative

A guardrail must catch harmful prompts and jailbreaks, avoid refusing safe prompts, and add little latency. The paper studies a two-stage cascade. UltraBERT-150M, an encoder fine-tuned on ToxicChat, scores every prompt locally. Only prompts whose confidence is below a validation-quantile threshold go to JEV, a closed decision model served through an API. With a 10% validation deferral budget, about 8% of ToxicChat test prompts are deferred. `[Source: arxiv-2612.24715 p.1]`

### Results

| Result | Value |
|--------|--------|
| ToxicChat F1, single encoder cascade | 83.5 |
| ToxicChat F1, ensemble cascade | 84.8 |
| UltraBERT alone / JEV alone | 79.8 / 81.0 |
| Random routing with same number of JEV calls | 79.9 (no gain) |
| Mean latency per prompt | 256.7 ms to 38.7 ms, 6.6x lower |
| JailbreakBench attack prompts (1,097, five attack methods) | encoder alone detects 61.3%; 43% deferred without retuning; detection rises to 83.2–85.9% |
| XSTest safe false-positive rate | lowest among compared systems |

`[Source: arxiv-2612.24715 p.1, p.13]`

The formal analysis says routing by validation quantiles is invariant to calibration. A cascade improves on a component's error rate exactly when it defers the region where that component errs. The deferral budget determines which model sets tail latency. Paired tests are bootstrap and McNemar with Holm correction. Random routing barely changes in-domain F1, so the gain comes from the confidence signal. On out-of-domain sets JEV alone is more accurate, and the remaining misses are confident encoder errors on adversarial-suffix attacks. `[Source: arxiv-2612.24715 p.1, p.13]`

### Why it matters for this wiki

This is an operator-grade answer to @concepts/external-filter-safety-utility-tradeoff.md: a guardrail has two error rates and a latency cost. It also connects to @concepts/calibrated-decision-models-pentest-harness-jev.md, which evaluates JEV directly. The matched random-routing control is the part to keep: a cascade gain must be attributed to the router, not to paying for more strong-model calls.

### Limits

- Prompt-only guard; responses are not inspected. `[TENTATIVE]`
- Latency is batch-1 on one machine; the paid API cost is discussed but the latency tail is the measured result.
- The encoder is a single 150M model; the closed API JEV cannot be audited.
- Out-of-domain accuracy falls below JEV alone.

## Snippets

> "Mean latency falls from 256.7 to 38.7 ms per prompt, a 6.6-fold reduction." [Source: arxiv-2612.24715 p.1]

> "Random routing with the same number of JEV calls barely changes F1 (79.9), so the gain comes from the confidence signal rather than from consulting JEV." [Source: arxiv-2612.24715 p.1]

> "On 1,097 JailbreakBench attack prompts from five attack methods, the encoder detects only 61.3%, but 43% are deferred without retuning and detection rises to 83.2–85.9%." [Source: arxiv-2612.24715 p.1]
