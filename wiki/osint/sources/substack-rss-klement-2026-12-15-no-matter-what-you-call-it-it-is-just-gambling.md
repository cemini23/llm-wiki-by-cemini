---
title: "Klement on Investing — No matter what you call it, it is just gambling (2026-12-15)"
type: source
related:
  - concepts/favorite-longshot-bias.md
  - concepts/polymarket-retail-trading-discipline.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-klement-2026-12-15-no-matter-what-you-call-it-it-is-just-gambling.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | No matter what you call it, it is just gambling |
| Author | Joachim Klement (Klement on Investing) |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-klement-2026-12-15-no-matter-what-you-call-it-it-is-just-gambling.md` |
| URL | https://klementoninvesting.substack.com/p/no-matter-what-you-call-it-it-is |
| Published | 2026-12-15 |
| Read status | read |

## Narrative

### The claim

Klement says he has argued before that Polymarket and other prediction markets are poor predictors. Here he goes further: they are "just a form of gambling" and should be regulated as such.

### The evidence cited

Klement points to an analysis by **Cardozo and Riveira-Wildemauwe (2026)** of **588 million trades by 2.48 million accounts on Polymarket**. The study searches for the favorite-longshot bias (FLB).

He gives the historical origin of FLB at horse races: late in the day, losing punters take longshots to recover the day's losses (loss aversion in an unregulated betting environment).

The reported Polymarket result splits contracts at a 90% / 10% implied-probability line:

| Bet type | Implied probability | Equal-weighted average return |
|---|---|---|
| Longshots | below 10% | **-6.3%** |
| Favorites | above 90% | **+0.3%** |

When bets are pooled across markets and **weighted by size**, the average loss on longshots rises to **-19.4%**. Klement's reading: people who bet more money on longshots lose more than the average bettor.

### Where it belongs

This is direct evidence for `concepts/favorite-longshot-bias.md`. It also relates to `concepts/polymarket-retail-trading-discipline.md`. The source is tagged for cross-wiki handling: the gambling angle links to `@gambling-wiki/concepts/favorite-longshot-bias.md`. No edit was made to the target page.

### Limits

- One newsletter summary. The linked paper's sample construction, fee treatment, and significance tests are not in the capture. `[TENTATIVE]`
- The "regulated as such" sentence is opinion.
- The FLB result is a market-inefficiency claim, not a trading rule. The post gives no strategy.

## Snippets

> "I have been on the record showing that Polymarket and other ‘prediction markets’ are terrible at predicting anything. In fact, they neither predict nor are they markets. They are just a form of gambling and, in my view, should be regulated as such." [Source: substack-rss-klement-2026-12-15-no-matter-what-you-call-it-it-is-just-gambling.md]

> "The researchers examined 588 million trades by 2.48 million accounts on Polymarket and looked for the revealing signature of the favourite-longshot bias." [Source: substack-rss-klement-2026-12-15-no-matter-what-you-call-it-it-is-just-gambling.md]

> "If the bets are pooled across markets and weighted by their size, the average loss of people who bet on longshots increases to 19.4%." [Source: substack-rss-klement-2026-12-15-no-matter-what-you-call-it-it-is-just-gambling.md]

## Dead Ends

- No GuruWatcher level and no CeminiSuite parameter. The piece is evidence for a known bias, not a bot rule.
