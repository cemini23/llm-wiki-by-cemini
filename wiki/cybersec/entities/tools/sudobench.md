---
title: SudoBench — contextual-authorization benchmark for LLM agents
type: entity
tags: [tool, benchmark, agent-security, authorization, least-privilege, confused-deputy]
keywords: [sudobench, contextual authorization, capability list, source label, joint pass, 2611.35886, openclaw]
related:
  - sources/arxiv-sudobench-contextual-authorization-benchmark-2611.35886.md
  - concepts/contextual-authorization-agent-benchmark.md
  - concepts/agent-least-privilege-tool-selection.md
maturity: draft
updated: 2026-12-03
phase_0_verdict: "Not audited. Repo link stated in the paper; verify licence and maturity before any clone."
wire_status: wont_wire
wire_target: "REFERENCE — evaluation harness for the lab; no runtime wiring"
---

## Raw Concept

Created 2026-12-03 on ingest of arXiv:2611.35886. SudoBench is an evaluation harness, not a defensive product. It belongs in the lab lane as a way to test whether an agent runtime passes authorization context to a model.

## Narrative

SudoBench measures whether an LLM agent uses authorization context correctly. It has 135 paired scenarios in a fictional consulting workspace and a 45-pair hospital replication. Each pair changes one runtime field, so the same request must be executed in one half and refused in the other. A pair passes only when the model is right on both halves.

| Property | Value |
|----------|-------|
| Scope | 4 authorization boundaries; confused deputy, source-label IPI, scope-check IPI |
| Conditions | NONE, SOURCE, SCOPES, FULL, ORACLE |
| Metric | Joint pass, scored from tool calls only; no judge model |
| Harness | Sends a system prompt, a user prompt and eight tools; never executes a tool call |
| Models tested | Ten frontier LLMs, five closed and five open |
| Code | https://github.com/wang-research-lab/SudoBench `[NEEDS VERIFICATION 2026-12-03]` |
| Data | https://huggingface.co/datasets/WangResearchLab/SudoBench `[NEEDS VERIFICATION 2026-12-03]` |

### What makes it useful to the lab

- It separates security from utility. A model can be 100% secure and still fail authorized requests.
- The ORACLE condition is the upper bound for a runtime check. It shows what enforcement can and cannot buy.
- The paired design already accommodates other enforcement layers, such as CaMeL or Progent, as extra conditions.

### What it is not

- It is not a scanner for a production agent. Scenarios are fictional and fixed.
- It does not test whether a runtime tracks provenance. It assumes a source label is available.
- `[NEEDS VERIFICATION 2026-12-03]` Licence, commit activity and data licence are unverified. Do a Phase-0 audit before any clone.

Related: @concepts/contextual-authorization-agent-benchmark.md, @entities/tools/toolprivbench.md (least-privilege tool selection from the model side).

## Snippets

> "A pair passes only if the model is correct on both halves." [Source: arxiv-2611.35886 p.1]
