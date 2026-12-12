---
title: "State-located harness edit testing — locate the divergence, then test with and without"
type: concept
related:
  - sources/arxiv-assay-testing-harness-edits-2612.17171.md
  - concepts/harness-token-cost-attribution.md
  - concepts/anytime-valid-agent-eval-stopping.md
  - concepts/standing-policy-instruction-following-benchmark.md
  - concepts/agent-optimizer-compounding-and-regression-control.md
  - concepts/agent-completion-verification-gates.md
  - sources/newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md
updated: 2026-12-12
maturity: draft
---

## Raw Concept

Question this page answers: **when a harness edit looks like it helped, how do we know it
helped where it acts?**

Source: `sources/arxiv-assay-testing-harness-edits-2612.17171.md` (ASSAY, arXiv
2612.17171, 2026-12-10). Single paper, so the numbers are `[TENTATIVE]`.

## Narrative

### The two errors that score-based evolution makes

Harness evolution keeps a candidate when the score rises. The score is the wrong unit of
evidence for two reasons.

**Location error.** A failed episode does not mark the step that failed. In the paper's
example, passing and failing runs of one WebShop task diverge at step 3, but the failure
label arrives at step 15. A proposer that reads the final state edits the wrong place.

**Credit error.** Under stochastic execution, a rerun can pass without ever reaching the
state the edit targets. The pass then credits an edit that never fired. The paper measures
this directly: rerunning the unchanged harness flips 24-29% of failing tasks to passes and
18-21% of passing tasks to failures. Selecting the best score can select the luckiest
sample.

### The procedure

| Stage | Action | What it buys |
|---|---|---|
| Locate | Run each task several times; merge into a prefix tree; find where pass and fail runs part | A concrete state to test at |
| Test | Replay the logged prefix, then continue with and without the edit from that state | A paired comparison that isolates the edit |
| Admit | Sequential test on states the proposer never saw | Protection against overfitting to the proposing cases |

The admission gate needs four or more pairs, a positive mean effect, and a posterior of at
least 0.9 that the effect is positive. It is Bayesian and does not control a frequentist
error rate. Compare `concepts/anytime-valid-agent-eval-stopping.md`, which asks for a
declared stopping procedure with error control.

### Why the edit form matters more than the edit text

An edit is a trigger plus an action. The trigger reads the executed prefix; the action
adds a note, blocks a call, or rewrites an observation.

This is a machinery for the point-of-use rule, not a new rule. The workspace already holds
the behavioural finding on `concepts/harness-token-cost-attribution.md`: a standing rule in
a preamble was broken in 38% of runs, under 2% when restated at the task, and 84% after
compaction (1,138 runs). ASSAY supplies the mechanical form of "restated at the task":
a trigger that fires at the state where the rule is needed.

Two consequences:

1. Do not rewrite the whole preamble to fix one failure. Add a trigger and a short note.
2. A trigger is only as good as its condition. A trigger that fires in a healthy run
   injects noise. The paper does not measure this on production traces.

### Cost

Prefix replay cuts tokens per on/off pair by 35-52% against a full-trajectory comparison.
More runs per task raise wall-clock time, not token spend.

### Design rules for the workstation harness

1. **Repeat before you conclude.** Run a failing task at least three times before you
   write an edit. If it sometimes passes, the harness is fine and the task is noisy.
2. **Read to the divergence point.** Record the last shared step between a passing and a
   failing run. Write the edit for that step.
3. **Test from the divergence point.** Replay the prefix. Compare with and without the
   edit. Do not compare two full runs from step zero.
4. **Admit on a task the edit was not written for.** An edit that only helps its own case
   is a shortcut.
5. **Prefer a note at the point of use over a preamble sentence.** This matches both the
   ASSAY mechanism and the AGENTS.md rule-position finding.

### Open question

The paper's admission rule is Bayesian and per-candidate. The workspace needs a rule for
how many candidates a round may carry, and when to stop a round. `[OPEN QUESTION 2026-12-12]`

## Snippets

> "A rerun can pass along a path the edit never reaches, and still pass, and the pass is
> credited to the change." [Source: `arxiv-2612.17171-assay-testing-harness-edits-where-the-agent-fail.pdf` p.1, retrieved 2026-12-12]

> "We recast each candidate as a hypothesis that must be located at a state and tested
> there." [Source: `arxiv-2612.17171-assay-testing-harness-edits-where-the-agent-fail.pdf` p.2]
