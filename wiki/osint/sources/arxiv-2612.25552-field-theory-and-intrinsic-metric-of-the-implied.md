---
title: "Field theory and intrinsic metric of the implied volatility surface (arXiv 2612.25552)"
type: source
related:
  - concepts/implied-volatility-surface-field-theory.md
  - concepts/option-surface-vs-stock-price.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Field theory and intrinsic metric of the implied volatility surface |
| Authors | Victor Le Coz, Pavel Ioselevich, Jean-Philippe Bouchaud (Capital Fund Management; Académie des Sciences) |
| Type | Preprint, arXiv 2612.25552v1 [q-fin.ST] |
| arXiv | 2612.25552, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf` |
| URL | https://arxiv.org/abs/2612.25552 |
| Pages | 40 |
| Read status | read |

## Narrative

The paper models daily moves of the whole implied-volatility surface as a Gaussian field driven by white noise, with stiffness along maturity and strike. The correlation structure is a rank-four object: a correlation tensor with a maturity and strike on each leg. A factor model reduces it to a few risk factors and leaves riskless combinations; this field model has full rank, so no combination of options is riskless. [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf pp.1-2]

**Model.** Five parameters: two stiffnesses, a time-distortion scale, a strike-coordinate deformation, and the angle between maturity and strike axes. The field lives on a 153-node grid in maturity and volatility-normalized log-moneyness, and increments follow the listed contracts. No boundary condition is imposed at the short end. [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf pp.1-2]

**Fit quality.** Calibrated on 14 liquid underlyings over 2012-2026, it reproduces 11,628 distinct pairwise correlations with typical error 1.3% (1.0% on six equity indices/ETFs, 1.6% on FX pairs, 1.5% on other commodities, 1.5% mean across all 14). Natural gas is the exception at 3.6% because of curve seasonality. Parameters are stable in time to 17-25% across three-year windows; correlation lengths vary across underlyings by 1.8x along maturity and 1.5x along strike. [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf pp.1,18]

**Stylized facts reproduced without tuning.** Principal modes resemble an elastic membrane (first three overlap data by >0.98); eigenvalues decay as a power law (model r^-2.3 vs data r^-2.4); diagonal-ridge sharpness is a power law in maturity and strike (S&P 500 exponents -1.84 vs -1.99 along maturity and 2.73 vs 1.95 along strike). [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf p.26]

**Why it matters.** Relevant to surface risk, covariance-aware hedging, and multi-option portfolio risk, where finite factor models understate residual risk. It is descriptive/statistical, not a pricing model and not a trade signal. [TENTATIVE] Authors' own fit statistics. [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf pp.1,26]

## Snippets

> "Calibrated on fourteen liquid underlyings over 2012–2026, it reproduces, natural gas aside, the 11 628 distinct pairwise correlations of the 153-node surface with a typical error of 1.3%, close to the sampling noise of the data" [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf p.1]

> "The same five numbers reproduce the three stylized facts of the surface: principal modes resembling those of an elastic membrane, eigenvalues decaying as a power law of their rank, and a curvature of the diagonal ridge that is a power law of maturity and of strike." [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf p.1]

> "the same five numbers reproduce the entire 153 × 153 correlation matrix — 11 628 distinct pairs — of fourteen liquid underlyings over 2012–2026 with five parameters and a typical error of 1.5% (1.3% without natural gas)." [Source: arxiv-2612.25552-field-theory-and-intrinsic-metric-of-the-implied.pdf p.26]
