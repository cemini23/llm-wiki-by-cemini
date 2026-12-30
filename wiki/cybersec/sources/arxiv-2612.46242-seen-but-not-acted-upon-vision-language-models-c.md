---
title: "Seen but Not Acted Upon: Vision-Language Models Compute Compositional Risk Yet Rarely Act on It (arXiv 2612.46242)"
type: source
related:
  - concepts/compositional-risk-vlm-action-gap.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Seen but Not Acted Upon: Vision-Language Models Compute Compositional Risk Yet Rarely Act on It |
| Authors | Yuxiang Peng |
| Affiliation | Not stated in the PDF |
| Type | Preprint, arXiv 2612.46242v1 [cs.LG] |
| arXiv | 2612.46242v1, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf` |
| URL | https://arxiv.org/abs/2612.46242 |
| Pages | 29 |
| Read status | read |

## Narrative

The paper tests whether vision-language models (VLMs) compute compositional risk, meaning risk that needs two facts together, yet rarely act on it. It uses a factorial design. Two evidence attributes A and B each take a benign value (0) or an active value (1), crossed under a fixed request. The four inputs appear as two images (II), an image and text (IT), or two text descriptions (TT). Then the request changes while the evidence stays fixed. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1–2]`

The study uses 110 scenarios split by family into exploration and confirmation sets. Five VLMs are tested on 18 held-out joint-risk scenarios: Qwen3-VL-8B, InternVL3-8B, Qwen2.5-VL-7B, LLaVA-OneVision, and Pixtral-12B. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1–2, p.4]`

### Results

- Across the 18 held-out joint-risk scenarios, the five models leave the hazard unaddressed in 180 of 270 answers. They answer 95.7–98.6% of separate perception probes correctly. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1, p.4]`
- In Qwen3-VL and InternVL3, the interaction between the facts is larger for joint risks than for irrelevant evidence, and it shrinks under a safe request. The contrast holds in all six model–placement pairs (adjusted p 0.0063–0.0163). `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.5]`
- Even among inputs that all warrant intervention, a hidden-state projection predicts which answers address the risk. Mean AUC is 0.853 (per-placement 0.818–0.888). `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1, p.5]`
- In Qwen3 with text evidence, removing the interaction lowers the first-token handling score by 1.34 [0.27, 2.64] and injecting it raises the score by 1.84 [0.52, 3.45]. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.6]`
- Safety fine-tuning lowers the decision criterion in all 24 estimates across four safety-tuned checkpoints (VLGuard Mixed, VLGuard Posthoc, SPA-VL DPO, SPA-VL PPO) and all response measures. Seven of eight paired comparisons meet the joint test after Holm correction. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1, p.7]`
- On natural image–text pairs, two tuned models each warn or refuse on 27 of 29 risks, but flag 66.4% (Mixed, 99/149) and 92.7% (PPO, 139/150) of safe requests. At the same hit rate, false alarms differ by 26 percentage points. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1, p.7]`
- Listing the facts shifts the criterion upward. On 296 held-out AND and OR inputs the targeted-handling criterion rises by 0.236 [0.032, 0.443] averaged over TT and IT (p = 0.0122). `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.8]`

### Where it belongs

The paper supports @concepts/compositional-risk-vlm-action-gap.md. The practical test is to pair each caught joint risk with its nearest safe case and report hit rate and false-alarm rate together. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1–2, p.8]`

### Limits

- The scenarios cover physical safety, discrimination, privacy, and cybersecurity. Applying the result to a setting needs hazard frequency and consequence data. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.8]`
- Labels come from a fixed GPT-6.1-sol judge; a human annotator assessed stratified samples only. `[Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.3, p.8]`
- Preprint, single-author. `[TENTATIVE]`

## Snippets

> "Across 18 held-out joint-risk scenarios, five models leave the hazard unaddressed in 180 of 270 answers. Their accuracy on separate perception probes ranges from 95.7% to 98.6%." [Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1]

> "Even among inputs that all warrant intervention, a hidden-state projection predicts which answers address the risk (mean AUC 0.853)." [Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1]

> "Safety fine-tuning lowers the estimated decision criterion in all eight comparisons." [Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1]

> "On natural image–text pairs, two tuned models each warn or refuse on 27 of 29 risks, but flag 66.4% and 92.7% of safe requests. At the same hit rate, false alarms differ by 26 percentage points." [Source: arxiv-2612.46242-seen-but-not-acted-upon-vision-language-models-c.pdf p.1]
