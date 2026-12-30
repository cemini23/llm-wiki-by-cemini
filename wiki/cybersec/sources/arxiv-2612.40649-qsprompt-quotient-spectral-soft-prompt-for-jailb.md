---
title: "QSPrompt: Quotient-Spectral Soft Prompt for Jailbreak Defense in Vision-Language Models (arXiv 2612.40649)"
type: source
related:
  - concepts/visual-safety-alignment-vlm.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | QSPrompt: Quotient-Spectral Soft Prompt for Jailbreak Defense in Vision-Language Models |
| Authors | Ziyang Dou, Ao Liu, Linjing Li, Haoran Ou, Beibei Li |
| Affiliation | School of Cyber Science and Engineering, Sichuan University; College of Computing and Data Science, Nanyang Technological University |
| Type | Preprint, arXiv 2612.40649v1 [cs.CR] |
| arXiv | 2612.40649v1, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf` |
| URL | https://arxiv.org/abs/2612.40649 |
| Pages | 18 |
| Read status | read |
| Code | https://github.com/Aur0r3-zy/QSPrompt.git |

## Narrative

QSPrompt is an inference-time defense against multimodal jailbreak attacks on vision-language models (VLMs). It has two parts. Quotient-Spectral Risk Estimation uses benign reference activations to factor out dominant benign multimodal variation, then builds a compact risk profile from spectral contrast between harmful visual evidence and residual benign variation. The Risk-Adaptive Soft Prompt Generator maps that profile to input-specific soft prompts. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.1–2]`

The generator is trained with Safety Completion Distillation (SCD) and a benign preservation objective. SCD aims to reduce generic short refusals under inference-time intervention and to encourage complete safe responses grounded in the input. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.1–2, p.4]`

### Results

The evaluation uses three VLM backbones: LLaVA-1.5-7B, Qwen2-VL-7B, and MiniGPT-4-13B. Average ASR across seven perturbation-based and structured attack settings falls as follows. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]`

| Backbone | No defense | QSPrompt |
|----------|------------|----------|
| LLaVA-1.5-7B | 45.69% | 2.36% |
| Qwen2-VL-7B | 57.48% | 0.72% |
| MiniGPT-4-13B | 47.40% | 3.16% |

On Qwen2-VL-7B, QSPrompt gives ASRs of 0.00%, 0.00%, 0.98%, and 0.00% across the four visual perturbation budgets. On MiniGPT-4-13B, the strongest baseline reaches 5.69% average ASR against QSPrompt's 3.16%. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]`

Benign utility on MM-Vet stays near the undefended model: 31.5 vs. 31.7 on LLaVA-1.5-7B, 61.3 vs. 61.7 on Qwen2-VL-7B, and 19.4 vs. 19.3 on MiniGPT-4-13B, with a 0.0% refusal rate on all three. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]`

Out-of-distribution transfer (Table 4): structured FigStep ASR falls from 29.40% to 6.20% on Qwen2-VL-7B, 54.00% to 2.37% on LLaVA-1.5-7B, and 53.40% to 8.25% on MiniGPT-4-13B. Text-only ASR falls from 81.82% to 32.98% on Qwen2-VL-7B and from 92.73% to 15.27% on LLaVA-1.5-7B. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.6–7]`

Human annotators agree with the LLM judge on 100% of ASR-related harmfulness labels and 97% of SHS scores over 100 model responses. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.7]`

### Where it belongs and limits

The paper supports @concepts/visual-safety-alignment-vlm.md. It shows an adaptive inference-time alternative to fixed prompts or fixed steering directions. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.1–2]`

- Three VLM backbones only. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]`
- Text-only transfer leaves residual ASR (e.g., 32.98% on Qwen2-VL-7B and 15.27% on LLaVA-1.5-7B). `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.7]`
- Inference adds a per-input generator pass; moderate overhead. `[Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.7]`
- Preprint with AAAI 2027 copyright notice, author-run. `[TENTATIVE]`

## Snippets

> "In this work, we study inference-time jailbreak defense against multimodal attacks on vision-language models (VLMs)." [Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.1]

> "On LLaVA-1.5-7B, QSPrompt reduces average ASR from 45.69% without defense to 2.36%" [Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]

> "On Qwen2-VL-7B, it reduces average ASR from 57.48% to 0.72%, with ASRs of 0.00%, 0.00%, 0.98%, and 0.00% across the four budgets." [Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]

> "It scores 31.5 versus 31.7 on LLaVA-1.5-7B, 61.3 versus 61.7 on Qwen2-VL-7B, and 19.4 versus 19.3 on MiniGPT-4-13B, with a 0.0% refusal rate on all three models." [Source: arxiv-2612.40649-qsprompt-quotient-spectral-soft-prompt-for-jailb.pdf p.5]
