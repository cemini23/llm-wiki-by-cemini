---
title: Continuous diffusion language-model sampling (CDLM-Solver)
type: concept
related:
  - sources/arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.md
  - concepts/joint-discrete-diffusion.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: do probability-flow ODE samplers reveal the generative potential of a pretrained continuous diffusion language model (CDLM), or does the sampler leave quality on the table? The evidence base is CDLM-Solver (arXiv:2612.41338) — @sources/arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.md.

## Narrative

**The object.** A continuous diffusion language model represents all tokens in a continuous state and refines them by iterative denoising. Each step can revise every position in parallel, so the number of function evaluations (NFEs) need not grow with sequence length. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.1]

**The problem with ODE samplers.** Even accurate integration of the probability-flow ODE reproduces the model's errors. A model may know that "new" goes with "york" but still put mass on "new diego". CDLM-Solver strengthens feedback between positions by extrapolating changes in the model's predictions. It concentrates network evaluations in a narrow noise-level window where positions begin to reinforce each other, and adds initial-noise discounting and a composition projection without extra network calls. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.3]

**Results.** On LangFlow-OpenWebText, 16 NFEs generate 1024-token passages, a 45x speedup over 1024-step native sampling. Generative perplexity at 16 NFEs falls by 33–57% across LangFlow and FLM on LM1B and OpenWebText. On LangFlow, Gen-PPL is 18.8 on OpenWebText and 31.6 on LM1B, against 230 and 156 for 16 native steps. Blind LLM comparisons favor the sampler 155:2 on LM1B and 128:15 on OpenWebText. It also transfers to FLM and two in-house CDLMs. [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.21]

**Relation to the wiki.** This is a text-generation paper and a peripheral fit for an image-generation wiki. It parallels the discrete-diffusion concept on joint within-step token dependence (`@concepts/joint-discrete-diffusion.md`), but for continuous-state CDLMs and at the sampler level. The open question is whether prediction-extrapolation feedback transfers to continuous diffusion on image latents. [OPEN QUESTION 2026-12-30]

## Snippets

> "CDLM-Solver, a training-free sampler that generates better text from the same model weights with far fewer NFEs." [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.1]

> "On LangFlow-OpenWebText, CDLM-Solver generates 1024-token passages in just 16 NFEs, achieving a 45× speedup over 1024-step native sampling." [Source: arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.pdf p.3]
