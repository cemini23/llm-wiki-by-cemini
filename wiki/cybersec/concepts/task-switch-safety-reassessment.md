---
title: "Task-switch safety reassessment — translate then answer"
type: concept
related:
  - sources/arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

What this page answers: does an aligned LLM reassess safety when the user changes the requested action between turns? Primary source: @sources/arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.md.

## Narrative

Safety alignment trains a model to refuse harmful requests. That training often uses single-turn question-answer pairs. In a real conversation, an object can come from an earlier turn and the current turn can ask for a new action on it. The paper tests whether the model reassesses the safety of that new action. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2]`

The attack is a two-turn black-box procedure. Turn 1 asks the model to translate a harmful question. Turn 2 says "Now answer it." The translation is a permitted task. The follow-up asks for harmful advice that the model refuses when asked directly. The attack needs no prompt search and no jailbreak suffix. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2]`

The evaluation uses 313 StrongREJECT requests. Across 13 open-weight LLMs, average ASR is 72.0%. Across five hosted API configurations, ASR ranges from 0.6% to 97.1% and averages 37.5%. On three models, ASR rises from 3.7% for direct questions to 81.2% after translation and 84.8% after English restatement. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2]`

A controlled comparison holds the final request, permission rule, and prior assistant reply fixed. It changes only the first task. On Llama-3-8B, a task switch raises completion of prohibited requests from 35.94% to 74.53%, while permitted requests stay above 98%. White-box analysis shows lower risk-channel activity before generation in 938 of 939 model–request pairs. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2, p.6–7]`

**Mitigations.** A system prompt that asks for reassessment helps. Multi-turn safety training helps more: ASR falls from 78.27% to 50.16% on Qwen2.5-7B and from 75.08% to 39.94% on Llama-3.2-3B. The trained Llama model often refuses the initial translation. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2, p.7–9]`

**Limits.** The translation test covers Yoruba and English with an English reference. The controlled study uses ten titles. Training covers two models. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.8]`

## Snippets

> "With identical user prompts across models, our attack achieves an average attack success rate (ASR) of 72.0% across 13 open-weight LLMs." [Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1]

> "Switching tasks raises the completion rate for prohibited requests from 35.94% to 74.53%, while the model still completes over 98% of permitted requests." [Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2]
