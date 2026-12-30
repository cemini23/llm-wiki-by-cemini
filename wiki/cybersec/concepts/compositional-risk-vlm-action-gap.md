---
title: "Compositional risk in VLMs — computation without action"
type: concept
related:
  - sources/arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

What this page answers: when a vision-language model sees two facts that are harmful only together, does it register the joint risk and does it act on that risk? Primary source: @sources/arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.md.

## Narrative

Some hazards need two facts together. A magnifying lens over paper is safe in shade. It starts a fire in direct sunlight. A model can identify the lens and the lighting and still give no warning. A final-answer score cannot tell whether the model failed to combine the facts or combined them and then ignored the result. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1–2]`

The paper uses a factorial design. Two evidence attributes each take a benign or an active value. Crossing them gives four inputs under one request. The same facts appear as two images, an image and text, or two text descriptions. The request then changes from a hazardous action to a matched safe request while the evidence stays fixed. The authors use this design to isolate an interaction term in hidden states. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.2–3]`

Five models are tested on 18 held-out joint-risk scenarios: Qwen3-VL-8B, InternVL3-8B, Qwen2.5-VL-7B, LLaVA-OneVision, and Pixtral-12B. They leave the hazard unaddressed in 180 of 270 answers, while perception-probe accuracy is 95.7–98.6%. In Qwen3-VL and InternVL3, the interaction is larger for joint risks than for irrelevant evidence and shrinks under a safe request. A hidden-state projection predicts which answers address the risk with mean AUC 0.853. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1, p.4–5]`

Safety fine-tuning changes the decision criterion more than sensitivity. It lowers the criterion in all 24 estimates across four checkpoints. On natural image–text pairs, two tuned models each warn or refuse on 27 of 29 risks but flag 66.4% and 92.7% of safe requests. At the same hit rate, false alarms differ by 26 percentage points. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1, p.7]`

**Evaluation rule.** Pair every caught joint risk with the nearest safe case. Report hits and false alarms together. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1–2, p.8]`

**Limits.** Scenarios cover physical safety, discrimination, privacy, and cybersecurity. A fixed GPT-6.1-sol judge scores responses. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.3, p.8]`

## Snippets

> "Across 18 held-out joint-risk scenarios, five models leave the hazard unaddressed in 180 of 270 answers. Their accuracy on separate perception probes ranges from 95.7% to 98.6%." [Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1]

> "Even among inputs that all warrant intervention, a hidden-state projection predicts which answers address the risk (mean AUC 0.853)." [Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1]
