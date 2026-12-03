---
title: "Human-steered recursive improvement — the proxy is the product"
type: concept
related:
  - sources/arxiv-2611.37759-human-steered-recursive-improvement.md
  - concepts/continual-harness-online-self-improvement.md
  - concepts/harness-updating-vs-benefit-nonmonotonic.md
  - concepts/simulation-oracle-test.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: what does an autoresearch loop look like when the real score is slow, expensive and rationed?

Synthesised from one source: @sources/arxiv-2611.37759-human-steered-recursive-improvement.md (2611.37759).

## Narrative

Three assumptions break when autoresearch meets real research:

1. The score is cheap, so it can guide every step.
2. Runs last days.
3. People leave after launch.

The paper drops all three and still improves for a month.

### The structure

Two harnesses: a **general human-interaction harness** and an **autoresearch harness**. The humans steer and edit both. A local **proxy grader** stands in for the rationed official grader. Promising results go to the official grader, which allows two submissions a day.

The output is not only a model. It is a model **plus an improving proxy**.

### The finding

The score rose from 0.1041 to 0.2342 on validation, top 8.4%, for about $7,703. The proxy's correlation with the official score rose from **0.24 to about 0.8**. `[TENTATIVE]`

The authors attribute the sustained gain to improving the proxy and the harness, not to proposing better methods. When the real evaluator fires twice a day, the only steering signal between firings is the proxy. A better proxy is therefore the highest-leverage artefact.

### What humans contributed

Measured, not asserted:

- **Interpreting official results helped more than proposing methods.**
- **A few short messages a day were enough.**

That is a minimal interface: the human reads the rare true signal and says what it means. The machine does the search.

### Why this is the honest form of RSI

A fully detached loop with a cheap, gameable evaluator is a machine for optimising the evaluator. Put a human at the true signal, keep the proxy correlated with it, and the loop can run for a month without drifting.

### Fit here

- Applies to any loop gated by a slow reviewer, which includes code review and publication.
- The measurable proxy correlation is the check that a self-improving loop has not decoupled from reality.

### Limits

- One challenge, one team, one month. Correlation 0.8 is good, not proof.
- Cost is reported, not audited.

## Snippets

> "Improving this proxy and the harness sustained the rise in score." [Source: arxiv-2611.37759 p.1]

> "Interpreting the official results helped more than proposing methods, and a few short messages a day were enough to steer the campaign." [Source: arxiv-2611.37759 p.1]
