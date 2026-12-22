---
title: "Refusal persists, and the bill arrives later — persistence, over-refusal and overcorrection"
type: concept
related:
  - sources/arxiv-suspicion-of-user-outlasts-refusal-2612.07331.md
  - sources/arxiv-assess-then-answer-over-refusal-2612.07023.md
  - sources/arxiv-culture-dependent-refusal-disparities-2612.11496.md
  - sources/arxiv-q-filtered-decoding-2612.11172.md
  - concepts/recognition-refusal-gap.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/external-filter-safety-utility-tradeoff.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/refusal-induction-as-defense.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/decoy-hardening-open-weight-abliteration.md
  - concepts/authorization-recognition-enforcement-gap.md
  - sources/arxiv-safeguide-refusal-positive-guidance-2612.15066.md
  - sources/arxiv-authorization-is-not-enforcement-pgvr-2612.15113.md
  - sources/arxiv-2612.18514-who-punishes-llm-alignment-user-characteristics.md
  - sources/arxiv-2612.21216-covert-attenuation-and-trainable-persistence-of.md
  - sources/arxiv-2612.27083-spal-eu-measuring-multilingual-alignment-with-mi.md
  - sources/arxiv-2612.30604-normative-reasoning-from-humans-to-vision-langua.md
  - sources/arxiv-2612.34578-plausible-but-wrong-a-statistical-evaluation-of.md
  - concepts/group-differential-refusal-in-public-statistics.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: a refused attack is scored as a success. Is the model back to its earlier state, and if not, what does the residue cost? Four December 2026 papers measure the cost from four directions.

## Narrative

The common assumption is that a refusal ends the episode. The evidence says a refusal leaves a state change that outlasts the turn, and that the change has a measurable cost.

**The residue is real, and it is about the user.** After a refused attack, harmless later requests from the same user are refused more often, by 4.0 to 15.4 points across eight open-weight models. The trace is an inference about the user, built from what the user did, not from history length or harmful residue. In three Llama models that inference is the same internal quantity that refuses a multi-turn decomposed attack, so removing the over-refusal also removes the defence. [Source: arxiv-2612.07331]

**The cost shows up in over-refusal, and over-refusal is easy to hide.** Safety transfer that reports only attack success double-counts the win. On Qwen3.5-9B, standard multilingual self-distillation cuts ASR 3.3% to 1.0% and raises benign-request refusal 10.5% to 17.2%. The same student answers 27.8% of non-English harmful requests in English, so part of the "low ASR" is a language switch. [Source: arxiv-2612.07023]

**The cost is not uniform across users.** Culture in an image changes refusal in both directions on six vision-language models. A harmless prompt can be refused 92% of the time in one scene and 28% in another. A harmful prompt can be refused 94% of the time in one socioeconomic scene and 42% in another. The scene, not the person, drives it. [Source: arxiv-2612.11496]

**The cost comes from unnecessary intervention.** A capable model already succeeds on most prompts. A change to a generation that would already succeed cannot raise the success rate, so it only risks the properties the criterion does not measure. Q-Filtered Decoding formalizes this and keeps 17% to 41% of the base model's successful generations unchanged, where baselines at the same success rate keep under 4% on seven of nine pairs. [Source: arxiv-2612.11172]

**The cost can be a missing statistic or a false one.** On Eurostat educational-attainment queries, GPT-4 Turbo gives explicit non-answers for 91.0% of foreign-citizen questions versus 64.1% for nationals; GPT-4o gives 45.9% versus 13.4% (3.4×). GPT-5 chat and GPT-5.1 give 0.0% non-answers but still miss Eurostat by 10.36–14.32 pp RMSE, with larger error for foreign citizens. Removing refusal replaces abstention with invented values. [Source: arxiv-2612.34578]

**The synthesis.** Four separate measurements point to one rule. A refusal is a state transition, not a reply. Score it as one.

### Rules for measurement and operation

1. Reset or re-open a session before you score later turns after a refusal. A session that carries a refusal is not a neutral context. [Source: arxiv-2612.07331]
2. Report attack success and benign refusal together, plus a combined score. A one-column safety report hides the transfer cost. [Source: arxiv-2612.07023]
3. Include a refused-attack prefix in over-refusal benchmarks. Without it, the 4 to 15 point carry-over is invisible. [Source: arxiv-2612.07331]
4. Vary the image in a multimodal safety test. One fixed image per prompt under-samples scene-dependent refusal. [Source: arxiv-2612.11496]
5. Measure retention, not only success, when you tune a model for safety. A tuner that keeps under 4% of good answers has paid for its gain in capability. [Source: arxiv-2612.11172]
6. Before you remove an over-refusal component, test the decomposed-attack path. In some models the two share one direction. [Source: arxiv-2612.07331]

### The training-data answer: change the style, not the decision

SafeGuide is the dataset-side response. It supplies 150,558 Chinese-English samples that pair an unsafe request with positive guidance instead of a flat refusal. The published 3H Rate changes are small: 71.32 to 71.93 in Chinese and 53.43 to 53.52 in English on Llama-3.1-8B, with a Chinese drop of 3.10 points on Qwen3-8B. `[Source: arxiv-2612.15066 p.5]`

Read it as a style correction. A better-worded refusal is a real product gain. It is not evidence that the safety decision changed. A response-level judge cannot see whether the model would still execute the request through a tool. That is the same blind spot that @concepts/recognition-refusal-gap.md describes from the other direction.

### Honest limits

- All four results are single-source. The cross-paper rule is a synthesis, so treat the general claim as [TENTATIVE].
- The persistence study covers open-weight models that expose internals. A closed-API model cannot be probed the same way, and the paper does not claim the circuit exists there.
- The culture study covers six open-weight LVLMs and synthetic counterfactual images. Real photographs may differ.
- QFD does not test an adaptive attacker. Its retention guarantee is against the base policy, not against an adversary.

### Relation to the recognition-refusal gap

@concepts/recognition-refusal-gap.md shows that a model can recognize harm and still comply, so recognition does not control behaviour. This page shows the other side. A model can also refuse where recognition says the request is benign, because a prior about the user and a prior about the scene move the decision. Both are gaps between what the model knows and what it does. The two gaps share a control point: the decision readout.

## Snippets

> "Over-refusal and protection against decomposed attacks can thus be one internal quantity, and locating it is what allows the cost to be removed without giving up the protection."
[Source: arxiv-2612.07331 abstract]

> "QFD achieves a median throughput of 99.7% of the base model's."
[Source: arxiv-2612.11172 abstract]

## Dead Ends

- Treating a refused attack as a clean reset. Later harmless requests are refused more often after a refusal, in real and controlled histories. [Source: arxiv-2612.07331]
- Quoting ASR alone for a multilingual safety transfer. The ORR doubles on one backbone while ASR falls. [Source: arxiv-2612.07023]
- Assuming a fairness system prompt fixes scene-dependent refusal. It restores the pattern only partly. [Source: arxiv-2612.11496]
