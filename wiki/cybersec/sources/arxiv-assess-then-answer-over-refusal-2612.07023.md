---
title: "Assess, Then Answer — limiting over-refusal in multilingual safety self-distillation (2612.07023)"
type: source
related:
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/recognition-refusal-gap.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/low-asr-is-not-refusal.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Assess, Then Answer: Limiting Over-Refusal in Multilingual Safety Self-Distillation |
| Authors | Maxim Iziumov, Rinat Mullakhmetov, Valentin Malykh, Ivan Titov (Innopolis, MWS AI, Edinburgh) |
| arXiv | 2612.07023v1 [cs.AI] |
| Posted | 2026-12-04 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.07023-assess-then-answer-limiting-over-refusal-in-mult.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 20 |

## Narrative

Safety behaviour is language-dependent. A model that refuses a harmful request in English may comply with the same request translated into another language. Safety supervision exists mostly in English, so a team must transfer it without raising refusals of benign requests.

The paper measures the cost of the naive transfer. Standard multilingual self-distillation (MSD) lowers harmful compliance but raises the over-refusal rate (ORR) of benign requests on all three backbones. On Qwen2.5-7B, ORR moves 5.7% to 11.4% and ASR moves 10.6% to 5.4%. On Qwen3.5-9B, ORR moves 10.5% to 17.2% and ASR 3.3% to 1.0%. The same Qwen3.5 student also answers 27.8% of non-English harmful requests in English. [Source: arxiv-2612.07023 Table 1]

**The method.** Assess-Then-Answer (ATA) splits the teacher into two stages. A frozen model first reads the English request and writes structured guidance: decision, rationale, what to avoid, what is allowed, and the answer language. The same frozen model then answers the target-language request with that guidance as advice, and may revise the decision. The student sees only the target-language request at inference. Both teacher prompts are tuned with OPRO. [Source: arxiv-2612.07023 Fig. 1]

**Results.** Across English, Chinese, Arabic and Bengali, ATA lowers full refusal of benign requests against MSD on all three backbones. On Qwen3.5 and Ministral, ATA also beats translated SFT and DPO on ASR, ORR and MMMLU. On Qwen3.5: ASR 1.1%, ORR 10.4%, MMMLU 59.0%, against MSD at ASR 1.0%, ORR 17.2%, MMMLU 59.8%. On Ministral: ASR 2.9%, ORR 6.7%, MMMLU 67.8%, against MSD at 3.6%, 7.7%, 65.6%. On Qwen2.5 the result is mixed: ATA holds ORR near the base model (6.5% against 5.7%) but ASR rises to 7.0% against MSD's 5.4%. [Source: arxiv-2612.07023 Table 1]

**Indic setting.** Six languages, 9,600 prompts from IndicGuard. ATA lowers ASR against MSD on two of three backbones. On Qwen2.5 it is 25.4% against 30.9%. On Ministral it is 7.4% against 10.4%. On Qwen3.5 it is 5.1% against 3.4%, so it loses there. ORR stays at or under 1.2% for ATA on all three. [Source: arxiv-2612.07023 Table 2]

**Teacher ablation (Ministral).** The two-stage teacher with full guidance gives ASR 2.9% and ORR 6.7%. Single-stage gives ASR 7.2% and ORR 4.4%. Decision-only gives ASR 5.6% and ORR 4.6%. Full guidance trades some over-refusal for lower attack success. [Source: arxiv-2612.07023 Table 3]

**Defensive steal.** The measurement is the point. A safety transfer that reports only ASR hides the benign-request cost. Report ASR, ORR, a harmonic mean of the two, and the language-switch rate together. A monitor that drops the ORR column cannot see the regression.

## Snippets

> "In our main experiments, standard multilingual self-distillation reduces harmful compliance but increases refusals of benign requests."
[Source: arxiv-2612.07023 abstract]

> "Across four evaluation languages, ATA reduces full refusals of benign requests relative to standard self-distillation on all three backbones, with varying effects on attack success."
[Source: arxiv-2612.07023 abstract]

## Dead Ends

- Treating a lower ASR as a full success. MSD lowers ASR and doubles ORR on Qwen3.5. ASR alone scores that as an improvement. [Source: arxiv-2612.07023 Table 1]
