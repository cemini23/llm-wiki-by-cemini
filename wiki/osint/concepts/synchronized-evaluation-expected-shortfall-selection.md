---
title: Synchronized evaluation for expected-shortfall model selection under heavy tails
type: concept
related:
  - sources/arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: at a fixed evaluation budget, should candidate models be scored on common inputs or on independent samples when the selection criterion is tail risk (Expected Shortfall)?

From Tenghan Zhong (arXiv 2612.30107, 18 December 2026; accepted at ICLR 2027). Source: `@sources/arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.md`.

## Narrative

Expected Shortfall (ES) depends only on marginal loss distributions. The paper shows that its minimax selection rate also depends on the observation protocol. K candidates and one reference model are evaluated with n observations each. The reference loss has a bounded pth moment with 1 < p < 2, while same-input differences between candidate and reference have uniformly bounded Lr norms with 2 ≤ r ≤ ∞. Individual losses may have infinite variance, but paired contrasts have bounded second moments.

The main result is a minimax separation. Under synchronized evaluation on common inputs, expected simple regret scales as sqrt(log K/n). Under independent sampling it scales as (log K/n)^gamma, where gamma(p,r) = p(1 - 1/r)/(p + 2 - 2p/r) < 1/2. The slower rate persists even with bounded loss differences, a known reference marginal, and known ES quantiles. Pairing each candidate with a reference restores the square-root rate.

Empirical gains appear in three settings. On held-out SOA medical claims (K = 7, n = 8,192), synchronization raises correct-selection probability from 0.144 to 0.831 and cuts mean regret from $4.227 to $0.126. On ARC-Challenge language-model selection, mean regret falls from 0.451 to 0.087. On 1,925 OptionMetrics SPX dates, shared dates lower the selected hedge's ES gap from 2.171 to 0.870 bp of notional.

Limits: fixed candidates, i.i.d. sampling, constants worsen as α approaches 1, and synchronization needs coordination. [TENTATIVE] Author's own experiments. Useful for model-promotion and evaluation design: preserve paired inputs when differences have better moments than marginal scores.
