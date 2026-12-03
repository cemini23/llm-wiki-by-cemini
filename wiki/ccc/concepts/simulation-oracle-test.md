---
title: "The simulation oracle test — what would a perfect prediction let you do?"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-03-why-llms-may-get-the-scientific-method-before-th.md
  - sources/newsletter-rss-latent-space-2026-12-03-why-you-cant-simulate-depression-in-a-dish-sri-k.md
  - sources/newsletter-rss-latent-space-2026-11-30-your-brain-is-not-ram-your-personality-is-in-the.md
  - concepts/human-steered-recursive-improvement.md
  - concepts/verifiable-deterministic-agent-benchmarking.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: how do you decide whether a model of a complex system is worth trusting?

Synthesised from three thin captures: two Octant episodes and one connectomics episode. All three are show notes only.

## Narrative

The **oracle test** is a question, not a benchmark: *if the model were perfect, what would you be able to do that you cannot do now?*

If the answer is "nothing specific", the model has no use. If the answer is a decision — which experiment to run next, which drug to advance, which patient to stratify — then that decision is the thing to measure.

### Three cases in this batch

- **Virtual cell.** A perfect predictor of cell response would let a team choose the next experiment instead of running the plausible ones. Octant's claim is that **choosing the next experiment** may be learnable before the biology is understood.
- **Brain connectome.** A wiring diagram is not a simulation. The open question in the connectomics episode is what it would take to turn a map into something that predicts behaviour.
- **Depression in a dish.** A dish is a poor model for a behavioural, multi-system condition. The construct bounds what any cellular model can be asked to predict.

All three are single-source and unverified. No numbers are given in any of the three captures.

### The two properties that follow

1. **The evaluation must be blinded.** Octant's OpenADMET uses blind challenges on unseen data. A model tuned against the visible set cannot be trusted on the next one.
2. **The oracle must be rationed or expensive for the test to be honest.** When the real evaluator is cheap, a model optimises it directly. That is the failure the human-steered autoresearch paper avoids by keeping a human at the rationed official signal.

### Fit here

- The oracle test is a cheap first question before any simulation or proxy-eval work.
- The blinded-data rule is the same rule as benchmark maintenance: the test set must not be visible to the thing being tested.

## Snippets

> "The oracle test for a virtual cell: what would a perfect prediction let you do?" [Source: newsletter-rss-latent-space-2026-12-03-why-llms-may-get-the-scientific-method-before-th.md]

> "What would it take to test a brain simulation?" [Source: newsletter-rss-latent-space-2026-11-30-your-brain-is-not-ram-your-personality-is-in-the.md]
