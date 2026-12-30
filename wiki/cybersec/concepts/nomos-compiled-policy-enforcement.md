---
title: "Compile the policy once; enforce it in code (K288)"
type: concept
tags: [concept, agent-security, k288]
keywords: [2610.11030, K288]
related:
  - sources/arxiv-2610-11030-nomos-compiled-policy-tool-gate.md
  - concepts/intent-governed-tool-authorization.md
  - concepts/mcp-execution-control-invariants.md
  - concepts/agent-runtime-guardrails.md
  - concepts/mcp-security-posture.md
  - sources/arxiv-2612.21640-vic-htn-verifiable-intent-compilation-with-llms.md
  - sources/arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.md
maturity: draft
created: 2026-10-12
updated: 2026-12-30
wire_status: policy_wired
wire_target: ".cursor/rules/cemini-cybersec-mcp-tool-control.mdc (K288 inbound)"
---

## Relations

- @sources/arxiv-2610-11030-nomos-compiled-policy-tool-gate.md
- @concepts/intent-governed-tool-authorization.md
- @concepts/mcp-execution-control-invariants.md
- @concepts/agent-runtime-guardrails.md
- @concepts/mcp-security-posture.md

## Raw Concept

Question: **Compile the policy once; enforce it in code** — operator steal from arXiv 2610.11030?

## Narrative

Prompt-level guardrails ask the model to police itself. NOMOS takes the opposite path: **compile a written policy into a deterministic runtime gate** so enforcement is code, not an LLM judgement. The LLM appears in exactly one pass — **EXTRACT**, with an N=5 majority vote — and the **RESOLVE** pass then verifies the extracted rules **statically**; the runtime evaluates each proposed tool call against facts drawn from real tool results and user turns and allows or blocks in **microseconds with zero LLM**.

The measured effect is large: state-changing violations fall **66.3% → 2.6%** and **30.8% → 6.9%** (**26x / 4.5x**), AgentDojo banking **ASR 0.0%** against 46.5% undefended, and **Pass^5 0.51 → 0.67** — the gate does not break the agent. The cost is negligible where it matters: **3 us/call and zero LLM calls** against a prompt-level baseline's **+74% wall-clock and 347 calls**.

The load-bearing caveat is the reason to pair it with a static checker: **RESOLVE repairs 37% and rejects 13% of extracted rules**, so **the generated policy is wrong about a third of the time.** Operator rule: **treat an LLM-written policy as an input to a checker, never as the control itself** — extract with a model, verify statically, enforce deterministically. Pairs K249/intent-governed tool authorization (IGAC) and the MCP execution-control invariants line. Artifact DOI `10.5281/zenodo.22123419`; implementation proprietary.

**Tainted probabilistic outputs stay out of regulated calls (2026-12-30).** The D/E/P design separates deterministic, external, and probabilistic calls. The model only proposes a plan of registered tool identifiers and trusted field references. Code checks the plan and runs hash-pinned tools. P outputs carry taint until a registered D validator clears them. In an exploratory 60-episode task study the system matched ground truth in 17 of 20 episodes, and all 17 decision records replayed without a model call. In a 128-episode change-control study, 12 of 32 episodes changed protected artifacts with no control, 5 of 32 with instructions only, and 0 of 64 with enforcement. Across four studies, enforcement blocked all 247 attempts. [Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool p.1, p.7–8, p.12]

## Snippets

> See arXiv 2610.11030 abstract. [Source: arXiv 2610.11030 (retrieved 2026-10-12)]
