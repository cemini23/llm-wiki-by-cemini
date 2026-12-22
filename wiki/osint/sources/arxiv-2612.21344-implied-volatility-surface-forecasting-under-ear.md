---
title: "Implied Volatility Surface Forecasting Under Earnings-Driven Distribution Shift (arXiv 2612.21344)"
type: source
related:
  - concepts/earnings-event-iv-surface-shift.md
  - concepts/fomc-iv-surface-dynamics.md
  - concepts/option-surface-vs-stock-price.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Implied Volatility Surface Forecasting Under Earnings-Driven Distribution Shift: Transfer from Ordinary Trading Days |
| Authors | Hyunoh Yeo, Jaehoon Lee, Seunghan Lee, Jun Seo, Junhyeok Kang, Sungdong Yoo, Minjae Kim, Tae Yoon Lim, Sangjun Han, Dongwan Kang, Hwanil Choi, Soonyoung Lee, Wonbin Ahn (LG AI Research) |
| Type | Preprint / ICAIF '26, arXiv 2612.21344v1 [cs.AI] |
| arXiv | 2612.21344, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf` |
| URL | https://arxiv.org/abs/2612.21344 |
| Pages | 8 |
| Read status | read |

## Narrative

The paper tests IV-surface forecasters on earnings days, a scheduled distribution shift. It uses 1,395 earnings transitions across 63 names drawn from a 319-underlying option corpus, and judges forecasts against quoted bid-ask spreads. [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf p.1]

**Main failure.** Models that are strong on ordinary days degrade 6.0 to 7.9x on earnings days compared with matched non-event days of the same symbol and month. The model with the lowest ordinary-day error is the worst hit. An AVGO example shows masked-MSE 0.463 on the earnings reaction day against 0.028 on the ordinary day for the same ridge fit; Event-LoRA reaches 0.006. [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf pp.1-2]

**Method.** Event-LoRA is a rank-8 adapter on a surface-sequence Transformer pretrained on pre-2022 market transitions and then frozen. It comes in 22% under a linear regression fit on past earnings events. It also beats a transfer-pretrained VAE+LSTM, the strongest deep comparator, with the margin growing from 7% to 37% as event labels are cut tenfold. It matches full fine-tuning of the same backbone with 42x fewer trainable weights (98,304 against 4,172,098, about 2.4%). [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf pp.1,7]

**Trading-relevant result.** Repricing 155,206 held-out contracts at the realized spot, Event-LoRA prices closer to market than the benchmark in units of quoted spread, and no model puts more prices inside the spread. Break-even directional hit rate p* is 54.980%, against 54.979% for the realized-surface reference and 55.398% for the linear bar; it lowers a stated policy's break-even hit rate by 0.42 percentage points. [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf pp.1,7]

**Limits.** End-of-day data only; one asset class, one horizon, one event type; 63 underlyings; price experiments supply the realized spot or jump magnitude to every arm, so price levels are not deployable. The surface informs vol magnitude and option value, not direction. [TENTATIVE] Authors' own panel and benchmarks. [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf p.7]

**Fit.** New concept `@concepts/earnings-event-iv-surface-shift.md`, connected to the scheduled-event surface forecasting page `@concepts/fomc-iv-surface-dynamics.md`.

## Snippets

> "On 1,395 earnings transitions across 63 names drawn from a 319-underlying option corpus, models that are strong on ordinary days degrade 6.0 to 7.9× against matched non-event days of the same symbol and month." [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf p.1]

> "Event-LoRA, a rank-8 adapter on a surface-sequence Transformer that is pretrained on pre-2022 market transitions and then frozen, comes in 22% under a linear regression fit on past earnings events" [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf p.1]

> "it lowers the break-even directional hit rate of a stated policy by 0.42 percentage points." [Source: arxiv-2612.21344-implied-volatility-surface-forecasting-under-ear.pdf p.1]
