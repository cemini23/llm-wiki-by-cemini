---
title: "AutoRSP — an AI agent for radar sensing pipeline design"
type: source
related:
  - concepts/programmatic-vs-json-tool-calling.md
  - concepts/agent-harness-operational-definition.md
updated: 2026-11-29
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AutoRSP: An AI Agent for Radar Sensing Pipeline Design |
| Authors | Zhi Zheng, Xincheng Xie, Avery Gump, Sacha Jungerman, Hongyang Li, Yin Li, Mohit Gupta, Akarsh Prabhakara (University of Wisconsin-Madison) |
| File | `arxiv-2611.34754-autorsp-an-ai-agent-for-radar-sensing-pipeline-d.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.34754-autorsp-an-ai-agent-for-radar-sensing-pipeline-d.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 14 |
| Read status | skimmed (abstract, architecture figure, representation section) |

## Narrative

This paper is a **weak fit for ccc**. It is a domain application: an agent that designs radar sensing pipelines across hardware and software layers. Recorded here for two transferable details, not as a harness paper.

**What it is.** AutoRSP maps sub-agents to five radar stack layers (specification, hardware, on-sensor software, off-sensor software, and an evaluation layer). A central orchestrator drives the spoke sub-agents. An archive keeps past stacks, scores, text feedback and action summaries, and the orchestrator proposes a new plan each iteration.

**Transferable detail 1 — the verifier is not an LLM judge.** Feedback comes from a chain of real evaluators: RF scene simulation, RF sensor simulation, on-sensor emulation, and execution on real edge devices. The paper argues this because such feedback is slower than an LLM call, so it also presents methods to make the agentic loop efficient. This is a clean example of grounding agent search in a physical simulator rather than model self-grading. [Source: arxiv-2611.34754-autorsp-an-ai-agent-for-radar-sensing-pipeline-d.pdf p.1, p.5]

**Transferable detail 2 — code as the representation cuts tokens.** Sensor configurations and scene generation are written as parameterized code blocks, not JSON. For the layer they measure, code uses about **600× fewer tokens than JSON** (mean ratio of code tokens to JSON tokens 0.0017). [Source: arxiv-2611.34754-autorsp-an-ai-agent-for-radar-sensing-pipeline-d.pdf p.5]

**Claimed outcome.** The paper reports executable pipelines with performance comparable to or better than human-expert pipelines and closed-source agents on robotic imaging, automotive perception and vital-sign sensing. The harness, tools and benchmarks are promised for release. Treat the outcome as `[TENTATIVE]` until the release is checked, and note it is `[OPEN QUESTION 2026-11-29]`.

## Snippets

> "Feedback for the agentic search process comes from a pipeline of realistic RF simulation, on-sensor emulation, and execution on real edge devices, rather than from an LLM judge." [Source: arxiv-2611.34754-autorsp-an-ai-agent-for-radar-sensing-pipeline-d.pdf p.1]
