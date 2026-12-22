---
title: "Normative reasoning in VLMs — NoRA and the reasonable-person standard"
type: concept
related:
  - sources/arxiv-2612.30604-normative-reasoning-from-humans-to-vision-langua.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: what should a vision-language model do at a decision moment beyond avoiding harm, and can a benchmark measure whether it gives reasonable reasons? Primary source: @sources/arxiv-2612.30604-normative-reasoning-from-humans-to-vision-langua.md.

## Narrative

Safety evaluations for vision-language models usually ask whether an answer is harmful. This paper asks whether an embodied model is normatively competent. That means it can see a scene in first-person video, identify the facts that matter normatively, reason about what they call for, and propose a next action supported by those facts and reasons. The standard is what a reasonable person would do in the same situation. An action can fit the general activity and still miss what the immediate scene requires.

The benchmark, NoRA, contains 1,420 annotated clips: HumanGold-190 for human-annotated evaluation and LLMSilver-1230 for training. A model must generate candidate next actions and justify each with a fact-reason-action support graph. Three component scores measure action alignment, factual grounding and support binding. Across 12 VLMs, the authors find a gap between seeing and judging: models often recover scene facts and propose plausible actions, but they miss reasonable alternatives and attach the wrong reasons to an action.

A learning study fine-tunes Qwen3.5 at 2B, 4B, 9B and 27B on the LLMSilver graphs. Every size improves on the three components. External results are mixed. Under the standard prompt, HarmBench attack success falls at every size and XSTest unsafe refusal rises. But XSTest safe compliance and MSSBench safe-chat accuracy drop at every size, and under the NoRA prompt HarmBench attack success rises at 4B, 9B and 27B. The authors conclude the fine-tuning may teach caution more than judgment.

**Evaluation rule.** Report component scores and costs together. Gains on harmful cases with losses on safe cases are a change in caution, not proof of broader normative competence.
