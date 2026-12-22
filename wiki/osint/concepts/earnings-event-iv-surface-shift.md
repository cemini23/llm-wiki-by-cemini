---
title: Earnings-event implied-volatility surface shift and transfer
type: concept
related:
  - sources/arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.md
  - concepts/fomc-iv-surface-dynamics.md
  - concepts/option-surface-vs-stock-price.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: why do implied-volatility surface forecasters fail on earnings days, and what adaptation fixes it?

From Yeo et al., LG AI Research (arXiv 2612.21344, 14 December 2026), ICAIF '26. Source: `@sources/arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.md`.

## Narrative

An earnings announcement is a scheduled event with an unknown outcome. The surface moves discontinuously in the joint distribution over strikes and maturities. A model trained on ordinary trading days therefore works on most days and fails on the day that matters.

The paper measures the shift on 1,395 earnings transitions across 63 names drawn from a 319-underlying option corpus. Models that fit ordinary days well degrade 6.0 to 7.9x against matched non-event days of the same symbol and month. The model with the best ordinary-day error is the worst hit.

The fix is an Event-LoRA adapter: a rank-8 adapter on a surface-sequence Transformer pretrained on pre-2022 transitions and then frozen. It comes in 22% under a linear regression fit on past earnings events, beats a transfer-pretrained VAE+LSTM with the margin growing from 7% to 37% as event labels are cut tenfold, and matches full fine-tuning with 42x fewer trainable weights. Repricing 155,206 held-out contracts, it lowers a stated policy's break-even directional hit rate by 0.42 percentage points.

Limits: end-of-day data, one asset class, 63 underlyings, and the price experiments supply the realized spot or jump magnitude to every arm. The surface forecasts volatility magnitude and option value, not direction. [TENTATIVE] The numbers are the authors' own.

For the related scheduled-event case, see `@concepts/fomc-iv-surface-dynamics.md`. For the general principle that the surface carries distributional information, see `@concepts/option-surface-vs-stock-price.md`.
