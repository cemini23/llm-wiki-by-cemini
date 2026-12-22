---
title: "FNUG: Factor-Neutral Update Gating for Anchored Option Hedging (arXiv 2612.30542)"
type: source
related:
  - concepts/deep-rl-delta-vega-hedging.md
  - concepts/back-of-envelope-hedging-cost.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | FNUG: Factor-Neutral Update Gating for Anchored Option Hedging |
| Authors | Tenghan Zhong (USC), Yuxuan Ouyang (Georgia Tech), Keyuan Wu (Shanghai Jiao Tong University) |
| Type | Preprint / ICAIF '26, arXiv 2612.30542v1 [q-fin.RM] |
| arXiv | 2612.30542, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf` |
| URL | https://arxiv.org/abs/2612.30542 |
| Pages | 9 |
| Read status | read |

## Narrative

FNUG learns hedge-set updates around a least-squares delta-vega hedge (LSDeltaVega) from irregular sets of observed option-chain quotes. The quote-set state enters only through a bounded adjustment, projected toward the delta-vega null space and scaled by a trust gate. The objective penalizes tail loss and anchor-relative underperformance, so the policy reverts to LSDeltaVega when the update is suppressed. [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.1]

**Data and setup.** Daily S&P 500 Index (SPX) option data from 2018-2025 with observed marks, spreads and transaction costs, across three liability families, cost levels and random seeds. [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.1]

**Primary results (2 bps, seed 42).** Relative to LSDeltaVega, FNUG lowers CVaR95 by 16.9% for ATM calls, 4.4% for 25-delta puts, and 10.8% for ATM straddles. The effect is tail-risk reshaping, not higher trading intensity: turnover is not above the anchor and normalized transaction cost differs by at most 0.0006. Across all 27 liability-cost-seed settings, FNUG has lower CVaR95 than LSDeltaVega. [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.6]

**Comparators.** Against IVGrid-HedgeSet, FNUG has lower CVaR95 in 22/27 matched evaluations, average difference -0.0064; in the primary cell the difference is not decisive (p = 0.6719), but FNUG has lower turnover (2.105 vs 2.139) and transaction cost (0.02634 vs 0.02659). Against QiaoResidual-LS, the primary improvement is D = -0.0247. The ATM-call bootstrap gives D = -0.0193, 95% CI [-0.0309, -0.0093], p = 0.0020. [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.6]

**Fit.** Update to `@concepts/deep-rl-delta-vega-hedging.md`; hedging-cost context on `@concepts/back-of-envelope-hedging-cost.md`. Performance is on historical SPX data and is the authors' own backtest. [TENTATIVE] [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.6]

## Snippets

> "We propose Factor-Neutral Update Gating (FNUG), which learns controlled hedge-set updates around a least-squares delta-vega hedge (LSDeltaVega) from irregular sets of observed option-chain quotes." [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.1]

> "In the primary at-the-money (ATM) call setting, FNUG reduces CVaR95 relative to LSDeltaVega by 16.9%, a gain that remains significant under a paired moving-block bootstrap." [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.1]

> "Relative to LSDeltaVega, FNUG lowers CVaR95 by 16.9% for ATM calls, 4.4% for 25-delta puts, and 10.8% for ATM straddles." [Source: arxiv-2612.30542-fnug-factor-neutral-update-gating-for-anchored-o.pdf p.6]
