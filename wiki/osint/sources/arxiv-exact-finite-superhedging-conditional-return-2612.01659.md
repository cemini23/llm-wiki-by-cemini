---
title: "Exact finite superhedging on conditional return supports under trading constraints (2612.01659)"
type: source
related:
  - concepts/robust-superhedging-conditional-return-supports.md
  - concepts/options-derivatives.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Exact finite superhedging on conditional return supports under trading constraints |
| Author | Wenqing Zhang (College of Mathematical Sciences, China Three Gorges University) |
| Type | arXiv preprint, q-fin.PR |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.01659-exact-finite-superhedging-on-conditional-return.pdf` |
| arXiv | 2612.01659v1, submitted 1 December 2026 |
| Pages | 27 |
| Read status | read |

## Narrative

### The setting

Discrete time. The seller writes a physically settled Bermudan put with two exercise dates, extended to a finite horizon. Trading has a proportional bid-ask spread, cash can be borrowed or lent, and stock positions are bounded. Successive gross returns lie in a finite union of closed boxes. A support model fixes not only each return's range but which successive returns can occur together. [Source: arxiv-2612.01659 p.1]

### The main theorem

When the return support is a finite union of closed rectangles, the superhedging capital on the continuous support equals the capital on a finite endpoint tree. At each observed history, **one common position must cover every box still compatible with that history.** Treating boxes as separate scenarios with separate positions can understate capital. A finite-tree hedge extends to intermediate prices by interpolating the monetary value of the stock position.

The paper also gives a finite-horizon backward recursion, a dual formula for bounded positions, and a bound on shortfall after the price exits its conditional range.

### Results that transfer as reasoning

1. **For a product of return intervals, capital depends only on the endpoints.** The interior of the support does not matter.
2. **Under a short-sale ban**, if the support contains a minimal stock-price path with nonincreasing discounted prices, a cash-only hedge is optimal.
3. **Support inclusion orders capital**, but it does not fix how the capital gap between the bounded-short and no-short regimes moves.
4. **Minimum-capital strategies are not unique.** Per-path loss can vary across the set of optimal hedges.

### The empirical part

361 near-at-the-money SPY, QQQ and IWM put observations. Using the same 51 adjacent return pairs, switching from paired marginal ranges to ranges conditional on the sign of the first return cuts mean superhedging capital by:

| Position regime | Capital reduction |
|---|---|
| Bounded short sales | 24.83 bp |
| No short sales | 58.33 bp |

Then the key caution: **lower capital need not mean lower losses.** Across 355 realized ETF paths (2020-2025) and 45 paths (2026), conditional supports sometimes raised hedging losses outside the support. For one QQQ path starting 9 October 2026, the conditional hedge lost 52.43 bp against 1.94 bp on the product support, and that gap persists across all minimum-capital portfolios. Equal initial funding narrows but does not remove it. [Source: arxiv-2612.01659 Tables 3-5]

### What it does not claim

The author is explicit. The comparisons are **retrospective** and **conditional on the stated trading rules**. They do not identify market prices and give no statistical coverage guarantee. Historical supports are fitted, not forecast. [Source: arxiv-2612.01659 p.1]

### Why it matters for this workspace

It formalises a mistake that is easy to make in any bounded-risk hedging or market-making design: sizing capital from a narrow historical support, then discovering the loss appears outside the support. That lesson applies to the PM/Kalshi retail bot and the XSP vertical workflows. The paper's own numbers are not a backtest of any Cemini strategy.
