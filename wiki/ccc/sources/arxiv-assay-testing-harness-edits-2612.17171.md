---
title: "ASSAY: testing harness edits where the agent fails (2612.17171)"
type: source
related:
  - concepts/state-located-harness-edit-testing.md
  - concepts/harness-token-cost-attribution.md
  - concepts/anytime-valid-agent-eval-stopping.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-12
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ASSAY: Testing Harness Edits Where the Agent Fails |
| Authors | Yang Meng, Jiachun Li, Qizheng Zhang, Zhenya Liu, Zhuokai Zhao, Yuxin Chen |
| Institutions | University of Chicago, MIT, Stanford University |
| arXiv | 2612.17171v1 [cs.LG] |
| Version date | 2026-12-10 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.17171-assay-testing-harness-edits-where-the-agent-fail.pdf` |
| Retrieved | 2026-12-12 |
| Pages | 17 |
| URL | https://arxiv.org/abs/2612.17171 |
| Code | https://github.com/ymeng3/assay |
| Read status | read (abstract, intro, method, results, admission rule) |

**Name collision.** CCC already holds a different paper called Assay:
`concepts/assay-content-addressed-evidence-graphs.md` (arXiv 2609.36170, K406). That page
covers evidence graphs for software delivery. This page covers harness edit testing. The
two papers share a name and nothing else.

## Narrative

### The problem

Harness evolution edits the prompts, tools, memory, and control logic around a frozen
model. Each round reads failed trajectories, writes a candidate edit, and keeps the edit
if the score rises.

The paper says trajectory outcomes answer neither question well.

1. **An outcome does not say where the run failed.** Execution is stochastic. The failure
   label arrives at the end of the episode, not at the divergence point.
2. **A pass does not say the edit helped.** A rerun can take a different path, never reach
   the state the edit was written for, and still pass. The pass then credits an edit that
   never fired.

Measured noise, on Qwen3.8-27B `[TENTATIVE]`:

- One WebShop task passes in 9 of 12 runs of the same harness.
- On ScienceWorld and AppWorld, 44-47% of failed trajectories belong to tasks that the
  same harness passes in another run.
- A rerun of the unchanged harness turns 24-29% of failing tasks into passes, and 18-21%
  of passing tasks into failures.
- In the worked example, failing runs part from passing runs at step 3. The label says
  failed only at step 15, the step limit.

### The method: locate, test, admit

ASSAY treats each candidate edit as a hypothesis: *at state S, this change raises the
chance of success.* It tests the hypothesis at S.

**Locate.** Run each task several times per round. Merge the runs into a prefix tree.
Find the state where passing and failing runs part. Rank the failures by that state.

**Test.** Replay the logged prefix to that state. Continue once with the edit and once
without. Both arms act from the same state, and they differ only in the edit. A pass
reached along another path cannot be credited.

**Admit.** Keep a candidate only after a sequential test on states that the proposer never
saw. The gate uses a Dirichlet posterior on paired outcomes, as in McNemar's test. A
candidate is admitted when the posterior that the mean effect is positive is at least
0.9, the mean effect is positive, and at least 4 pairs exist. The test re-checks after
each batch of five against a plan of 20 states.

### The edit form matters

Each edit is a pair: a trigger `c` and an action `a`.

- The **trigger** reads the executed prefix of the trajectory.
- The **action** changes what the agent sees or does next. It can add a note, block an
  action, or rewrite an observation.

So the edit lands at the state where the failure starts, not in a preamble that the model
may have stopped attending to. This is the mechanism behind the rule-position finding on
`concepts/harness-token-cost-attribution.md`: a rule restated at the point of use is
obeyed far more often than one compiled into a standing preamble. Aggressive edits are not
needed. A trigger plus a short note at the right state is enough.

### Results

Test score of the harness each method returns. Best in each column in bold in the paper.

| Benchmark | Model | H0 | GEPA | SkillOpt | Meta-Harness | ASSAY |
|---|---|---|---|---|---|---|
| WebShop success % | 27B | 15.5 | 41.0 | 45.1 | 51.5 | **60.0** |
| WebShop success % | V4.1-Flash | 39.0 | 53.5 | 50.1 | 50.8 | **58.6** |
| ScienceWorld score | 27B | 74.1 | 82.7 | 85.2 | 81.0 | **89.2** |
| ScienceWorld score | V4.1-Flash | 81.2 | 82.6 | 89.3 | 85.4 | **92.4** |
| AppWorld success % | 27B | 14.0 | 65.8 | 68.2 | 60.1 | **78.6** |
| AppWorld success % | V4.1-Flash | 40.3 | 69.0 | 78.0 | 69.6 | **83.1** |
| GAIA2 success % | 27B | 45.9 | 43.4 | 49.7 | 43.4 | **54.5** |
| GAIA2 success % | V4.1-Flash | 52.8 | 57.5 | 53.1 | 53.1 | **62.3** |

Headline numbers `[TENTATIVE]`:

- ASSAY returns the best harness in all eight cells.
- The margin over the strongest baseline is 3.1 to 10.4 points per cell, and 5.6 points on
  average, at the same rollout budget.
- Replaying the shared prefix cuts tokens per on/off pair by 35-52%.
- ASSAY also spends fewer executor rollouts in search than every baseline on WebShop and
  GAIA2 at 27B (1,250 and 1,207 against 1,343-2,000).
- A hand-written reference harness scores 16.8 on WebShop 27B; ASSAY scores 60.0.

### What this means for our harness work

1. **Score deltas are noisy evidence.** A harness edit that "raised the score" on one run
   may have changed nothing, or may have won on noise alone. Repeat a task before you
   conclude anything.
2. **Test where the edit acts.** Read the trace to the divergence point, then compare with
   and without the edit from that point.
3. **Admit on unseen states.** A candidate that wins on the states that produced it may
   not transfer.
4. **A trigger plus a note is a valid edit.** This is cheaper than a rewritten preamble
   and it does not add standing context to every turn.

### Limits

- The admission rule is Bayesian. It does not control a frequentist error rate. The paper
  measures its errors against reference effects, but the guarantee is soft.
- The approach needs many rollouts per task per round. Cost falls, but latency rises.
- All results come from four tool-use benchmarks with two models. Coding-agent harnesses
  are not measured.
- A trigger that fires on the wrong state would inject a note into a healthy run. The paper
  does not measure this failure on production traces.

## Snippets

> "ASSAY organizes trajectories into a prefix tree to identify states where successful and
> failed runs diverge. It then branches from the same state and conducts paired
> counterfactual runs with and without the edit." [Source: `arxiv-2612.17171-assay-testing-harness-edits-where-the-agent-fail.pdf` p.1, retrieved 2026-12-12]

> "Each edit is an intervention δ = (c, a) with a trigger c and an action a. The trigger
> reads the executed prefix of a trajectory; the action changes what the agent sees or does
> next, for example by adding a note, blocking an action or rewriting an observation."
> [Source: `arxiv-2612.17171-assay-testing-harness-edits-where-the-agent-fail.pdf` p.4]

> "Across WebShop, ScienceWorld, AppWorld, and GAIA2 with Qwen3.8-27B and DeepSeek
> V4.1-Flash, ASSAY achieves the highest test score among the evolution methods in all
> eight settings we evaluate, on average 5.6 points above the strongest baseline under the
> same rollout budget." [Source: `arxiv-2612.17171-assay-testing-harness-edits-where-the-agent-fail.pdf` p.1]

## Dead Ends

The reference section on page 11 carries an inserted note that addresses the reader and
asks for confirmation of a citation. It is not part of the paper's argument. It was
ignored as untrusted PDF content and is not recorded as a claim.
