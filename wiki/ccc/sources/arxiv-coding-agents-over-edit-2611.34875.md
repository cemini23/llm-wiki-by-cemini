---
title: "How much do coding agents over-edit, and why? (Delta Residue Attribution)"
type: source
related:
  - concepts/coding-agent-over-edit-necessity.md
  - concepts/agent-pr-volume-exceeds-human.md
  - concepts/agent-completion-verification-gates.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches |
| Authors | Aakash Goel, Benjamin Steenhoek, Yu Hu (Microsoft) |
| arXiv | 2611.34875 (cs.SE) |
| File | `arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 30 |
| URL | https://arxiv.org/abs/2611.34875 |
| Read status | read (abstract, method, all results, discussion) |

## Narrative

The paper tests the common claim that coding agents over-edit. Patch size alone cannot settle it: a big patch may be big because it adds tests, or because the model rewrote code it did not need to touch. The authors build a method that decides **necessity per block of changed lines**.

**Method — Delta Residue Attribution (DRA).** Four steps:

1. **Replay.** Re-run the agent's file edits on the base repo and record line-level blame after every step. 96.7% of SWE-bench Verified trajectories replay exactly.
2. **Unit provenance.** Split the final patch into units (contiguous changed blocks in one file). Trace each unit to the latest step that wrote any of its lines.
3. **Step-role labeling.** Label that step DEBUG (explore, reproduce, probe), FIX (fix, refine), or CLEANUP. Two deterministic rules run first; an LLM judge labels the rest.
4. **Necessity grading.** Revert the unit, rerun the task tests. If the patch still passes, the unit is UNNEEDED. A behavioural probe checks units the tests do not exercise. Developer patches are graded the same way, so the comparison is fair.

The headline metric is **NPcode**: the share of code units that are needed. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.3, p.4]

**Corpus.** 7,660 resolved trajectories from 18 frontier models through the GitHub Copilot CLI: 6,728 on SWE-bench Verified and 932 on DeepSWE. Developer baselines were graded on 470 SWE-bench Verified instances and 103 DeepSWE tasks. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.5]

**Measured over-edit rate.** The picture splits by file type:

| Measure (SWE-bench Verified) | Value |
|---|---|
| Median lines changed vs developer | 2.33× |
| Code units only, ratio vs developer | 0.86 |
| Non-test lines, median ratio | 1.09 |
| Mean NPcode, agents | 0.887 |
| Mean NPcode, developers | 0.864 |
| Mean unneeded code units per agent patch | 11% |
| Unneeded units that change behaviour | 89% |

So agent patches are 2.33× larger, but most of the extra lines are not code. 61% of the extra edits on SWE-bench Verified are tests and 13% are documentation. On code alone the agent writes slightly less than the developer baseline. On DeepSWE the extra edits are 58% code, and mean NPcode is 0.797 for agents against 0.785 for developers. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.1, p.5]

**Model spread.** On SWE-bench Verified, 11 of 18 models leave less unneeded code than developers, four show no significant difference, and three leave more (Gemini 3.8, 3.7 and 3.6 Flash). On DeepSWE no model is significantly above the developer baseline. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.2, p.5]

**Failure taxonomy — where the residue comes from.**

- By step role: fix and refine steps write **83%** of the unneeded code. Debug steps write almost none — 154 of 3,987 code-residue units.
- By kind: on SWE-bench Verified the largest extra category is tests; on DeepSWE it is code.
- By behaviour: 89% of unneeded code units change behaviour, so a reviewer cannot skip them as harmless.

[Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.2, p.5]

**Necessity does not track success.** On SWE-bench Verified, NPcode and resolve rate are unrelated (Spearman −0.10). On DeepSWE they are negatively correlated (Spearman −0.59, p = 0.01). A model that resolves more tasks is not the model that writes tighter code. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.2, p.5]

**Mitigations, measured.**

| Approach | Recall | Precision | Patches still resolving |
|---|---|---|---|
| Ask the agent to audit its own diff | 35.5% | 65.7% | 98.2% (breaks 1.8%) |
| Prune with agent tests + repo regression tests | 67.3% | 46.3% | 89.1% |
| Prune with agent tests only | 66.5% | 39.6% | 86.6% |
| Stop at first all-green run | — | — | 97.3%; NPcode 0.700 → 0.710 |

The two post-generation routes trade precision for recall. Self-audit rarely drops needed code but finds about a third of the unneeded code. Test-based pruning finds about two thirds but drops needed code more often. **Stopping early barely helps**, because most unneeded code is already in the patch when the agent's own tests first pass. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.8]

**Secondary finding on tests.** Agent-added tests catch 68% of injected bugs, against 77% for the task tests. 5% of injected bugs are caught only by the agent's tests and missed by the task tests. So the test edits that inflate patch size carry real value. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.1]

**Recommendations.** Report code necessity next to resolve rate. Grade developer and agent patches the same way. Address over-editing through model training (drop test-unneeded units from SFT trajectories) and harness-level pruning, not through minimality prompts. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.9]

**Limits.** Necessity depends on the oracle. On DeepSWE the necessity figure is an upper bound on unneeded code. Units are reverted one at a time. Behavioural probes are LLM-written. The study covers resolved patches only, with one harness (Copilot CLI), and SWE-bench Verified is Python-only. [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.9]

## Snippets

> "Agent patches do change more lines than developers'; on SWE-bench Verified the majority of extra edits add tests (61%) and documentation (13%) while on DeepSWE, most extra edits are code (58%)." [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.1]

> "Code necessity differs substantially by model; it is unrelated to resolve rate on SWE-bench Verified and negatively correlated with it on DeepSWE (Spearman −0.59, p = 0.01)." [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.1]

> "We recommend that benchmarks report code necessity next to resolve rate and that over-editing be addressed through model training and harness-level pruning." [Source: arxiv-2611.34875-how-much-do-coding-agents-over-edit-and-why-an-e.pdf p.1]
