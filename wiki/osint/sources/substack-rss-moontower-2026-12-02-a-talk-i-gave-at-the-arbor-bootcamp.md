---
title: "Moontower Meta — a talk I gave at the Arbor Bootcamp"
type: source
related:
  - concepts/options-theory-as-reasoning-pons-asinorum.md
  - concepts/options-derivatives.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | a talk I gave at the Arbor Bootcamp |
| Author | Kris Abdelmessih (Moontower) |
| Type | Substack, RSS (unpaywalled transcript) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md` |
| Retrieved | 2026-12-02 |
| Published | 2026-12-02 |
| Read status | read (talk plus Q&A) |

## Narrative

### Structure

A talk to Ricki Heicklen's Arbor trading bootcamp, given December 2025 and unpaywalled here. The talk has three parts: how options trading changed from 2000 to now; a set of concepts inside options theory that extend well beyond options; and complete markets and why options matter. [Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]

### Then and now

The author joined SIG in 2000 as a floor trader. At the time there were four option exchanges (AMEX, PCX, CBOE, PHLX) and single listing; today there are about 18 or 19 exchanges. Trading moved from fractions (a sixteenth minimum tick, so at least 6.25 cents wide) to decimals. Volumes rose about 20x, from about 2 million option contracts a day in 2000 to over 40 million today. Margins compressed sharply. The skill shifted from being loud and fast at mental math to coding and mathematics. [Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]

### Three concepts

1. **Value over replacement.** Options formalise opportunity cost. The risk-free rate in Black-Scholes is a hurdle, and the discovery that the risk-free rate is the right discount rate for a replicating portfolio is the clever step.
2. **Explore-exploit and optimal stopping.** American-option exercise is an optimal-stopping problem: exercise early when the expected cash flow exceeds the value of what you give up (the embedded put).
3. **Distributions.** Two stocks both at $100 can have very different option surfaces. A heavily skewed stock's 200 call is worth far more than the other's, so the option market reveals the distribution that the stock price hides. Mean, volatility, skew and kurtosis are the first four moments.

[Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]

### The central idea

The author calls options theory the `pons asinorum` of finance: the bridge that separates capable from incapable reasoners. The core is the web of branching future payoffs, the replicating portfolio, and the cost of that portfolio today. The deepest truth: you cannot eradicate risk, you can only transform its shape. [Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]

### Complete markets

Using Arrow's Impossibility Theorem, he argues markets are a third way, beyond voting and dictatorship, to aggregate preferences. A complete market prices every asset in every state of the world. Absorbing risk at the right price lowers everyone's cost of capital, which enables specialisation and trade. [Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]

### Mainstreaming and the pushback

Options vocabulary is now mainstream (buffered ETFs, VIX, the BOXX box-spread ETF at about $10B AUM). His pushback: the option mindset overextends when it treats money as the ultimate option and people hoard options instead of exercising them. Time is not money, and some things are exclusionary goods. [Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]

### Q&A note

On zero-DTE options: the visible penny is a large share of premium (vig), so the repeat game has negative edge absent a real story. Implied vol is nearly meaningless at zero DTE because vol time and clock time diverge. [Source: substack-rss-moontower-2026-12-02-a-talk-i-gave-at-the-arbor-bootcamp.md]
