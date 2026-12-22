---
title: "Bubble detection in real time — three methods and the numbers each publishes"
type: concept
related:
  - sources/substack-rss-klement-2026-12-10-identifying-bubbles-in-real-time.md
  - concepts/ai-capex-financing-cycle-2026.md
  - concepts/osint-newsletter-wave-2026-12-10.md
  - sources/substack-rss-klement-2026-12-22-why-ai-models-threaten-to-make-sheep-of-us-all.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: can a bubble be identified before it bursts, and what measurement does each published method actually give?

Built from Klement's summary of three approaches, one of them the Grotteria et al. (2026) texture analysis of The Economist. No coefficient here is invented. Where the source gives no number, the page says so.

## Narrative

### Separate the two questions

- **State:** is this asset in a bubble now?
- **Timing:** when does the reversion arrive?

Every method below answers the first well or badly. Only LPPL claims the second, and the post gives no fit for the current episode. A bubble state can persist for years. An investor who is right on state and wrong on timing is still insolvent, so the two answers must be scored separately.

### Method 1 — two standard deviations above trend (GMO)

| Parameter | Value |
|---|---|
| Measure | Inflation-adjusted price versus long-term trend |
| Threshold | More than 2 standard deviations above trend |
| Output | Binary state |
| Timing content | None |

This is the cheapest test to run and the easiest to reproduce. Its weakness is the trend definition and the lookback, which the source does not specify. A 2 SD reading on a 30-year trend and on a 100-year trend are different claims. [OPEN QUESTION 2026-12-10]

### Method 2 — LPPL (log-periodic power law)

Origin: Didier Sornette, *Why Stock Markets Crash*. The model comes from the dynamics of a complex stochastic system. A correct fit is meant to show both bubble state and a critical time, at which the asset crashes or deflates slowly sideways.

What the source supplies: the name, the lineage, and the two possible exit paths. What it does not supply: the fit window, the damping parameter, the critical-time estimate, or a current reading. Do not attach numbers to this method without a source. [OPEN QUESTION 2026-12-10]

### Method 3 — tone of The Economist (Grotteria et al. 2026)

An AI model reads the full Economist archive from the 1860s and scores each article about an asset class for speculative-phase tone. Three model variants produce probabilities.

The raw signal is contaminated by editorial bias:

| Statistic | Value |
|---|---|
| Historic base rate, collapse within six months | about 5.7% |
| Warning-article implied probability, never below | 12% |
| Speculative-episode articles | about one per month |

So a warning is roughly twice the base rate, and a warning appears every month. A model that fires constantly is not a timing tool.

The paper's actual claim is about **changes** in probability:

| Statistic | Value |
|---|---|
| Share of cases where the change beat random | 74% |
| Sample length | 170 years |
| Performance in last 30 years | strong; flagged dot-com and housing |

### The September 2026 reading

| Model | AI bubble probability |
|---|---|
| Dynamic (most sensitive) | about 97% |
| Other two | about 60% each |

Ordering across episodes, per the authors: **dot-com < current < housing**. That is a state reading, not a timing call.

### The composite test a reader can run

1. Compute method 1 on the asset. Record the trend definition and lookback with the answer.
2. Take the **change** in method 3, not the level. Compare it against its own history.
3. Ask what would make the narrative break. Klement's answer for AI is a slowdown in capex growth plus evidence that AI revenue growth cannot pay for the investment. That is a fundamental trigger, and it is testable against quarterly capex guidance and disclosed AI revenue.
4. Do not treat any of the three as a crash date.

### Relation to the AI capex evidence

`@concepts/ai-capex-financing-cycle-2026.md` holds the spending side of the same question: 2026 hyperscaler capex guidance near $735B, and several firms running negative free cash flow. A capex slowdown is visible in that series first. That makes the capex series the operational trigger and the bubble methods the state flag.

## Snippets

> "An asset class or asset is in a bubble if its inflation-adjusted price is more than two standard deviations above its long-term trend." — [Source: substack-rss-klement-2026-12-10-identifying-bubbles-in-real-time.md]

> "The variation in bubble probability is better than random in 74% of all cases going back 170 years." — [Source: same]

> "The current values are higher than for the dot-com bubble but somewhat lower than for the housing bubble." — [Source: same]
