---
title: "Klement on Investing — Success in the UEFA Champions League (2026-12-11)"
type: source
related:
  - concepts/sports-prediction-consensus-agent.md
updated: 2026-12-12
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-klement-2026-12-11-success-in-the-uefa-champions-league.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Success in the UEFA Champions League |
| Author | Joachim Klement (Klement on Investing) |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-klement-2026-12-11-success-in-the-uefa-champions-league.md` |
| URL | https://klementoninvesting.substack.com/p/success-in-the-uefa-champions-league |
| Published | 2026-12-11 |
| Read status | read |

## Narrative

### What the piece covers

The post reports one study on tournament success. It opens with a short personal note about supporting Bayern Munich and about how the Bundesliga is less interesting than the Champions League. That frame motivates the question: what predicts success in the UEFA Champions League or Europa League?

### The study

Gergely Csurilla and Laszlo Csato, of the Hungarian University of Sports Science, used two measures to predict team success:

- **Elo rankings**, which are performance-based.
- **Transfermarkt squad values**, which are an estimate of player market value.

The reported result: both measures predict match outcomes about equally well on scores and goal differences. Klement's conclusion is that a buyer does not need detailed Elo data. The most valuable clubs tend to win the tournament. He ties this to the German saying "Geld schiesst keine Tore" (money does not score goals), and answers it: yes, it does.

The post also notes that Klement's own national-league model failed in the current year. It links to a list, sourced from Transfermarkt, of the ten most valuable teams in this year's Champions League. The list itself is an image and is not readable in the capture.

### Where this belongs

This is a **football-analytics piece, not a betting-market piece**. It contains no odds, no lines, no market prices, no liquidity and no wager strategy. So it stays in `osint-wiki` and does not move to `@gambling-wiki`.

Its one transferable finding is a cheap prior for sports models: squad market value is about as predictive as Elo, at much lower cost. That prior is recorded in `@concepts/sports-prediction-consensus-agent.md`. A betting or prediction-market model can use it as an input; the post itself does not test it against a market price.

### Limits

- The post summarizes the study; it does not link a paper, and this page has not verified the study's sample, method or effect size. `[NEEDS VERIFICATION 2026-12-12]`
- "Both metrics perform similarly" is the author's summary of the study. The exact comparison numbers are not in the post. `[TENTATIVE]`
- The post covers one season's view of one competition. Do not read it as a general law about money and sport.

## Snippets

> "Both metrics perform similarly well in predicting match outcomes. So, no need to spend money on access to detailed Elo rankings." [Source: substack-rss-klement-2026-12-11]
