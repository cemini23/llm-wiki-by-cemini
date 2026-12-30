---
title: "BF16 model-merge jumps — applied share and stochastic rounding"
type: concept
related:
  - sources/arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

What this page answers: why can a small change in the mix of two merged checkpoints produce a large change in safety behavior? Primary source: @sources/arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.md.

## Narrative

Model merging interpolates two checkpoints. A small change in the requested share should give a small behavior change. The paper finds that BF16 rounding breaks this expectation. When a safety model's share rises from 49% to 51%, refusals of harmful prompts rise by 19.6 percentage points. In FP32 the change is 1.6 points. In a merge of a reasoning model with its parent, the same share change shortens math answers by 24% in BF16 against 2% in FP32. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1–2]`

The cause is BF16 spacing. Post-training moves most changed weights by one BF16 step. In ten public model pairs with up to 32B parameters, 49–65% of changed weights move exactly one BF16 step from the parent. No BF16 value lies between two one-step neighbors. Nearest rounding therefore sends all such weights to one model or the other when the requested share crosses one half. A 49% request gives 28% applied share, and a 51% request gives 72%. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1–2]`

Of 42 publicly merged pairs, 12 show a jump of at least 10 percentage points in applied share. Parameter error gives no warning: at an equal mix a one-step weight is equally far from both models. The applied share predicts refusal rates and answer length. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.2]`

**Defenses and tools.** STEPMERGE uses stochastic rounding so the requested share holds in expectation. It cuts the mean refusal gap to FP32 from 12 points to one. STEPZIP stores a post-trained model as a lossless patch over its parent at 6–16% of the original size. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1, p.3]`

**Operational rule.** Report applied share before a merge is run. Re-check safety after any BF16 merge or compressed release. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1, p.11]`

**Limits.** Behavioral tests cover reasoning and safety on models up to 8B. Non-interpolation merges are measured on weights only. `[Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.11]`

## Snippets

> "When a safety model’s share in the merge rises from 49% to 51%, refusals of harmful prompts rise by 19.6 percentage points, against 1.6 in FP32." [Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.1]

> "Of 42 pairs of models that people have merged publicly, 12 show a jump of at least 10 percentage points in the applied share." [Source: arxiv-2612.46812-one-bf16-step-away-why-model-merges-jump-and-pos.pdf p.2]
