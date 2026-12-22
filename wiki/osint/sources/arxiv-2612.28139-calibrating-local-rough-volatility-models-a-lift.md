---
title: "Calibrating Local Rough Volatility Models: A Lifted Optimal-Transport Formulation Solved by Neural Operators (arXiv 2612.28139)"
type: source
related:
  - concepts/local-stochastic-volatility-calibration.md
  - concepts/rough-log-normal-volatility.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Calibrating Local Rough Volatility Models: A Lifted Optimal-Transport Formulation Solved by Neural Operators |
| Authors | Liexin Cheng (Utrecht; Peking University), Xue Cheng (Peking University), Shuaiqiang Liu (Utrecht University) |
| Type | Preprint, arXiv 2612.28139v1 [q-fin.CP] |
| arXiv | 2612.28139, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf` |
| URL | https://arxiv.org/abs/2612.28139 |
| Pages | 25 |
| Read status | read |

## Narrative

The paper calibrates local stochastic volatility models to European option prices, using rough Heston as the reference model. A finite-factor Markovian approximation of rough variance gives a semimartingale optimal-transport problem: option prices are equality constraints and deviation from the reference characteristics is the cost. The dual is an HJB equation with an explicit feedback formula for optimal spot variance. [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf pp.1,4-8]

**Neural operator.** A physics-informed DeepONet learns the family of dual solutions offline. Differentiating the learned operator in the dual variables gives a reusable pricing map as quotes change. The constant-kernel reduction recovers local Heston, placing classical and lifted rough models in one framework. [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf pp.1,18]

**Results on model-generated quotes.** Tests use local Heston and 3- and 5-factor local lifted Heston quotes. For the anchor case, optimization and calibration IV MAEs are 0.011 and 0.309 basis points (n=3) and 0.024 and 1.066 bp (n=5). Shifted-target optimization IV MAEs span 14.18-99.47 bp (n=3) and 14.55-99.48 bp (n=5); recovered-model calibration IV MAEs are 62.56-118.88 bp (n=3) and 59.93-136.08 bp (n=5). [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf pp.16-17]

**Key caveat from authors.** A small surrogate-fitting residual does not ensure agreement of recovered prices; the surrogate discrepancy can overstate or understate the remaining error. Single-start online calibration averages 0.551 s for local Heston and 0.993 s for local lifted Heston on one CPU thread, excluding offline training. [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf pp.16-18]

**Limits.** All quotes are model-generated, not market data. The full calibration cost includes multistart search and simulation-assisted refinement not in the timing figures. [TENTATIVE] [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf pp.17-18]

**Fit.** Update to `@concepts/local-stochastic-volatility-calibration.md` and related to `@concepts/rough-log-normal-volatility.md`.

## Snippets

> "We develop a method for repeatedly calibrating local stochastic volatility models to European option prices using rough Heston as a reference model." [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf p.1]

> "A physics-informed DeepONet learns the family of dual solutions offline. Differentiating the learned operator with respect to the dual variables gives a pricing map that can be reused as quotes change." [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf p.1]

> "A small surrogate-fitting residual therefore does not ensure agreement of the recovered prices." [Source: arxiv-2612.28139-calibrating-local-rough-volatility-models-a-lift.pdf p.16]
