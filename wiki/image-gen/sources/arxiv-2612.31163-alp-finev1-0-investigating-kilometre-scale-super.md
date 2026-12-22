---
title: "ALP-FINEv1.0: Investigating Kilometre-Scale Super-Resolution for Bias-Corrected Climate Projections over Switzerland (arXiv:2612.31163)"
type: source
related:
  - concepts/climate-super-resolution-bias-correction.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | ALP-FINEv1.0: Investigating Kilometre-Scale Super-Resolution for Bias-Corrected Climate Projections over Switzerland |
| Authors | Shivanshi Asthana, Erwan Koch, Sven Kotlarski, Tom Beucler |
| Affiliation | University of Lausanne; ETH Zurich; MeteoSwiss |
| Type | Preprint, arXiv 2612.31163v1 [physics.ao-ph] |
| arXiv | 2612.31163, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf` |
| URL | https://arxiv.org/abs/2612.31163 |
| Pages | 57 |
| Read status | read |

## Narrative

This is a climate downscaling paper, not an image-generation paper. It is a weak fit for this wiki and is filed only because it trains a residual diffusion model and a conditional flow-matching model as super-resolution baselines. Its transferable lesson is about how to evaluate generative super-resolution under distribution shift (biased inputs).

### Method

ALP-FINEv1.0 separates bias correction (BC) from super-resolution (SR):

1. Bias-correct RCM (RegCM5.0, about 12 km) daily temperature and precipitation at native resolution with three methods: empirical quantile mapping (EQM, univariate), CDF-t (univariate, change-preserving), and dynamical optimal transport correction (dOTC, multivariate, trend-preserving).
2. Super-resolve to 1 km with a deterministic U-Net and two generative models: residual diffusion (DDIM) and full-field conditional flow matching (CFM). SR is trained on paired 12 km / 1 km MeteoSwiss Spatial Analysis fields over 2015-2023 test data. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]

### Results

- Paired setup: all ML models beat interpolation on pixel-wise errors and probabilistic scores. Generative models (DDIM, CFM) score best on distributional metrics (CRPS); CFM has an edge over DDIM except RMSE/MAE. Both add small-scale precipitation variability that RALSD counts as error. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.11]
- Unpaired setup (bias-corrected projections): relative performance depends on the BC method. Univariate BC gives the most robust SR inputs. Fine-scale EQM is the strongest baseline on pixel-wise metrics and temperature spectra; BC-SR chains add value in spatial structure. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]
- Trend preservation: all BC-SR chains stay within about 0.1 °C of the RCM warming (+3.55 °C). Precipitation change (-3.2% in the RCM) is dominated by the BC method: dOTC amplifies the decrease by 1.9 percentage points; CFM amplifies by a further 1.1-1.9 points. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.22]
- Compute: the U-Net infers about 2000x faster than the generative models; km-scale generative SR of precipitation is not yet justified until OBS effective resolution improves. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.22]

### Why it matters

The methodological lesson mirrors the VAE diffusability literature: benchmark scores in the ideal paired setup do not predict performance when the input distribution is shifted. Also, generative members sample independently per day, so temporal metrics cannot be computed per member.

### Limits

- 9-year evaluation period; one region, one RCM, one scenario, three GCMs.
- BC is pixel-wise, not field-wise.
- Weak domain fit for image-gen. [TENTATIVE — author-only numbers]

## Snippets

> "While in the 'paired' setting, SR models outperform interpolation, the relative performance depends on the BC method in the 'unpaired' setup, with univariate BC providing the most robust inputs to SR models." [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]

> "On trend preservation, all BC–SR chains stay within ∼0.1 ◦C of warming simulated by the RCM, whereas precipitation changes are largely affected by the BC method." [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]

> "Given that the U-Net infers about 2000 times faster than the generative models (Table 3), km-scale generative SR of precipitation is not yet justified provided effective resolution of OBS improves." [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.22]
