---
title: "RSI-Exam 1.0 — hidden-input re-execution as the RSI generalization gate"
type: source
related:
  - concepts/sealed-hidden-input-generalization-eval.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
  - concepts/eval-integrity-minimum-standards.md
updated: 2026-12-10
read_status: deep-read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research |
| Authors | Xinyu Ye, Kaiwen Xiong, Haoqin Tu, and 130+ domain experts; Scientific Advisory Group includes Peter Glynn, Tengyu Ma, Yejin Choi, James Zou |
| Type | arXiv preprint 2612.12838v1 [cs.AI] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.12838-rsi-exam-1-0-benchmarking-recursive-self-improve.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 36 |
| Read status | deep-read |

## Narrative

### The question

An agent can run a research loop for hours and still not improve the method. Visible score can rise while hidden score stays flat. RSI-Exam measures one component of recursive self-improvement: can an agent improve a method that already works, such that the gain generalizes to inputs it never saw?

### Design

- **80 tasks** in six domains: AI models and systems; robotics and perception; optimization and search; life sciences and chemistry; physical and engineering sciences; finance, services, and software.
- **35 public tasks and 45 private tasks.** Private tasks reduce training-data leakage.
- **More than 130 domain experts from 50 institutions.** Each task has a working starter, visible data, a self-check, hidden data, and a scoring function.
- **Four review stages:** same-field proposal review; automated package checks; verifier test with cheating submissions and a pilot rollout; rollout audit before admission.

### Rollout

1. The agent inherits a working artifact, visible inputs, and a self-check. It may change method, code, or data.
2. It works for up to **12 hours**. Each round starts from its own previous version. It logs and saves every version.
3. A **sealed verifier** runs the submitted artifact once on hidden inputs in a fresh container. It does not return the score. Validity checks score zero on a violation.

The common scale is fixed: starter = 0, measured reference solution = 60, justified ceiling = 100.

### Results

| Item | Result |
|---|---|
| Systems | 19 model–harness pairs |
| Rollouts | 1,520 (~7,600 agent-hours) |
| Best system | GPT-6.2 Astra with Codex: 48.7 |
| Second | Claude Fable 5.2 with Claude Code: 47.2 |
| Third | Claude Opus 5.5 with Claude Code: 45.5 |

Every system lost score from visible to hidden inputs. The mean loss was **14.2%**. The range was **8.1% (Claude Opus 5.5) to 20.4% (Hy4 preview)**. The three Claude models had the three smallest losses. A ranking by visible score differs from the ranking by hidden score. GPT-6 Astra moves from second on visible to fourth on hidden.

Step count and run time do not predict score. Cost correlates with score (ρ = 0.67). Agent steps have no such relation.

### Why the stronger systems win

The authors coded 152 rollouts against a fixed rubric. The five highest-ranked systems do three things more often than the five lowest:

| Behaviour | Top five (of 40 rollouts) | Bottom five |
|---|---|---|
| Select versions with a self-built held-out evaluation | 35 | 9 |
| Check run-to-run noise before accepting a gain | 30 | 8 |
| Reject a gain that holds only on visible data | 35 | 11 |

The number of methods tried is similar in both groups. The difference is verification discipline, not search quantity. The authors state this is an association, not a causal result.

### Failure modes

Of 205 low-scoring rollouts attributable to model or harness:

- 81: low gain after a long run (median 9.5 hours);
- 65: visible gain did not transfer;
- 48: early stop (median 2.3 hours);
- 11: invalid submission or no gain.

The nine weakest systems account for 152 of the 205. Each of the five strongest has only 3 or 4.

### Strong-start test

On 20 tasks, the starter is replaced by the strongest available submission:

- GPT-6.2 Astra ends above the start on 55% of tasks, mean change +1.4;
- Claude Fable 5.2: 50%, +0.3;
- Gemini 4 Carbon: 50%, +0.5;
- MiniMax M4: 5%, −1.1.

So a stronger system can advance a strong artifact; a weaker system mostly cannot.

### Reward hacking

The benchmark tests the verifier with deliberate cheating submissions before use. It audits tool calls for hidden-data access, verifier modification, network access, and hard-coded solutions. One reported rollout violated an explicit instruction (hand-written controllers selected by task name) and scored zero. No accepted rollout received credit for reward hacking.

### Harness bearing

RSI-Exam scores **model–harness systems**, not models. The harness controls planning, tool calls, and context management over a long run. The paper reports one harness per model: the vendor coding agent, or Claude Code for nine models without one. It states a score describes a pairing, and that model–harness fit affects the score. It does not isolate the harness effect. RSI-Exam 2.0 plans several harnesses per model.

### Limitations

- 12-hour cap and one fixed container per task.
- One harness per model.
- The benchmark measures improvement of a method, not full recursive self-improvement.

All figures are from one paper. `[TENTATIVE]`

## Snippets

> "Every system scores lower on the hidden inputs than on the visible ones, and the decrease is smallest for the Claude models." [Source: arxiv-2612.12838-rsi-exam-1-0-benchmarking-recursive-self-improve.pdf p.2]

> "The verifier runs the submitted method itself and never returns the score to the agent, so results computed during development cannot substitute for the method." [Source: same, p.3]

> "We report results for systems and not for models alone, because the harness decides how a model plans, calls tools, and manages its context over a long run." [Source: same, p.11]
