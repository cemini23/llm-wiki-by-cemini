---
title: "Spectral pricing of Asian options under tiled local volatility (arXiv 2612.19691)"
type: source
related:
  - concepts/parisian-options-occupation-time.md
  - concepts/american-option-pide-numerical-methods.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Spectral pricing of Asian options under tiled local volatility |
| Authors | Andrey Itkin (NYU Tandon), Dmitry Muravey (Abu Dhabi Investment Authority) |
| Type | Preprint, arXiv 2612.19691v1 [q-fin.CP] |
| arXiv | 2612.19691, 12 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf` |
| URL | https://arxiv.org/abs/2612.19691 |
| Pages | 35 |
| Read status | read |

## Narrative

The paper prices arithmetic Asian options under a tiled local volatility model that is piecewise constant in price and time. Its method extends the authors' earlier occupation-time spectral work: the running integral of price replaces the corridor indicator, and the Fourier transform of that additive functional is propagated bucket by bucket in the real eigenbasis of the diffusion operator. [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf pp.1-2]

**Contracts covered.** European and double knock-out claims use a cosine expansion on the interval containing the average. Bermudan claims add a cosine basis in the running integral, giving backward induction without time stepping inside a bucket. Closely spaced exercise dates use a window expansion of the transition kernel and exact integration across the exercise boundary; refining dates and extrapolating permits American exercise. [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf pp.1-2]

**Accuracy.** Against the exact Gaussian benchmark for a one-year constant-volatility ATM Asian call, the spectral method with M = 48 has errors of 4.1e-6 in 0.09 s; M = 192 reaches 2.3e-10 in 3.9 s. The finite-difference solver needs 7.3 s for 1.8e-3 at NFD = 400 and 83 s for 4.6e-4 at NFD = 800. Eigenfunction coefficients decay like n^-5; flattening the integrand near artificial barriers removes the boundary contribution. [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf pp.17-18]

**Bermudan and American results.** With monthly exercise, the spectral method is about 3-4x faster than FD at NFD = 400 accuracy and more than 10x faster at NFD = 800 accuracy. With closely spaced dates, refinements show at least fourth-order convergence in the running-integral grid spacing, and values agree with extrapolated FD to a few times 1e-5 for 48, 96 and 192 dates. Replacing dense matrix exponentials by rational Krylov actions cuts European propagation time by about 2.0-2.5x at M = F = 96. [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf p.28]

**Fit.** Complements `@concepts/parisian-options-occupation-time.md` from the same authors and the numerical-methods map in `@concepts/american-option-pide-numerical-methods.md`. It is a pricing engine for exotic equity/commodity/rate claims, not a trading signal. It also notes the method applies to options on SOFR futures (American Asian option on the daily rate). Speedups are the authors' own single-threaded benchmarks. [TENTATIVE] [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf p.28]

## Snippets

> "We develop a spectral method for arithmetic Asian options under local volatility that is piecewise constant in price and time." [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf p.1]

> "With M = 48 the spectral method takes about a tenth of a second, and its errors lie between 4 × 10−6 and 3 × 10−5. ... The spectral method reaches 10−10 in about 4 seconds." [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf p.18]

> "With monthly exercise, the spectral method was about three to four times faster than the tested FD solver at the accuracy of its grid with NFD = 400, and more than ten times faster, while also more accurate, at the accuracy of its grid with NFD = 800." [Source: arxiv-2612.19691-spectral-pricing-of-asian-options-under-tiled-lo.pdf p.28]
