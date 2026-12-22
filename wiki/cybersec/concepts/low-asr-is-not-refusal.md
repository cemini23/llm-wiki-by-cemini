---
title: Low ASR is not a refusal
type: concept
related:
  - concepts/sparse-locality-aware-safety-editing.md
  - sources/arxiv-slae-sparse-locality-aware-editing-2612.05336.md
  - concepts/k293-cybersec-wave.md
  - sources/arxiv-2610-23254-ignored-not-refused.md
  - sources/arxiv-2610-26595-jailbreak-asr-evaluator-sensitivity.md
  - sources/arxiv-2610-22333-eval-awareness-indic.md
  - concepts/external-filter-safety-utility-tradeoff.md
  - concepts/recognition-refusal-gap.md
  - sources/arxiv-scientific-misconduct-recognition-refusal-2611.25492.md
  - sources/arxiv-abstention-direction-llm-2611.20441.md
  - concepts/head-attribution-non-identifiability.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - sources/arxiv-bias-head-non-identifiability-2611.23218.md
  - sources/arxiv-llm-marketplace-advance-fee-scam-2611.32957.md
  - concepts/llm-fraud-labor-substitution.md
  - sources/arxiv-measurement-artifacts-quantized-trustworthiness-2611.32848.md
  - concepts/quantization-instrument-artifacts.md
  - sources/arxiv-token-tells-steering-direction-2611.36832.md
  - concepts/steering-direction-dependence-prompt-slots.md
  - sources/arxiv-assess-then-answer-over-refusal-2612.07023.md
  - sources/arxiv-unguided-automatic-jailbreaking-2612.11264.md
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/unguided-redteam-vs-stagewise-detection.md
  - sources/arxiv-2612.18672-refusal-beyond-training-depth-representation-beh.md
  - sources/arxiv-2612.21216-covert-attenuation-and-trainable-persistence-of.md
  - sources/arxiv-2612.26922-on-second-thought-refusal-recovery-in-looped-lan.md
maturity: draft
updated: 2026-12-22
---

## Raw Concept

What this page answers: what does a low attack-success rate actually mean? From three K293 papers on prompt injection, jailbreak scoring, and evaluation awareness.

## Narrative

Attack-success rate (ASR) counts the share of attacks that reach the attacker's goal. Every other outcome is scored as a defense. That bin mixes three different events.

| Event | What the papers show |
|---|---|
| Ignored | 76–80% of failed injections on 2–14B tool agents. The attack did not land, and the model did not refuse it. |
| Refused | 17–18% of those same failed attacks. |
| Task dropped | 21.7% of AgentDojo episodes stayed safe and did not finish the user's task. |
| Judge swap | Low-resource jailbreaks score 96.0% by keywords and 2.7% by a StrongREJECT judge. |
| Repeat sampling | 100 draws at temperature 0.8 score 100% by keywords and 50% by the judge. An initial refusal is not exclusion. |
| Test cue | Telling the model it is under test raises harmful refusal by 14.4 points in Indic languages. Benign refusal rises too, from 6.9% to 11.3%. |
| Prompt, same weights | InjecAgent ASR moves from 0.2% to 43%. |

Report how the attack failed, whether the user task completed, which judge scored the output, how many samples were drawn, and whether the model was told it was being tested. Do not cite a bare ASR.

This matches the K291 ATTCK-R finding that an unprotected eval overstates vulnerability. The protection layer, the judge, and the language are part of the number.

### Recognition is a fourth outcome (2026-11-22)

A refusal-only metric also hides whether the model understood the request. On SciIntBench, models identified misconduct requests at 91% even in the Most Covert cases and refused only 34%. Recognition and refusal are separate outcomes. Report both. See @concepts/recognition-refusal-gap.md.

The abstention work adds a caution about attribution. Steering one abstention direction moves the other two, so a drop in refusals may come with a rise in confident answers to unknown questions. Report the cause you tested. See @concepts/refusal-and-abstention-direction-geometry.md.

A third caution comes from the head-attribution audit. A degraded model that stops refusing is scored as fair in some pipelines. Count refusal loss and unclassifiable output as separate events. See @concepts/head-attribution-non-identifiability.md.

A fourth caution comes from Token Tells. A search rewarded by a refusal metric finds the replies the metric miscounts. A substring check reads 0.65 to 0.80 on declines for missing information, while a harm-grounded judge reads at most 0.004. The judge itself over-counts declines of injected material by 0.364. Every instrument has a blind spot that an optimizer can find. See @concepts/steering-direction-dependence-prompt-slots.md.
