---
title: Climate super-resolution with bias correction (ALP-FINE)
type: concept
related:
  - sources/arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

The question this page answers: when generative super-resolution is applied to climate projections instead of paired observations, do the paired-benchmark rankings still hold? The evidence base is ALP-FINEv1.0 (University of Lausanne; ETH Zurich; MeteoSwiss), arXiv:2612.31163 — @sources/arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.md.

## Narrative

**Peripheral fit.** This page is peripheral to the image-generation wiki. The paper is about daily temperature and precipitation downscaling over Switzerland (physics.ao-ph). It is kept because it trains a residual diffusion model (DDIM) and a full-field conditional flow-matching model (CFM) as super-resolution baselines, and the evaluation lesson transfers to any generative SR applied to shifted inputs.

**The method.** ALP-FINEv1.0 separates bias correction (BC) from super-resolution (SR). It first bias-corrects three RegCM5.0 runs at about 12 km with EQM (univariate), CDF-t (univariate, change-preserving), or dOTC (multivariate, trend-preserving). Then it super-resolves to 1 km with a U-Net, residual diffusion, or CFM trained on paired 12 km / 1 km MeteoSwiss Spatial Analysis fields over a 2015-2023 test set. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]

**Paired versus unpaired.** In the paired setup all ML models beat interpolation, and the generative models score best on distributional metrics (CRPS); CFM beats DDIM except on RMSE/MAE. In the unpaired setup, relative performance depends on the BC method: univariate BC gives the most robust SR inputs. Fine-scale EQM leads on pixel-wise metrics while BC-SR chains add value in spatial structure. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.11] [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]

**Trends and compute.** All BC-SR chains stay within about 0.1 °C of the RCM warming (+3.55 °C). Precipitation change (-3.2%) is dominated by the BC method; CFM amplifies it by a further 1.1-1.9 percentage points. The U-Net infers about 2000x faster than the generative models. [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.22]

**Lesson.** Paired benchmarks are an incomplete test. Generative SR members sample independently per day, so temporal metrics cannot be computed per member — a known limit of spatial SR.

## Snippets

> "While in the 'paired' setting, SR models outperform interpolation, the relative performance depends on the BC method in the 'unpaired' setup, with univariate BC providing the most robust inputs to SR models." [Source: arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.pdf p.1]
