---
title: "Depth Is a Privacy Surface: Auditing, Unlearning, and Controlling Privacy in Looped Language Models (arXiv 2612.30129)"
type: source
related:
  - concepts/machine-unlearning-privileged-context.md
  - concepts/refusal-and-abstention-direction-geometry.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.30129-depth-is-a-privacy-surface-auditing-unlearning-a.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Depth Is a Privacy Surface: Auditing, Unlearning, and Controlling Privacy in Looped Language Models |
| Authors | Mingchen Li, Xufeng Yang, Zifan Peng |
| Affiliation | University of North Texas; China National Tobacco Corporation Liaoning Province Company; HKUST (GZ) |
| Type | Preprint, arXiv 2612.30129v1 [cs.CR] |
| arXiv | 2612.30129v1, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.30129-depth-is-a-privacy-surface-auditing-unlearning-a.pdf` |
| URL | https://arxiv.org/abs/2612.30129 |
| Pages | 17 |
| Read status | read |

## Narrative

Looped language models iterate a weight-tied core across recurrent steps and can early-exit on easy tokens. Every step decodes through the shared output head. A user can therefore receive an intermediate step. Existing privacy tools inspect only the final step. The authors argue that recurrent depth is itself a privacy surface and pair each step with a matched counterfactual: the pre-fine-tuning checkpoint for membership, exact retraining for unlearning, and full depth for refusal. `[Source: arxiv-2612.30129 p.1]`

### Three blind spots

| Blind spot | Result |
|------------|--------|
| Membership auditing | LOOPTRACE detects fine-tuning membership beyond the strongest single step, up to +0.060 AUROC on ENRON; non-looped controls show at most marginal gains |
| Unlearning | final-step unlearning leaves shallow residual memorization that early exit partly resurfaces; even all-step unlearning keeps gaps to retraining at matched utility |
| Refusal | shallow depth collapses privacy refusal; adaptive early exit loses up to 37 full-depth refusals across 273 risky prompts while average refusal shifts only a few points |
| Step-1 HALTING FLOOR | routes flagged prompts to full depth, cutting losses to at most 2 while preserving benign compute savings |
| Fixed-depth refusal | non-monotonic: Huginn collapses at r = 4 and peaks at r = 12; early exit loses 14–37 refusals |

`[Source: arxiv-2612.30129 p.1, p.6, p.8]`

The evaluation covers five looped models from three families, two non-looped controls, and three entity-disjoint privacy domains. The counterfactual design removes pool-distribution shift, utility collapse and canceling per-prompt refusal flips as explanations. `[Source: arxiv-2612.30129 p.1]`

### Why it matters for this wiki

@concepts/machine-unlearning-privileged-context.md says unlearning must be verified with reworded and indirect probes. This paper adds a new probe axis: the loop step. @concepts/refusal-and-abstention-direction-geometry.md gains a system-level analogue: refusal is not one readout, and an average at full depth can hide per-prompt losses at shallow depth.

### Limits

- Five looped models that expose intermediate readouts. `[TENTATIVE]`
- Three privacy-sensitive domains; membership and unlearning counterfactuals depend on exact retraining.
- The detector covers in-distribution prompts better than out-of-distribution contextual secrets.
- Preprint, author-run.

## Snippets

> "we argue that recurrent depth itself is an exposed privacy surface and introduce a depth-resolved framework pairing each step with a matched counterfactual" [Source: arxiv-2612.30129 p.1]

> "our trajectory auditor LOOPTRACE detects fine-tuning membership beyond the strongest single step (up to +0.060 AUROC on ENRON), whereas non-looped controls show at most marginal gains." [Source: arxiv-2612.30129 p.1]

> "adaptive early exit loses up to 37 full-depth refusals across 273 risky prompts while average refusal shifts by only a few points." [Source: arxiv-2612.30129 p.1]
