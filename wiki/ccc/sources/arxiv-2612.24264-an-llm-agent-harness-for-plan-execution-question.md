---
title: "An LLM agent harness for plan–execution question answering in STEP-NC-based CNC machining (arXiv 2612.24264)"
type: source
related:
  - concepts/domain-grounded-tool-orchestration.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.24264-an-llm-agent-harness-for-plan-execution-question.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | An LLM agent harness for plan–execution question answering in STEP-NC-based CNC machining |
| Authors | Mingkang Zhang, Wenlei Xiao, Songyuan Xue |
| Affiliation | School of Mechanical Engineering and Automation, Beihang University; Key Laboratory of Digital and Intelligent Manufacturing Technology for Aviation Equipment |
| Type | Preprint, arXiv:2612.24264v1 [cs.CE] |
| arXiv | 2612.24264, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.24264-an-llm-agent-harness-for-plan-execution-question.pdf` |
| URL | https://arxiv.org/abs/2612.24264 |
| Pages | 17 |
| Read status | read |

## Narrative

### What the paper is

This paper presents an LLM agent harness for question answering over CNC machining execution data and the STEP-NC machining plan [Source: arxiv-2612.24264-an-llm-agent-harness-for-plan-execution-question.pdf p.1]. The harness is the deterministic program around the LLM: it links the plan and execution data through the workingstep, exposes typed query tools that return evidence, reports data availability, and checks numbers in each answer.

### Method

- The model only interprets the question and writes the answer. Joins, unit conversions, existence tests and number checks stay in the program.
- Evaluated on **1,245 automatically scored questions** over **24 machining tasks** from four production machine tools with different CNC systems.
- Three data conditions: C0 execution data only, C1 adds step labels, C2 adds the plan.
- Stress tests ask the model to revise unsupported numbers.

### Key results

- The full harness (C2) answers **97.5%** correctly against **27.1%** for a re-implemented CNC-Talks baseline [p.12].
- With the same execution data only (C0), the harness reaches **40.4%**, mainly on abstention and out-of-scope questions [p.8].
- Categories C-F (production tracking, plan query, workingstep execution, plan-versus-execution) rise from at most 14.0% under C0 to 95.6%-99.7% under C2 [p.12].
- Adding step labels (C1) raises step-level accuracy from 1.3% to 99.1% [p.12].
- Unit normalisation in the semantic layer is essential: with raw MAR units, plan-query accuracy falls from 95.6% [p.9].
- Gains hold across five LLMs from three vendors, all above 92% [p.1].
- Asking the model to revise unsupported numbers did not remove them.

### Why it matters and where it belongs

This is a ccc domain-harness source for @concepts/domain-grounded-tool-orchestration.md. It is a clean example of keeping deterministic work (joins, units, availability, arithmetic checks) in the harness and leaving interpretation to the model. Author-only numbers are [TENTATIVE].

### Limits

Only 24 tasks on four machines (SYNTEC contributes one), templated questions, step labels from execution records, API-only models and small stress sets. Deterministic enforcement after detection remains untested [p.12].

## Snippets

> "The harness answered 97.5% correctly, against 27.1% for a re-implemented CNC-Talks baseline." [Source: arxiv-2612.24264-an-llm-agent-harness-for-plan-execution-question.pdf p.1]

> "With the same execution data, it already reached 40.4%, mainly on abstention and out-of-scope questions." [Source: ... p.1]

> "Unit normalisation is the component that matters most, and the two checks make no measurable difference to mean accuracy." [Source: ... p.9]
