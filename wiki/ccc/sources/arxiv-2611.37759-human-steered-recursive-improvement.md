---
title: "Human-steered recursive improvement in a month-long virtual cell campaign"
type: source
related:
  - concepts/human-steered-recursive-improvement.md
  - concepts/continual-harness-online-self-improvement.md
  - concepts/harness-updating-vs-benefit-nonmonotonic.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign |
| Authors | Zhiyu Wang, Jinling Yuan, Bingxin Zhou, Jin Li |
| Affiliation | Sapient Intelligence; Shanghai Jiao Tong University |
| arXiv | 2611.37759 [cs.LG] |
| Posted | 2026-11-27 |
| Pages | 30 |
| File | `arxiv-2611.37759-human-steered-recursive-improvement-in-a-month-l.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.37759-human-steered-recursive-improvement-in-a-month-l.pdf` |
| Code | https://github.com/sapientinc/praxist |
| Read status | read (first 8 pages) |

## Narrative

The best treatment in this batch of the **scarce-evaluation** problem. Almost every autoresearch loop assumes that a score is cheap and fast. Real research does not run that way.

### The three assumptions that break

Existing autoresearch systems assume:

1. Every attempt can be scored quickly and cheaply, so the score is both objective and guide.
2. Runs last days or a few weeks.
3. People step aside after launch.

The paper drops all three. The task is the **Virtual Cell Challenge 2026**: the official validation grader allows **two submissions a day**, and a held-out test grader scores each team once, at close. The campaign ran one month with humans present the whole time.

### The system

**PRAXIST-RA** couples two harnesses: a general **human-interaction harness** and the **PRAXIST autoresearch harness**. The human team edits both. That pair is called the **meta-harness**. The agent harness manages an evolving **local proxy** that stands in for the rationed official grader. [Source: arxiv-2611.37759 p.1]

### Results

- The model, VenusCell, raised the official validation score from **0.1041 to 0.2342**.
- Final entry ranked in the top 8.4% (123/1,458) on the validation leaderboard and top 12.6% (102/807) on the test leaderboard.
- Estimated cost **$7,703**.
- The learned proxy's correlation with the official score rose from **0.24 to about 0.8**.

All figures are single-source and `[TENTATIVE]`.

### The finding worth keeping

The gain came from **improving the proxy and the harness**, not from proposing better methods. A better local grader is itself the research output, because it is the only thing that gives a steering signal at two submissions a day.

### What humans actually contributed

The team analysed human involvement. Two results:

- **Interpreting the official results helped more than proposing methods.** The humans added value by explaining what a score change meant, not by inventing the next idea.
- **A few short messages a day were enough** to steer the campaign.

That is a cheap interface: message-level steering, not full co-development.

### Fit here

- Directly relevant to any loop that runs against a slow or rationed evaluator, which includes review-gated work.
- The proxy is a testable artefact: correlation is measurable, and it rose.

## Snippets

> "A human team steers and edits both harnesses, while the agent harness manages an evolving local proxy that stands in for the scarce official evaluation." [Source: arxiv-2611.37759 p.1]

> "We found that interpreting the official results helped more than proposing methods, and that a few short messages a day were enough to steer the campaign." [Source: arxiv-2611.37759 p.1]

## Dead Ends

- **Autoresearch without a human.** This paper is evidence that the fully detached loop is the weak case, not the default.
