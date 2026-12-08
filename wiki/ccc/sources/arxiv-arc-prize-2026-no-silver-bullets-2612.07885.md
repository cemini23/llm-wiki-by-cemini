---
title: "No silver bullets for top-ranked ARC-AGI-2 and ARC-AGI-3 agents — a technical report in reverse"
type: source
maturity: draft
read_status: deep-read
updated: 2026-12-08
related:
  - concepts/eval-integrity-minimum-standards.md
  - concepts/system-scaling-harness-agentic-ai.md
  - concepts/baseline-and-metric-calibration.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | No Silver Bullets for Top-Ranked ARC-AGI-2 & 3 Agents |
| Authors | Yi-Chia Chen, Simon Frieder (Fields Model Initiative) |
| arXiv | 2612.07885 [cs.AI] |
| File | `arxiv-2612.07885-no-silver-bullets-for-top-ranked-arc-agi-2-3-age.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.07885-no-silver-bullets-for-top-ranked-arc-agi-2-3-age.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 72 |
| URL | https://arxiv.org/abs/2612.07885 |
| Code | https://github.com/fieldsmodelorg/ARC-Forge |
| Read status | deep-read (abstract, Section 6 harness development, Section 12 lessons) |

## Narrative

Two Kaggle tracks, one open-weight model, no internet, fixed hardware and a time limit. The system scores 87.22 on ARC-AGI-2 (four L4 GPUs, twelve hours) and 75.56 on ARC-AGI-3 (one RTX PRO 6000, nine hours) on the public leaderboards. [TENTATIVE: author-reported; not independently reproduced here]

### The harnesses

**ARC-AGI-2.** Independent agents build and test transformation programs in separate workspaces. A refiner reads their solutions and revises the candidate output. There is no shared scratch pad between solvers.

**ARC-AGI-3.** Test-time learning happens only in the context and the agent's own files. Each agent tests a hypothesis about a game's rules with short action batches, then records confirmed rules, ruled-out hypotheses and reusable scripts in files that persist across context windows. No weights are trained on the test games. There is no learned exploration policy.

Both pipelines run on an adapted Codex runtime. Serving work is a separate stack: expert pruning, three-bit expert quantization, quantization-aware distillation, a SGLang fork that keeps sparse-attention history in host memory and session state across tool calls, and a speculative drafter trained on agent trajectories.

### The development loop is the interesting part

Neither harness was designed up front. Both evolved over two months through a human-in-the-loop recursive self-improvement loop. [Source: arxiv-2612.07885-no-silver-bullets-for-top-ranked-arc-agi-2-3-age.pdf p.19]

| Step | Who |
|------|-----|
| Read complete traces (not samples); attach a line number and verbatim quote to each finding | LLM agents |
| Count the suspected mechanism across all episodes, then propose and implement a change behind a flag | LLM agents |
| Set direction, state the hypothesis, fix the comparison protocol and the measure | Human |
| Run paired A/B against the noise floor; accept or revert; keep negative results for the next version | Human |

A finding passed three checks before it caused a change: quote check, interpretation check, frequency check across all episodes. The paper is explicit that some directions credited to the author were themselves reactions to an LLM finding.

### What failed

The report records failures by type, and that is its most reusable feature.

- **Negative results** (Table 15): task augmentation (rotation, flip, recoloring) scored 82.64 against a plain 83.98 ± 1.91 baseline. Chunked grid rendering lost 10.7 points and added 45% tokens. Reasoning in Chinese won 25 paired tasks and lost 66 (p = 2.0e-5). A workspace toolkit cut tokens 5.1% for no score change. 4-bit KV cut KV bytes 48.4% but added 17–22% generated tokens.
- **Retracted conclusions** (Table 16): in every case the first number was real and the attribution was wrong. Four were instrument faults, one a confounded flag, two measured the wrong quantity. The common fix was "a control that should have shown nothing": an identity rewrite, a run with only the suspect flag changed, or a microbenchmark at the production shape.
- **Silent failures** (Section 12.3): wrong NVFP4 scale layout gave finite results correlated with the right ones. A missing drafter dispatch entry left the model running unquantized. A shared tensor view garbled 8 of 32 outputs. A stock sparse-attention ring used the wrong key for 84% of generated tokens. A Liger MoE gradient was 55–65% wrong while the trainer ran normally. A taint scanner printed `tainted=0 CLEAN` on streams it could not parse.

All of these produced plausible output without raising an error. Reference comparisons, positive controls and trace inspection found them; basic execution checks did not.

### The thesis

Top-ranked performance came from many complementary choices across design, inference and training. No single component carried it. The authors say this plainly and the evidence supports it: the ablation table is mostly small or negative deltas, and the largest wins come from serving work and from the human-set comparison discipline.

### Reading for this wiki

The report is less a capability claim than an evaluation-method document. Three parts transfer:

1. **Keep negative results in the artefact.** A table of what did not work is what makes the positive claims checkable.
2. **Hold a control that should show nothing.** This is the same rule as `@concepts/eval-integrity-minimum-standards.md`, stated as a measurement procedure rather than a disclosure norm.
3. **Files across context windows are a real memory design.** The ARC-AGI-3 harness keeps its learning in written files, not in a growing transcript. This is the persisted-workspace pattern, and it is one of the few parts that would transfer to an ordinary coding agent.

## Snippets

> "Taken together, our results show that there is no silver bullet: top-ranked performance comes from many complementary design, inference and training choices, not from any single component." [Source: arxiv-2612.07885-no-silver-bullets-for-top-ranked-arc-agi-2-3-age.pdf p.1]

> "In every case the first number was real and its attribution was wrong." [Source: same file, p.47]

> "The following faults produced plausible output without raising an error." [Source: same file, p.47]
