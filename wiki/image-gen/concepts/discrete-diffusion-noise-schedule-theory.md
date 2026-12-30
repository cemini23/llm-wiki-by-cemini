---
title: Noise-level theory for discrete diffusion (log-Sobolev bounds)
type: concept
related:
  - sources/arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.md
  - concepts/joint-discrete-diffusion.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: which noise levels must be learned accurately for discrete-data diffusion, and how do errors at different noise levels affect sampling? The evidence base is Han and Wang (MIT; University of Washington, arXiv:2612.47148) — @sources/arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.md.

## Narrative

**Setting.** The paper studies discrete sequences of length d satisfying a discrete log-Sobolev inequality with constant C. It analyzes two forward processes: Gaussian noise on an embedded alphabet, and uniform replacement noise. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.1]

**Learning bounds.**
- Under Gaussian noise, a band [α, √2 R] suffices for every d and every data law. Its multiplicative price is dimension-free and grows linearly in C(ν) and logarithmically in alphabet size. Levels above √2 R can be omitted.
- A single low Gaussian level does not suffice. The exponential single-level price e^{R²/σ²} is sharp up to polynomial factors even with bounded LSI constants.
- Total-variation recovery requires the coordinatewise rounding scale, whose variance is inversely logarithmic in d.
- Under uniform replacement noise, any single level suffices at price C(ν) + 1/2. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]

**Sampling bounds.** Reverse samplers forget errors above a dimension-free connection scale s_μ: Gaussian error weights decay as 1/σ above variance 4 s_μ, and uniform error weights decay exponentially after a forgetting time. Below that scale, score errors of size ε² accumulate only logarithmically in C(μ), with leading constants of 1/2 (Gaussian) and 1/4 (uniform). [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]

**Key tool.** A dimension-free Euclidean LSI for Gaussian convolutions of discrete laws, proved through a channel comparison between Gaussian and uniform replacement noise. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.1]

**Relation to the wiki.** This is a theory-only text/sequences paper and a peripheral fit for image generation. It gives the theoretical basis for the "intermediate levels matter" heuristic and for schedule design in discrete diffusion. It complements the joint-sampling concept (`@concepts/joint-discrete-diffusion.md`), which addresses within-step token dependence. [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.23]

## Snippets

> "both the upper end of the Gaussian learning band and the forgetting scale of reverse samplers are independent of 𝑑, whereas clean recovery forces the lower endpoint to shrink with 𝑑." [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.4]

> "Under uniform noise, we prove that score blindness disappears: any single time 𝑡 > 0 suffices at price 𝐶(𝜈) + 1/2." [Source: arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.pdf p.6]
