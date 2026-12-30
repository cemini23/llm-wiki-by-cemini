---
title: "One BF16 Step Away: Why Model Merges Jump and Post-Training Updates Compress Well (arXiv 2612.46812)"
type: source
related:
  - concepts/bf16-model-merge-jumps.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | One BF16 Step Away: Why Model Merges Jump and Post-Training Updates Compress Well |
| Authors | Jinghan Yu, Mengzhou Wu, Xinyu Xiao, Shuxiao Xie, Mingfang Ji, Dezhi Ran, Wei Yang, Tao Xie |
| Affiliation | Fudan University; Beijing Tongming Lake Information Technology Application Innovation Center; Peking University |
| Type | Preprint, arXiv 2612.46812v1 [cs.LG] |
| arXiv | 2612.46812v1, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf` |
| URL | https://arxiv.org/abs/2612.46812 |
| Pages | 52 |
| Read status | read |
| Code | https://github.com/jinghan-yu/OneStepAway |

## Narrative

The paper shows that model merges rounded to BF16 can jump. When a safety model's share in a merge rises from 49% to 51%, refusals of harmful prompts rise by 19.6 percentage points. The change is 1.6 points in FP32. When a reasoning model is merged with its parent, the same share change shortens math answers by 24% in BF16 against 2% in FP32. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1–2]`

The cause is BF16 weight spacing. In ten public model pairs with up to 32B parameters, 49–65% of changed weights move exactly one BF16 step from the parent. No BF16 value lies between them, so nearest rounding switches all these weights together when the requested share crosses one half. The applied share differs from the requested share: 49% yields 28% applied, and 51% yields 72%. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1–2]`

Of 42 publicly merged model pairs, 12 show a jump of at least 10 percentage points in the applied share. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.2]`

### Tools

- STEPMERGE uses stochastic rounding to keep the requested share in expectation. It cuts the mean refusal gap to FP32 from 12 points to one, and the answer-length gap from 157 tokens to 37. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1, p.3]`
- STEPZIP stores a post-trained model losslessly as a patch over its parent at 6–16% of the original size. Its first part, at 4–8%, is already runnable and keeps most of the reasoning gain of three RLVR models. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1]`

### Where it belongs

The paper supports @concepts/bf16-model-merge-jumps.md. It matters for release integrity and safety re-checks: a merged or compressed checkpoint can refuse like a different mix than the one requested. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1, p.3]`

### Limits

- Behavioral tests focus on reasoning and safety. The three expert pairs come from distilled DeepSeek-R1 models, and generation uses models up to 8B parameters. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.11]`
- For non-interpolation merges such as TIES and DARE, only weights are measured, not outputs. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.11]`
- The applied share is one number for the whole model and explains some outputs only in part. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.11]`
- Preprint, author-run. `[TENTATIVE]`
- Domain fit to classic cybersec is weak to moderate; the result concerns model supply chain and release artifacts.

## Snippets

> "When a safety model’s share in the merge rises from 49% to 51%, refusals of harmful prompts rise by 19.6 percentage points, against 1.6 in FP32." [Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1]

> "in ten language models, 49–65% of the changed weights move exactly one BF16 step from the parent." [Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1]

> "Of 42 pairs of models that people have merged publicly, 12 show a jump of at least 10 percentage points in the applied share." [Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.2]

> "STEPMERGE uses stochastic rounding to keep the requested share in expectation, cutting the mean refusal gap to FP32 from 12 points to one." [Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1]
