---
title: "Coding-agent over-editing — patch size is not the measure, necessity is"
type: concept
related:
  - sources/arxiv-coding-agents-over-edit-2611.34875.md
  - concepts/agent-pr-volume-exceeds-human.md
  - concepts/agent-completion-verification-gates.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/coding-data-market.md
updated: 2026-11-29
maturity: draft
---

## Raw Concept

Question this page answers: when an agent patch is bigger than a developer patch, how much of the extra is unneeded — and can a harness remove it?

Synthesised from one source: `@sources/arxiv-coding-agents-over-edit-2611.34875.md` (2611.34875).

## Narrative

**The reframe.** A larger agent patch is usually treated as over-editing. The paper shows that size alone cannot decide. It measures necessity per changed block, by reverting the block and rerunning the task tests, and it grades developer patches the same way. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.3, p.4]

**The measured rate.** On SWE-bench Verified, the median agent patch changes **2.33×** the developer's lines. On code units alone the ratio is **0.86**. Non-test lines are 1.09×. Mean code necessity is **0.887** for agents against **0.864** for developers. [Source: same p.5]

So the extra size is mostly tests (61% of extra edits) and documentation (13%), not code. On DeepSWE the picture flips: 58% of extra edits are code, and agent necessity (0.797) is level with developers (0.785). [Source: same p.1, p.5]

**The residue that matters.** About **11%** of an agent patch's code units are still unneeded, and **89%** of those change behaviour. A reviewer cannot treat them as cosmetic. [Source: same p.1]

**Failure taxonomy.**

| Axis | Finding |
|---|---|
| Step role | Fix and refine steps write 83% of unneeded code; debug steps write almost none (154 of 3,987 units) |
| Kind | SWE-bench: tests; DeepSWE: code |
| Behaviour | 89% of unneeded code units change behaviour |

[Source: same p.2, p.5]

**Model spread, and no link to success.** Eleven of 18 models leave less unneeded code than developers; three Gemini Flash models leave more. Necessity is unrelated to resolve rate on SWE-bench Verified (Spearman −0.10) and anti-correlated on DeepSWE (−0.59). A higher solve rate does not mean tighter code. [Source: same p.2, p.5]

**Mitigations, and their trade.**

- **Self-audit** (make the agent justify each hunk): 65.7% precision, 35.5% recall, breaks 1.8% of resolved patches.
- **Test-based pruning** (revert a unit whenever the agent's tests plus the repo regression tests still pass): 67.3% recall, 46.3% precision, 89.1% of patches still resolve.
- **Stop at first green run:** NPcode moves only 0.700 to 0.710, because the unneeded code is already there when the agent's tests first pass.

[Source: same p.8]

**Why it bears on review depth.** This wiki already tracks that agent PRs outnumber human PRs and strain review capacity (`@concepts/agent-pr-volume-exceeds-human.md`). This paper adds a quantitative handle: necessity per patch, and a cheap check (revert-and-test) that a harness can run. The practical rule is to measure necessity, not line count, and to prune at the harness after generation. Early stopping and minimality prompts are the two weakest levers.

**Limit.** Necessity is defined by the task tests. On DeepSWE the figure is an upper bound. Behavioural probes are LLM-written. All results use one harness (Copilot CLI). [Source: same p.9]
