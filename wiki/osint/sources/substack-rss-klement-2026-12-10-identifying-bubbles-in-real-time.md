---
title: "Klement on Investing — Identifying bubbles in real time"
type: source
related:
  - concepts/bubble-detection-methods.md
  - concepts/ai-capex-financing-cycle-2026.md
  - concepts/osint-newsletter-wave-2026-12-10.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Identifying bubbles in real time |
| Author | Joachim Klement (Klement on Investing) |
| Type | Substack, RSS (complete post) |
| Study named | Grotteria et al. (2026), Cambridge University — textual analysis of The Economist |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-klement-2026-12-10-identifying-bubbles-in-real-time.md` |
| URL | https://klementoninvesting.substack.com/p/identifying-bubbles-in-real-time |
| Published | 2026-12-10 |
| Read status | read |

## Narrative

The post rejects the claim that a bubble is only knowable after it crashes. It sets out three detection methods and gives the numbers each one produces.

### Method 1 — GMO's two-standard-deviation rule

An asset or asset class is in a bubble when its **inflation-adjusted price is more than two standard deviations above its long-term trend**. GMO uses this to call AI a bubble and to stay defensive. Klement notes GMO has called the US market a bubble for years and taken derision for it.

His distinction is the useful part:

- **Knowing you are in a bubble** and **knowing when it pops** are different questions.
- Markets can stay irrational longer than an investor can stay solvent.
- For a bubble to burst, mean reversion must overpower narrative and momentum.

The rule is a level test with no timing content. It can be true for years.

### Method 2 — LPPL models

Log-Periodic Power Law models, popularised by Didier Sornette in *Why Stock Markets Crash*. They come from the dynamics of a complex stochastic system. Klement says a correct fit gives two things: whether the asset is in a bubble, and when it may enter a critical state. The transition is either a crash or a slow deflation through a long sideways move.

He offers no parameter values, fit window, or crash-date output. Do not invent them. [OPEN QUESTION 2026-12-10] — the post names the method and not the calibration.

### Method 3 — the Economist-tone classifier (Grotteria et al. 2026)

A language model reads the **entire Economist archive back to the 1860s** and scores articles about an asset or asset class for a speculative-phase tone. Three models are built from the scores.

The base rate makes the raw signal close to useless:

| Reading | Value |
|---|---|
| Base rate of collapse within six months (historic sample) | about 5.7% |
| Flight of an Economist warning, per article | collapse probability never below 12% |
| Frequency of speculative-episode articles | about one per month |

Newspapers warn too often, because warnings sell. So the paper's claim is narrower: the **change** in bubble probability carries information. That change beat a random signal in **74% of cases** across 170 years, and did well in the last 30 years, flagging the dot-com and housing episodes.

### The current reading

At the end of September 2026:

| Model | AI bubble probability |
|---|---|
| Dynamic model (most sensitive to sentiment change) | about 97% |
| Other two metrics | about 60% each |

The authors place the current reading **above the dot-com bubble and below the housing bubble**. Klement's own read: "that doesn't look good."

### Klement's break condition

He expects the AI trade to break when **capex growth slows** and it becomes clear that revenue growth at firms such as Anthropic is slowing enough that new investment is unprofitable. He calls that an open question and says he is open to being convinced otherwise in 2027.

That is a falsifiable trigger, unlike the level rules. It is also unmeasurable from public data at the cadence needed, because it needs firm-level AI revenue. [OPEN QUESTION 2026-12-10]

### What to take

1. Use the level rule as a **state** flag, never as a timing signal.
2. Use the change in the tone-based probability as the **timing** input, and accept that the absolute probability is inflated by the base rate.
3. Treat any specific crash date as unsupported unless the LPPL fit is shown.

Details of each method, the coefficients recorded, and the limits are on `@concepts/bubble-detection-methods.md`.

## Snippets

> "GMO's definition that an asset class or asset is in a bubble if its inflation-adjusted price is more than two standard deviations above its long-term trend." — [Source: substack-rss-klement-2026-12-10-identifying-bubbles-in-real-time.md]

> "The Economist has an article about a speculative market episode every month, and on average the probability of a collapse within six months is never below 12%, even though the historic average in their sample is about 5.7%." — [Source: same]

> "The dynamic model (which is most responsive to changes in sentiment in The Economist) indicates something like a 97% probability that we are in an AI bubble at the end of September 2026. The other two metrics indicate a bubble probability of around 60%." — [Source: same]
