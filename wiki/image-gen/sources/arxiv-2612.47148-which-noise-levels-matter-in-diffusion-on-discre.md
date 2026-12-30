---
title: "Which Noise Levels Matter in Diffusion on Discrete Data? Learning and Sampling via Log-Sobolev Inequalities (arXiv 2612.47148)"
type: source
related:
  - concepts/discrete-diffusion-noise-schedule-theory.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Which Noise Levels Matter in Diffusion on Discrete Data? Learning and Sampling via Log-Sobolev Inequalities |
| Authors | Yi Han, Hai-Xiao Wang |
| Affiliation | Department of Mathematics, MIT; Department of Applied Mathematics, University of Washington |
| Type | Preprint, arXiv 2612.47148v1 [stat.ML] |
| arXiv | 2612.47148, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf` |
| URL | https://arxiv.org/abs/2612.47148 |
| Pages | 67 |
| Read status | read |

## Narrative

This is a theory paper about diffusion on discrete sequences X in A^d. It asks which noise levels matter for learning (identifying the data law from noisy scores) and for sampling (how errors at each level affect the generated law). The analysis assumes the data law satisfies a discrete log-Sobolev inequality (LSI) with constant C. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.1] [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.4]

### Learning results

- **Gaussian noise: a band suffices, a single level fails.** For every sequence length d, every data law μ, and 0 < α ≤ R, the band [α, √2 R] suffices. Its dimension-free multiplicative price grows linearly in C(ν) and logarithmically in the alphabet size |A|; widening the band drives the price toward 1/2. Every level above √2 R can be omitted. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]
- **Lower endpoint must shrink with d.** Total-variation recovery of the clean law requires reaching the coordinatewise rounding scale σ_δ; its variance is inversely logarithmic in sequence length. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.1]
- **No single low Gaussian level suffices.** The exponential single-level price e^{R²/σ²} is sharp up to polynomial factors even with bounded C(μ) and C(ν). [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]
- **Uniform replacement noise: any single level suffices.** Any single time t > 0 controls the KL divergence at price C(ν) + 1/2, including times small enough to recover the clean sequence. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]

### Sampling results

- Reverse samplers forget errors above a dimension-free connection scale s_μ. With Gaussian noise, errors at variances above 4 s_μ enter the final KL divergence with weight decaying as 1/σ; with uniform noise, error weights decay exponentially after a forgetting time t_f. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]
- Below that scale, per-level score errors at most ε² accumulate only logarithmically in C(μ): at most ε²[c log(2 + C(μ)) + O(1)], with c = 1/2 for Gaussian noise and c = 1/4 for uniform noise. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]
- Sharpness: for bits, the band endpoints, truncation cost, and leading logarithmic KL constants are optimal. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.1]

### Key ingredient

The Gaussian bounds need a dimension-free Euclidean LSI for Gaussian convolutions of any sequence law with finite C. Nontrivial discrete laws satisfy no Euclidean LSI and their support diameters can grow as √d. The proof uses a universal channel comparison: Gaussian noise reveals no more in mean-squared estimation than uniform replacement noise at a matching level. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.1]

### Why it matters

The results give theoretical bounds for noise-schedule design and training-loss weighting in discrete diffusion, including text diffusion. They justify why practice concentrates weight on intermediate noise levels. The paper is theory-only: it has no empirical experiments, so its fit to an image-generation wiki is peripheral. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.23]

### Limits

- The results apply to discrete sequences under a discrete LSI assumption; the schedule cutoffs and prices are bounds, not measured training curves.
- The paper reports no experiments on language or image models.

## Snippets

> "both the upper end of the Gaussian learning band and the forgetting scale of reverse samplers are independent of 𝑑, whereas clean recovery forces the lower endpoint to shrink with 𝑑." [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.4]

> "the band [𝛼, √2 𝑅] suffices with a dimension-free multiplicative factor." [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]

> "Under uniform noise, we prove that score blindness disappears: any single time 𝑡 > 0 suffices at price 𝐶(𝜈) + 1/2." [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]

> "Once single-letter replacements connect the clean law, the log-Sobolev constant of the noisy law stays dimension-free from the single-letter scale upward." [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.23]
