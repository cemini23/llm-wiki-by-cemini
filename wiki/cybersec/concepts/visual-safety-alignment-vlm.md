---
title: "Visual safety alignment for VLMs — text-only training and adaptive soft-prompt defense"
type: concept
related:
  - sources/arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.md
  - sources/arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

What this page answers: how can vision-language models (VLMs) be aligned against visual jailbreaks with less image data, and can inference-time prompts adapt to each input? Primary sources: @sources/arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.md and @sources/arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.md.

## Narrative

Most visual safety alignment uses safety training images, preference pairs, or explicit modality bridges. Two December 2026 papers test cheaper alternatives.

**Text-only alignment (TVSA).** The first paper reports that text specifies safety-relevant scene conditions more reliably than images. On 48 rule-compliance tasks, Qwen3-VL scores 89.58% with text descriptions, 41.67% with generated images, and 4.17% with retrieved images. It also finds a query format gap: text queries are usually direct requests, while visual queries use "Can I smoke here?". Text in context-request format becomes closer to the visual query in the final language layer than an image in direct-request format. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1–4]`

TVSA builds pairs of text examples in context-request format. Each pair shares one question with an unsafe and a safe scene description. A frozen base VLM acts as teacher, with extra risk notes for unsafe samples. Training uses a balanced KL objective on language-decoder LoRA weights. It uses no safety images and no modality bridge. Attack success on MM-SafetyBench Tiny falls from 8.59–35.05% to 0.34–1.37%. On VLSBench, where the risk is only in the image, the safe rate reaches 91.79–92.90% on Qwen3-VL. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1, p.3, p.9]`

**Adaptive soft prompts (QSPrompt).** The second paper targets inference-time multimodal jailbreak defense. It factors out dominant benign multimodal variation to build a quotient-spectral risk profile, then a generator maps that profile to input-specific soft prompts. Safety Completion Distillation trains the generator toward complete safe responses. On three VLMs, average ASR falls from 45.69% to 2.36% (LLaVA-1.5-7B), 57.48% to 0.72% (Qwen2-VL-7B), and 47.40% to 3.16% (MiniGPT-4-13B), with MM-Vet utility near base and 0.0% refusal. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.1, p.5]`

**Limits.** TVSA needs a base VLM with visual perception and is tested on three families. QSPrompt is tested on three backbones and leaves residual text-only ASR (up to 32.98%). `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.3]` `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5, p.7]`

## Snippets

> "Trained on text alone, TVSA reduces attack success rates from 8.59–35.05% to 0.34–1.37% and can achieve a safety rate of 91.79–92.90% even when risks appear solely in images." [Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1]

> "On Qwen2-VL-7B, it reduces average ASR from 57.48% to 0.72%, with ASRs of 0.00%, 0.00%, 0.98%, and 0.00% across the four budgets." [Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]
