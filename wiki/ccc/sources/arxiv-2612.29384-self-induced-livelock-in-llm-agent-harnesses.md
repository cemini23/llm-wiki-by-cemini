---
title: "Self-Induced Livelock in LLM Agent Harnesses (arXiv 2612.29384)"
type: source
related:
  - concepts/compaction-harm-predictability.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29384-self-induced-livelock-in-llm-agent-harnesses.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Self-Induced Livelock in LLM Agent Harnesses |
| Authors | Xin Xu, Yuxiang Liu, Yang Liu, Jiayu Lu |
| Affiliation | Carnegie Mellon University; San Francisco State University |
| Type | Preprint, arXiv:2612.29384v1 [cs.SE] |
| arXiv | 2612.29384, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29384-self-induced-livelock-in-llm-agent-harnesses.pdf` |
| URL | https://arxiv.org/abs/2612.29384 |
| Pages | 50 |
| Read status | read |

## Narrative

### What the paper is

This paper shows that an agent harness can force a **self-induced livelock** through context compaction [Source: arxiv-2612.29384-self-induced-livelock-in-llm-agent-harnesses.pdf p.1]. A summary discards a file the model needs; reading it again triggers another compaction that discards a different file.

### Method

- The authors replace the model with a cooperative script that reads missing files and acts as soon as they are present, so a cycle traps even a careful model.
- They predict whether a configuration lets the script finish, using harness code and request sizes from calibration runs.
- They test six released harnesses and add a monitor ("governor") that stops requests after repeated compactions with no new evidence.
- In pi, a 40k-token window with a 16,384 reserve gives a 23,616-token trigger; a full request is 25,322 tokens. With a 20,000-token tail, pi keeps only the last two files.

### Key results

- Pre-registered predictions matched **60 of 62 outcomes** [p.1].
- Loops reproduced in six released harnesses. Four looped until timers expired (180 s in pi). In pi that was **2,731 compactions and 2,730 repeated reads** without a write [p.1, p.2].
- Hermes sent **132 million input tokens** in one run without a result [p.1].
- The governor stopped all **48 scripted loops** and let all **48 control runs** finish; it forwarded **86.8%-99.8% fewer tokens** on loops [p.1].
- Varying pi's compaction size: GPT-5-mini looped in **11 of 40** runs below the reference and **0 of 40** above it [p.1].
- Across 20 harnesses, an LLM classified **2,452 of 6,011** issue reports as loop-related; the share more than doubled from 2025Q1 to 2026Q3 [p.1].

### Why it matters and where it belongs

This is a ccc harness-liveness source for @concepts/compaction-harm-predictability.md. It is a strong empirical case that compaction triggers and guard resets need formal reasoning, not just heuristics.

### Limits

Guard comparisons are observational. At a low trigger the governor stopped 10 GPT-5-mini runs, while separate unguarded runs succeeded in 6 cases; this shows a premature-stop risk but does not measure a false-positive rate [p.1]. Author-only numbers are [TENTATIVE].

## Snippets

> "Predictions registered before testing new file counts or sizes matched 60 of 62 outcomes." [Source: arxiv-2612.29384-self-induced-livelock-in-llm-agent-harnesses.pdf p.1]

> "In one run the Hermes harness sent 132 million input tokens (word fragments) without a result." [Source: ... p.1]

> "On held-out settings it stopped all 48 scripted loops. It let all 48 control runs finish. It forwarded 86.8% to 99.8% fewer tokens on loops than unguarded runs." [Source: ... p.1]
