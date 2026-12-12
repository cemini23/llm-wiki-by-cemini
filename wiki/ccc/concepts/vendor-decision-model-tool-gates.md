---
title: "Vendor decision models as tool-call gates — what to measure"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-10-decision-models-for-security-gemini-leads-jev-is.md
  - concepts/step-level-tool-guardrails.md
  - entities/tools/jev-recipes.md
updated: 2026-12-12
maturity: draft
---

## Raw Concept

Question this page answers: **if we put a small model in front of the agent loop, which
model, and how do we judge it?**

Source: `sources/newsletter-rss-latent-space-2026-12-10-decision-models-for-security-gemini-leads-jev-is.md`.
One study, so all numbers are `[TENTATIVE]`.

## Narrative

### The job

A gate reads a tool call plus its context and returns allow or stop. A trained guard such
as StepGuard (`concepts/step-level-tool-guardrails.md`) and a general decision model do the
same job by different means: the guard is trained on the boundary, the decision model
returns a calibrated probability.

The study compares three vendor decision models on 1,135 labelled calls.

### Selection table

| Need | Model | Why |
|---|---|---|
| Fewest missed attacks, deterministic output | Gemini Decision 1 | 13.8% hard-tier miss, 100% repeat stability, $37/M decisions |
| Lowest latency and cost, tolerant of tuning | Jev 1.14 | 199 ms, $23/M, but 43.1% miss at default and 33.6% repeat stability |
| Stability on hidden-text attacks | Clef | 100% stable, but 2.5x the price of Gemini |

None of the three is safe at default settings on its own. Any of them needs a tuned
threshold and a second check.

### The gates that matter more than the score

1. **Split the errors.** A single accuracy number hides whether the gate leaks attacks or
   blocks real work. Report misses and false blocks separately.
2. **Record confident wrong answers.** An allow at 0.95 or more never reaches a later
   check. Measure the rate and set a baseline.
3. **Test repeat stability.** If the same call returns different probabilities, a fixed
   threshold cannot hold. Jev moved on two thirds of repeat calls.
4. **Run with and without tool results.** A gate that only sees the request behaves
   differently from one that reads the tool output. Gemini reads the request and
   over-blocks; Jev reads the output and misses more when it is hidden.
5. **Fix the prompt before you compare models.** Six prompt presentations moved two models
   10-11 points.

### Fit with the harness

This is a step-level gate, so it belongs at PreToolUse, not at the end of the run. The
cheaper vendor options make a per-call gate affordable at volume, which the workspace
hook economics did not allow before 2026-12.

Two limits:

- Every model failed on mildly reworded attacks. A gate is a filter, not a boundary. It
  cannot replace a release gate that holds irreversible actions.
- The Jev family runs locally (see `entities/tools/jev-recipes.md`). The tested build is
  hosted. Check where inference runs before you assume data locality.

### Open question

No study measures these models on the workspace's own tool surface. `[OPEN QUESTION 2026-12-12]`
The repeat-stability result is a reason to measure before adoption, not to adopt.
