---
title: Podcast sentiment as a lagging measure of retail attention
type: concept
related:
  - sources/substack-rss-klement-2026-12-08-podcasts-are-for-amateurs.md
  - concepts/market-structure-efficiency-and-edge-decay.md
updated: 2026-12-08
maturity: draft
---

## Raw Concept

Question this page answers: does stock discussion on investment podcasts forecast returns, or only reflect them?

Built from one secondary summary of Wecks and Laudi (2026), read through Klement on Investing (2026-12-08).

## Narrative

**The test.** Parse investment-podcast transcripts, extract stock discussions (more than 100,000), and measure the effect on price, turnover and ownership. Then compare a podcast sentiment series with a rolling 13-week market return.

**The result.** On a discussion day, turnover and absolute return both rise. Retail turnover and retail ownership rise too. Part of the effect is an earnings-day composition effect, but the reaction stays larger after controlling for earnings.

**The decisive chart.** Podcast sentiment tracks the past 13 weeks of market return. Hosts turn optimistic after a rise and pessimistic after a fall. There is no forecast content, and following the sentiment does not beat the market.

**The mechanism.** A podcast is a megaphone. It routes an existing narrative to retail investors, so it amplifies flow without adding information. The same is true of most attention channels.

**The general rule.** A sentiment series must be tested against lagged returns before it is called a signal. If sentiment explains past return better than future return, it is a lagging indicator. This test is cheap and should run before any text-derived feature enters a model.

**Limits.** One secondary account. No sample sizes, no event-window length, no cost model. The 13-week window is the only stated parameter. All figures are `[TENTATIVE]`.

## Snippets

> "the reaction to earnings is more pronounced for stocks that are discussed on podcasts than on earnings release days when the same stock is not discussed" — [Source: substack-rss-klement-2026-12-08-podcasts-are-for-amateurs.md]
