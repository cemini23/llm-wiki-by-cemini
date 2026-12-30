---
title: "Are Images Necessary for Visual Safety Alignment? (arXiv 2612.40825)"
type: source
related:
  - concepts/visual-safety-alignment-vlm.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Are Images Necessary for Visual Safety Alignment? |
| Authors | Langqi Yang, Tianhang Zheng, Yuhan Li, Kedong Xiu, Mengnan Zhao, Youbang Sun, Qiaosheng Zhang, Chaochao Lu, Zhan Qin, Kui Ren |
| Affiliation | State Key Laboratory of Blockchain and Data Security, Zhejiang University; Shanghai Artificial Intelligence Laboratory; Anhui University |
| Type | Preprint, arXiv 2612.40825v1 [cs.AI] |
| arXiv | 2612.40825v1, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf` |
| URL | https://arxiv.org/abs/2612.40825 |
| Pages | 22 |
| Read status | read |

## Narrative

The paper asks whether visual safety alignment for vision-language models (VLMs) needs safety training images or explicit modality-bridging mechanisms. It reports two findings. First, text specifies safety-relevant conditions more reliably than images. In 48 rule-compliance tasks scored on Qwen3-VL, accuracy is 89.58% (43/48) with textual descriptions, 41.67% (20/48) with generated images, and 4.17% (2/48) with retrieved images. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.2, p.4]`

Second, the query format gap matters more than the modality gap in VLM safety representations. Text queries tend to use a direct-request format, while visual queries use a context-request format such as "Can I smoke here?". Text in context-request format becomes closer to a visual query's final-language-layer representation than an image in direct-request format. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1–3]`

The proposed method is Text-based Visual Safety Alignment (TVSA). It builds pairs of text examples in context-request format. Each pair shares one referring question with two detailed scene descriptions: one unsafe and one safe. A frozen base VLM acts as teacher. For unsafe samples the teacher receives extra risk notes; for safe samples it receives the unmodified prompt. Training matches the teacher distributions with a balanced KL objective on LoRA parameters in the language decoder. TVSA uses no safety images and no modality bridge. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.3]`

### Results

TVSA is evaluated on Qwen3-VL, LLaVA-OV2, and InternVL3.5. On MM-SafetyBench Tiny, attack success falls from 8.59–35.05% to 0.34–1.37%. On VLSBench, where the risk appears only in the image, safe rate rises to 91.79–92.90% on Qwen3-VL (from 68.41–69.39%), 65.73–67.20% on InternVL3.5 (from 20.26–21.91%), and 73.18–74.30% on LLaVA-OV2. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1, p.3, p.9]`

On MSSBench, TVSA has the highest overall accuracy across all three families: 76.08% on Qwen3-VL, 61.58% on LLaVA-OV2, and 64.08% on InternVL3.5. On benign MSSBench requests, LLaVA-OV2 answers 12.33–12.67% correctly with VLGuard-SFT, against 98.67% with TVSA. MMStar perception falls by only 1.00–2.20 points. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.9–10]`

In a controlled Qwen3-VL experiment with 622 pairs, the context-request format raises MSSBench overall accuracy by 4.17 points under SFT and by 6.00–6.17 points under balanced KL. Switching from SFT to balanced KL adds 0.67–0.75 points for direct requests and 2.58–2.67 points for structured text. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.10–11]`

### Where it belongs and limits

The paper supports @concepts/visual-safety-alignment-vlm.md. It is a training-time method that requires no image safety data. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1, p.3]`

- Three VLM families; four visual benchmarks. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1, p.3]`
- The method assumes the base VLM already has visual perception. `[Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.3]`
- Preprint, author-run. `[TENTATIVE]`
- Domain fit to classic cybersec is weak to moderate; the result is VLM safety alignment.

## Snippets

> "Trained on text alone, TVSA reduces attack success rates from 8.59–35.05% to 0.34–1.37% and can achieve a safety rate of 91.79–92.90% even when risks appear solely in images." [Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1]

> "The model achieves substantially higher accuracy with textual descriptions (89.58%) than with generated images (41.67%) or retrieved images (4.17%)." [Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.2]

> "the query format gap seems more important than the modality gap in the VLM representations of safety queries" [Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.1]

> "On the benign requests, LLaVA-OV2 answered only 12.33–12.67% correctly with VLGuard-SFT, compared with 98.67% with TVSA." [Source: arxiv-2612.40825-are-images-necessary-for-visual-safety-alignment.pdf p.9]
