---
title: Persistent LLM trading agent benchmark — account state, harness memory, leakage control
type: concept
related:
  - sources/arxiv-2612.36412-sortinostreet-evaluating-persistent-llm-traders.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: how do you evaluate an LLM agent that trades across days, when positions and memory carry over?

From SortinoStreet (arXiv 2612.36412), which couples a persistent brokerage-style account with the DayWeave reference harness.

## Narrative

A single-shot trading question tests analysis. A persistent trading agent must also carry capital, open orders, and its own notes across sessions. SortinoStreet tests that shape in two modes: broker-connected paper trading and a local minute-bar backtest.

Three design choices matter for any harness evaluation:

| Choice | SortinoStreet implementation |
|--------|-------------------------------|
| Persistent state | Cash, positions, and working orders carry across sessions; up to 4× buying power, shorts, margin, fees |
| Harness memory | DayWeave keeps three tiers of agent-maintained memory across fresh conversations: recent notes, daily plans, cross-day experience |
| Leakage control | Models are evaluated only on market periods after their release date |

The result is a sharp separation between return and process. Only four of eight frontier models were profitable in 15 paper-trading sessions. In longer backtests, top Sharpe and Sortino ratios came from a low-exposure model (2.09% average gross exposure), not from the highest-return model. Every model stayed below 40% average gross exposure, which explains why most agents trailed passive equity indices in a rising market. Capital commitment separated profitable accounts from unprofitable ones more clearly than trade count.

For Cemini, the transferable lesson is that a persistent-state benchmark needs an explicit memory contract and a leakage cut-off. The DayWeave pattern — fresh context, three memory tiers, on-demand skills — is a reusable harness template for any multi-day agent evaluation.
