---
title: "AI-generated scientific conjectures — the lead funnel and human verification"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how does a lab turn millions of model-generated research leads into
a testable scientific catalog, and who checks the results?

Source: Latent Space AINews, Claude Conjectures (2026-12-18).

## Narrative

Anthropic's Claude Conjectures is an 11-week campaign over public genomic and protein data. The
funnel is the story. Claude agents generated 2.3 million estimated unique leads. Other agents
flagged 331,000 as promising. 60,000 went to a forum for human review; scientists engaged with
about 2,000. Seventeen scientists reviewed 690 highly ranked leads. The study curated 270
conjectures, about 0.012% of the original leads. Agents checked literature and sought
supporting data, and Claude and scientists ranked leads on impact, likelihood of being true,
novelty and quality. Anthropic reports experimental evidence for four selected early examples.
The catalog's overall experimental success rate is unknown. `[TENTATIVE]`

The internal scaling result matters for harness design. In 24 hours, one unreleased Model 7
agent generated more top-rated leads than 100 Opus 5.5 agents. Ten Model 7 agents roughly
matched 100 Mythos 5.2 agents. On a rederivation test with species names hidden, Model 7
recovered the central claim in 99.7% of attempts, Model 4 in 97%, Mythos 5.2 in 91%.

Verification is the bottleneck. In mathematics, Lean can check work without a laboratory. In
biology, experiments need time, equipment and people. Anthropic's answer is to fund the test:
$120,000 cash plus $100,000 in Claude credits per conjecture, up to $100M, with results due
within six months, including inconclusive results. Grantees retain IP and Anthropic has no
publication-approval rights. The open question is how many conjectures independent labs can
confirm, and how fast.
