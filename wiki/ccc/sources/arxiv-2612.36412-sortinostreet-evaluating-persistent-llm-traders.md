---
title: "SortinoStreet: Evaluating Persistent LLM Traders Against the Tape (arXiv 2612.36412)"
type: source
related:
  - concepts/persistent-trading-agent-benchmark.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.36412-sortinostreet-evaluating-persistent-llm-traders.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SortinoStreet: Evaluating Persistent LLM Traders Against the Tape |
| Authors | Quanfeng Lu, Yike Wang, Shuai Zhong, Jiayan Guo, Sijun He, Ye Luo, Ping Luo |
| Affiliation | The University of Hong Kong; Yuanbao Team, Tencent |
| Type | Preprint, arXiv:2612.36412v1 [cs.CL] |
| arXiv | 2612.36412, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.36412-sortinostreet-evaluating-persistent-llm-traders.pdf` |
| URL | https://arxiv.org/abs/2612.36412 |
| Pages | 26 |
| Read status | read |

## Narrative

### What the paper is

SortinoStreet is an environment for LLM trading agents that covers stocks, ETFs, and options in two modes: broker-connected paper trading and local backtest [p.1]. It ships DayWeave, a reference harness that organizes daily trading routines with agent-maintained memory and skills while keeping model autonomy over research, memory, and execution [p.1].

### Method

- **Persistent account state.** Cash, positions, and working orders carry across sessions. The account supports 4× equity buying power, shorts, margin, collateral, and fees. Paper trading routes to Alpaca paper accounts; backtest matches one-minute bars [p.3].
- **Universe.** 10 U.S. technology stocks, 21 related single-stock ETFs, 8 sector/index ETFs, and listed options [p.3].
- **DayWeave.** Three memory tiers (recent notes, daily plans, cross-day experience) span pre-market, intraday, and post-market phases across fresh conversations [p.1, p.4].
- **Leakage control.** Models are evaluated only on post-release market periods [p.1].

### Key results

- **Prospective paper trading (15 sessions).** Four of eight frontier models finish in profit, from −0.30% to 2.71%. Hy4 preview leads at 2.71%, above SPY (1.39%) but below QQQ (6.57%). Hy4 placed 57 orders for $11.74; GPT-6 Astra spent $235.36 on two trades and lost money [p.6].
- **Long-term backtests (127 sessions over six months).** All nine earlier models trail QQQ in net return. Claude Opus 4.6 has the top mean Sharpe (1.72) and Sortino (3.36) at 2.09% average gross exposure and 3.32% mean return. Kimi K2.5 has the highest return (15.30%) at 16.71% exposure, with standard deviation above its mean [p.6].
- **Exposure.** Every model keeps average gross exposure below 40% [p.6].
- **Decision intervals.** No single interval (20 min to 1 day) is optimal for every model [p.8].

### Why it matters and where it belongs

This is the ccc source for @concepts/persistent-trading-agent-benchmark.md. The harness lesson is that a thin memory-and-skills wrapper around a persistent account is enough to test multi-day agent behavior, and that capital commitment separates profitable accounts from unprofitable ones.

### Limits

Paper trading covers only 15 sessions and cannot be repeated in real time. One-minute bars cannot capture order-book dynamics or market impact [p.9]. Results are one run of one harness; author-only numbers are [TENTATIVE].

## Snippets

> "Across paper-trading and backtest modes, our comprehensive evaluations show that some LLM agents can trade profitably, yet achieving sustained profitability remains challenging." [Source: arxiv-2612.36412-sortinostreet-evaluating-persistent-llm-traders.pdf p.1]

> "Claude Opus 4.6 achieves the highest mean Sharpe (1.72) and Sortino (3.36) ratios, and Kimi K2.5 reaches a Sortino ratio of 2.92, both outperforming SPY (2.80) and QQQ (2.55) on downside-adjusted return." [Source: arxiv-2612.36412-sortinostreet-evaluating-persistent-llm-traders.pdf p.6]

> "Even the most heavily invested agent keeps average exposure below 40%." [Source: arxiv-2612.36412-sortinostreet-evaluating-persistent-llm-traders.pdf p.6]
