---
title: "Coding Agents Are Zero-Shot Coordinators"
type: source
related:
  - concepts/coding-agent-policy-synthesis.md
  - concepts/code-as-agent-harness.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Coding Agents Are Zero-Shot Coordinators |
| Authors | Shashank Reddy Chirra, Ryo Nakahashi, Shimon Whiteson, Jakob Foerster |
| Affiliation | BOLD, University of Oxford; Sony Interactive Entertainment |
| arXiv | 2611.37528 [cs.LG] |
| Posted | 2026-11-27 |
| Pages | 55 (preprint) |
| File | `arxiv-2611.37528-coding-agents-are-zero-shot-coordinators.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.37528-coding-agents-are-zero-shot-coordinators.pdf` |
| Code | https://shshnkreddy.github.io/coding-agent-zsc |
| Read status | read (first 8 pages) |

## Narrative

A multi-agent reinforcement learning paper with one finding that transfers: **an off-the-shelf coding harness beat the research algorithms**.

### The claim

Zero-shot coordination (ZSC) asks independent agents to cooperate with unseen partners, including humans. The standard fix is a new coordination algorithm. On the newer benchmarks, Overcooked V2 and Yokai, those algorithms either do not apply or score low.

The authors skip the algorithm and use a **coding agent**: an LLM paired with an off-the-shelf coding harness and runtime. The agent writes its policy as executable code and refines that code using **only self-play feedback**. This reaches state-of-the-art on both benchmarks. [Source: arxiv-2611.37528 p.1]

### Why the framing matters

Earlier work (Hayler et al., 2026) using GPT-5.2 found that LLM-generated policies failed at ZSC. Those policies were written in **one forward pass**. The difference here is the loop: generate code, run rollouts, read the result, edit the code. The harness supplies the iteration, not the model.

That is the same conclusion reached from a different direction in this batch: harness capability, not model capability alone, drives the result.

### Conventions in natural language

ZSC assumes agents cannot agree on conventions before the task. Many human settings do not work that way: Hanabi players agree on hint conventions, and football teams agree on positions.

The authors extend ZSC by giving the agent the shared convention as **natural language**. In Hanabi, given human conventions, coding agents beat baselines in cross-play against the Will-Hanabi bot. Using the generated policies to guide convention selection during self-play gives the highest cross-play against both Will-Hanabi and AH2AC2, the latter trained on human gameplay logs. [Source: arxiv-2611.37528 p.1]

### Fit here

- Supports the position that a coding harness is a general-purpose task engine, not only a code editor.
- The self-play-only refinement loop is a cheap pattern: no human labels, no reward model, only environment feedback.
- Weak fit for the Cemini stack. There is no coordination benchmark in use, and the domains are games. The transferable part is the pattern, not the numbers.

**Caveat.** Game benchmarks. The wins are relative to MARL baselines, not to other LLM agents.

## Snippets

> "Coding agents, which pair an LLM with an off-the-shelf coding harness, achieve state-of-the-art results on both benchmarks by generating policies as code and refining them using only self-play feedback." [Source: arxiv-2611.37528 p.1]

> "Whereas prior work generated policies in a single forward pass, we use an off-the-shelf coding harness and runtime environment to enable iterative refinement through rollouts." [Source: arxiv-2611.37528 p.2]

## Dead Ends

- **Treating this as an agent-orchestration result.** It is a MARL result. The only claim to carry is that code plus a rollout loop is a strong default policy class.
