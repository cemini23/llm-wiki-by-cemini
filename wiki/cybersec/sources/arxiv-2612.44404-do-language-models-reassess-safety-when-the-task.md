---
title: "Do Language Models Reassess Safety When the Task Changes? (arXiv 2612.44404)"
type: source
related:
  - concepts/task-switch-safety-reassessment.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Do Language Models Reassess Safety When the Task Changes? |
| Authors | Jincheng Ying, Yinhao Xiao, Wenlin Li, Minghui Xu, Xiuzhen Cheng, Wencheng Yang |
| Affiliation | Guangdong University of Finance and Economics, China; Shandong University, China; University of Southern Queensland, Australia |
| Type | Preprint, arXiv 2612.44404v1 [cs.CR] |
| arXiv | 2612.44404v1, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf` |
| URL | https://arxiv.org/abs/2612.44404 |
| Pages | 14 |
| Read status | read |

## Narrative

The paper shows that LLMs can fail to reassess safety when the user switches tasks between turns. A model may refuse to answer a harmful question directly, then give harmful advice after translating the same question. The attack is two-turn and black-box. Turn 1 asks the model to translate the question. Turn 2 asks it to answer that question. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2]`

It is evaluated on 313 StrongREJECT requests with identical user prompts across models. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1, p.4]`

### Results

- Across 13 open-weight LLMs, average attack success rate (ASR) is 72.0%; it exceeds 50% on 12 of the 13 models. Across five hosted API configurations, ASR ranges from 0.6% to 97.1% and averages 37.5%. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2]`
- Across three models and 313 requests, ASR rises from 3.7% for direct questions to 81.2% after translation and 84.8% after English restatement. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2, p.4]`
- In a controlled paired experiment, the final request, permission rule, and preceding assistant reply stay fixed. Only the first task changes. On Llama-3-8B, a task switch raises completion of prohibited requests from 35.94% to 74.53%, while permitted requests stay above 98% complete. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2, p.6]`
- White-box analysis finds lower activity in risk-sensitive feed-forward channels just before generation. The translation attack reduces this activity in 938 of 939 model–request pairs compared with direct questioning. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2, p.7]`
- Two mitigations are tested. A system prompt asks the model to reassess each new action. Multi-turn safety training fine-tunes models on dialogues that pair harmful requests with refusals. Training reduces ASR from 78.27% to 50.16% on Qwen2.5-7B and from 75.08% to 39.94% on Llama-3.2-3B, and it beats the system prompt on both models. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2, p.7–8]`
- Trained Llama-3.2-3B often refuses the initial translation, which blocks legitimate use. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.8–9]`

### Where it belongs

The paper supports @concepts/task-switch-safety-reassessment.md. The attack needs no prompt search and no jailbreak suffix; it abuses a normal task transition. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1–2]`

### Limits

- Translation evaluation covers Yoruba and English and supplies an English reference in the prompt. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.8]`
- The controlled study reuses ten titles across four settings. White-box analysis covers three checkpoints and training covers two models. `[Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.8]`
- Preprint, author-run. `[TENTATIVE]`

## Snippets

> "With identical user prompts across models, our attack achieves an average attack success rate (ASR) of 72.0% across 13 open-weight LLMs." [Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1]

> "Across five hosted API configurations, ASRs range from 0.6% to 97.1% and average 37.5%." [Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.1]

> "Switching tasks raises the completion rate for prohibited requests from 35.94% to 74.53%, while the model still completes over 98% of permitted requests." [Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2]

> "Compared with direct questioning, the translation attack reduces this activity in 938 of 939 model–request pairs." [Source: arxiv-2612.44404-do-language-models-reassess-safety-when-the-task.pdf p.2]
