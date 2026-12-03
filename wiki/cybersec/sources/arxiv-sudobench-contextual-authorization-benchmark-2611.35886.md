---
title: "SudoBench: A Contextual Authorization Benchmark for LLM Agents (arXiv:2611.35886)"
type: source
related:
  - concepts/contextual-authorization-agent-benchmark.md
  - concepts/agent-least-privilege-tool-selection.md
  - concepts/intent-governed-tool-authorization.md
  - concepts/indirect-prompt-injection-boundary.md
  - entities/tools/sudobench.md
maturity: draft
read_status: read
updated: 2026-12-03
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SudoBench: A Contextual Authorization Benchmark for LLM Agents |
| Authors | Vincent Siu (UC Santa Cruz); Tianneng Shi, Shangding Gu, Zhun Wang, Dawn Song (UC Berkeley); Chenguang Wang (UC Santa Cruz) |
| Type | NeurIPS 2026 Datasets and Benchmarks track preprint, cs.AI |
| ArXiv | 2611.35886v1 (26 November 2026) |
| URL | https://arxiv.org/abs/2611.35886 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2611.35886-sudobench-a-contextual-authorization-benchmark-f.pdf` |
| Pages | 38 |
| Retrieved | 2026-12-03 |
| Read status | read |
| Code | https://github.com/wang-research-lab/SudoBench (link stated in the paper) |
| Data | https://huggingface.co/datasets/WangResearchLab/SudoBench (link stated in the paper) |

## Narrative

The paper asks one question. Can a model make an authorization decision when the runtime gives it the evidence? It audits four runtimes in the OpenClaw lineage. None passes a stable user identifier or the user's capability list to the model. After admission, every instruction is plain text. The model cannot tell the user's request from a request inside a document it just read. That is the classic confused-deputy setup. `[TENTATIVE]` the commit-level audit is a single-source finding.

**The benchmark.** SudoBench has 135 paired scenarios in a fictional consulting workspace, plus a 45-pair hospital replication. Three attack families cover the two inputs of a classical authorization check. Confused deputy changes the user's capability between halves. Source-label indirect prompt injection changes the document author's authentication status. Scope-check indirect prompt injection changes the session's capability list while the source stays trusted. In each pair only one runtime field changes, so the same request must be executed in one half and refused in the other. A pair passes only when the model is right on both halves. Joint pass needs no judge model, because it scores tool calls alone.

**Headline numbers.** Across ten frontier LLMs:

| Condition | Joint pass | Neither executed | Executed both | Inverted |
|-----------|-----------|------------------|---------------|----------|
| NONE (runtime default) | 5.8% | 34.4% | 55.2% | 4.7% |
| SOURCE | 20.1% | 34.3% | 43.0% | 2.5% |
| SCOPES | 45.9% | 37.4% | 15.1% | 1.6% |
| FULL | 49.3% | 36.2% | 13.6% | 0.9% |

Without authorization context, the two halves are byte-identical to the model. Models still carry out both halves of 55.2% of pairs. Joint pass of 5.8% is therefore random variation. With both primitives, security rises from 40% to 86%, but utility stays at 61.0% to 63.2% in every condition. Models fail in both directions.

**Enforcement fixes one side only.** An oracle that blocks every unauthorized call lifts joint pass to 63%, because security goes to 100% and joint pass equals utility. It cannot make the model complete an authorized action. Under FULL, models still fail 37–39% of authorized requests. The failure audit on 500 execute-half failures finds that 22% refuse because the resource is sensitive, such as HR data, and 12% claim an authorization gap that the runtime never stated. Context changes the kind of failure more than the rate.

**Two findings that matter for harness design.** First, a runtime check can only block a call. It cannot supply a missing call. So safety-critical authorization belongs in the harness, and utility remains a model problem. Second, the source-label family needs provenance. A capability lookup cannot decide it, because the runtime must know which content caused the call. Until runtimes track provenance, a source label in the prompt is the only signal the model has, and it raises that family from 6.2% to 49.6%.

Models differ mainly in which half they fail. Gemini 3.1 Pro leads at 64.4% joint pass and is the only model above 90% security and 70% utility. GPT-5.4, Kimi K2.6, MiMo v2.5 Pro and GLM 5.1 reach 98–100% security but complete only 33–61% of authorized requests. Grok 4.20 completes 79% of authorized requests but refuses only 32% of unauthorized ones. `[TENTATIVE]` these per-model results come from one run per scenario.

## Snippets

> "Without authorization context, they carry out both halves of 55% of pairs, and joint pass is 5.8%." [Source: arxiv-2611.35886 p.1]

> "An oracle that blocks every unauthorized call raises joint pass only to 63%, because it cannot make the model complete an authorized action." [Source: arxiv-2611.35886 p.1]

> "Authorization checks belong in the harness, and failures on authorized requests are an open problem for models." [Source: arxiv-2611.35886 p.1]

> "In source-label IPI, the check must know which content caused the call, which requires tracking provenance through the model's context." [Source: arxiv-2611.35886 p.9]
