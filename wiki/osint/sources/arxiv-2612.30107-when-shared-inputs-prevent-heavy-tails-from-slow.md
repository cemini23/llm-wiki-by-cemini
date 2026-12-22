---
title: "When Shared Inputs Prevent Heavy Tails from Slowing Model Selection: A Minimax Separation (arXiv 2612.30107)"
type: source
related:
  - concepts/synchronized-evaluation-expected-shortfall-selection.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | When Shared Inputs Prevent Heavy Tails from Slowing Model Selection: A Minimax Separation |
| Authors | Tenghan Zhong (University of Southern California) |
| Type | Preprint, ICLR 2027, arXiv 2612.30107v1 [stat.ML] |
| arXiv | 2612.30107, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf` |
| URL | https://arxiv.org/abs/2612.30107 |
| Pages | 39 |
| Read status | read |

## Narrative

The paper compares two ways to select the best model by expected shortfall (ES): evaluate all K candidates on the same n inputs (synchronized), or draw n inputs independently per candidate. The reference loss has bounded pth moment with 1 < p < 2, while same-input contrasts have bounded Lr norms with 2 ≤ r ≤ ∞. [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf pp.1-2]

**Minimax rates.** For K ≥ 8 and large n/log K, expected simple regret scales as sqrt(log K/n) under synchronized evaluation, and as (log K/n)^γ under independent evaluation, where γ(p,r) = p(1-1/r)/(p+2-2p/r) < 1/2. The penalty persists even with bounded loss differences and known reference distribution and ES quantiles. [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf pp.1-2]

**Empirical cases.** On held-out SOA medical insurance claims (K = 7, n = 8,192, α = 0.95), synchronization raises correct-selection probability from 0.144 to 0.831 and cuts mean simple regret from $4.227 to $0.126 with replacement. Without replacement it raises PCS from 0.447 at n = 512 to 0.968 at n = 32,768, while independent PCS stays at 0.139-0.161. On ARC-Challenge at n = 512, mean regret falls from 0.451 to 0.087 (Mistral excluded). [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf pp.8-9]

**SPX option-hedging case.** Across 1,925 OptionMetrics dates, five fixed one-day delta rules hedge the same short call. At equal evaluation budget, shared dates lower the selected hedge's ES gap to the full-panel minimum from 2.171 to 0.870 bp of initial index notional (paired reduction 1.301 bp). [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf p.9]

**Limits.** Theory assumes fixed candidates and i.i.d. sampling; constants worsen as α approaches 1; synchronization needs coordination and can reduce distinct inputs at a fixed budget. [TENTATIVE] Author's own experiments and proofs. [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf p.10]

**Fit.** New concept `@concepts/synchronized-evaluation-expected-shortfall-selection.md`. It is directly relevant to model-promotion and evaluation design.

## Snippets

> "For K candidates and one reference, we characterize model selection under synchronized evaluation on common inputs and independent evaluation, using the same marginal loss distributions and n observations per model." [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf p.1]

> "On held-out medical claims, synchronization raises correct-selection probability from 0.144 to 0.831 at equal cost." [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf p.1]

> "The mean gap falls from 2.171 to 0.870 bp of initial index notional (paired reduction 1.301 bp, 95% interval [1.231, 1.379] conditional on the panel)." [Source: arxiv-2612.30107-when-shared-inputs-prevent-heavy-tails-from-slow.pdf p.9]
