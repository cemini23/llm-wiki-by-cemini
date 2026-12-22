---
title: Robust superhedging on conditional return supports — capital versus loss outside the support
type: concept
maturity: draft
related:
  - sources/arxiv-exact-finite-superhedging-conditional-return-2612.01659.md
  - sources/arxiv-2612.26659-robust-hedging-of-variance-budget-claims-with-fi.md
  - concepts/timer-options-variance-budget-hedging.md
  - concepts/options-derivatives.md
updated: 2026-12-22
---

## Raw Concept

Question this page answers: when a hedge is sized against a historical support for returns, what does the choice of support buy you, and what does it cost?

From one arXiv preprint (Zhang, 2612.01659, 1 December 2026), with an empirical study on SPY, QQQ and IWM puts.

## Narrative

### The distinctions that matter

1. **Marginal ranges are not conditional ranges.** A product of one-step return intervals allows every combination of returns. A conditional support keeps only the pairs actually observed. The second is smaller, so it needs less capital.
2. **A smaller support is not free.** A hedge enforced only on the observed support can lose more when price leaves it.
3. **Shared histories force one position.** If two return boxes contain the same first-date price, a single rebalancing position must work for both. Treating them as independent scenarios understates capital.

Point 3 is the one that is easy to get wrong in code: a per-scenario optimizer, run scenario by scenario, gives a number that is too cheap.

### The finite representation

If the support is a finite union of closed boxes, the continuous-support superhedging problem equals a finite endpoint tree. A finite-tree hedge extends to intermediate prices by interpolating the monetary value of the stock position. Two consequences:

- For product supports, capital depends only on the interval endpoints.
- Under a short-sale ban, with a nonincreasing minimal discounted price path in the support, a cash-only hedge is optimal.

### The empirical trade-off

| Support | Capital change (bounds on shorts) | Capital change (no shorts) |
|---|---|---|
| Conditional on first-return sign | -24.83 bp | -58.33 bp |

Then the reversal: on 355 realized ETF paths (2020-2025), conditional supports sometimes lost more. On one 2026 QQQ path the conditional hedge lost 52.43 bp against 1.94 bp on the product support, and the gap survived across every minimum-capital portfolio.

So: **less capital, more tail loss.** The two questions are separate and must be scored separately.

### How to use this as a design rule

Any bounded-risk system sized from a fitted support should report two numbers, not one:

1. Superhedging capital on the fitted support.
2. Worst realized loss on historical paths that exit the support.

If only the first is reported, the model is choosing capital efficiency by quietly widening its own blind spot. This applies directly to bounded-loss market-making and to the XSP vertical workflows, where the support is implicitly the recent range.

### Caveats

- The evidence is retrospective and conditional on stated trading rules. No statistical coverage guarantee is offered. The author states this.
- The support is fitted, not forecast. A regime change invalidates it.
- The paper studies a two-date Bermudan put. Extending to path-dependent or continuous rebalancing is not covered.

`[TENTATIVE]` — one paper, one author, no independent replication.
