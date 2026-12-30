---
title: "CDLM-Solver: Continuous Diffusion Language Models Can Generate One Thousand Tokens in 16 Steps (arXiv 2612.41338)"
type: source
related:
  - concepts/continuous-diffusion-language-model-sampling.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | CDLM-Solver: Continuous Diffusion Language Models Can Generate One Thousand Tokens in 16 Steps |
| Authors | Mingzhi Zhang, Weijian Luo, Tianyang Hu, Jun S. Liu |
| Affiliation | Polyadic Research Group; Peking University; Dots Studio, Xiaohongshu; CUHK-Shenzhen; Tsinghua University |
| Type | Preprint, arXiv 2612.41338v1 [cs.LG] |
| arXiv | 2612.41338, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf` |
| URL | https://arxiv.org/abs/2612.41338 |
| Pages | 61 |
| Read status | read |

## Narrative

CDLM-Solver is a training-free sampler for continuous diffusion language models (CDLMs). It keeps the pretrained model weights and changes only how the sampler uses the network's predictions. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.1]

### Method

The sampler extrapolates changes in the model's predictions across steps. This strengthens feedback between positions: when one position is slightly more likely to prefer a compatible token, the next position becomes more likely to support it, and the preference grows. The authors measure how strongly positions influence each other to find a narrow noise-level window where network evaluations are concentrated. They also add two corrections without extra network calls: discounting the influence of initial noise, and a distributional projection to limit excessive copying. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.1] [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.3]

### Key numbers

- On LangFlow-OpenWebText, CDLM-Solver generates 1024-token passages in 16 NFEs. This is a 45x speedup over 1024-step native sampling. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.1] [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.3]
- At 16 NFEs, generative perplexity drops by 33–57% relative to native 1024-step sampling across two models and two datasets. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.2]
- LangFlow at 16 NFEs: Gen-PPL 18.8 on OpenWebText and 31.6 on LM1B, against 230 and 156 for 16 native steps. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.21]
- Blind LLM comparisons favor CDLM-Solver over 1024-step native sampling: 155:2 on LM1B and 128:15 on OpenWebText at 16 NFEs. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.21]
- Relative to the strongest training-free baseline, generative perplexity drops by a factor of 1.7–5.3 at 16 NFEs. On FLM, it beats the trained few-step student. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.3]

### Why it matters

The paper shows that a fixed pretrained CDLM performs much better than its native sampler suggests, and that the sampler is a separate object of design. It is a text-generation paper, so its fit to an image-generation wiki is peripheral. It belongs with the discrete/continuous diffusion language-model cluster. [TENTATIVE — author-reported numbers on LangFlow/FLM and two in-house CDLMs]

### Limits

- Gains are strongest for words, phrases, and sentences; document-level coherence changes little. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.28]
- Independent samples share more phrases than under native sampling.
- Main experiments use two models of about 170M parameters; the main comparisons use one LLM judge.

## Snippets

> "On LangFlow-OpenWebText, CDLM-Solver generates 1024-token passages in just 16 NFEs, achieving a 45× speedup over 1024-step native sampling (Section E.3)." [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.3]

> "At 16 NFEs, Gen-PPL is 18.8 on OpenWebText and 31.6 on LM1B, versus 230 and 156 for 16 native steps in a separate sweep (Table 31)." [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.21]

> "The improvements are strongest in words, phrases, and sentences, with little change in document-level coherence (Section H)." [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.28]
