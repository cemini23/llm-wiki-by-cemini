---
title: "eval v10.14 URL 20 — microsoft/autogen (multi-agent framework, AutoGenBench)"
type: source
related:
  - concepts/multi-agent-framework-landscape-2026-11.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | microsoft/autogen |
| Source URL | https://github.com/microsoft/autogen |
| Type | GitHub repository — multi-agent programming framework |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-20-autogen.md` |

## Narrative

### What it is

A Python multi-agent programming framework (`autogen-agentchat`). It includes Magentic-One, a five-agent generalist team: Orchestrator, Coder, Computer Terminal, File Surfer, and Web Surfer. It also includes AutoGenBench, an isolated and repeatable agent evaluation harness. An April 2025 overview noted Microsoft's plans to unify the AutoGen and Semantic Kernel multi-agent runtimes for enterprise production deployment.

Metrics: stars, last commit, and open issues NOT FOUND. License: NOT FOUND. The Magentic-One research paper is CC BY 4.0, but the GitHub repository's current SPDX code license was not verified in accessible sources.

### Revenue lens

- Revenue hypothesis: none. Open-ended LLM multi-agent group chat introduces latency, stochastic failure modes, and maintenance overhead, with zero revenue advantage over the deterministic pipelines.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. Atto uses a deterministic vault and MCP; Collectibles uses a stdlib-only core plus VLM; seo-pulse uses deterministic SQLite collectors; local-abliterated-lab already ships a lean planner and executor loop.
- Integration play: wiki-only.
- Improvement: the AutoGenBench pattern for deterministic initial-condition resets and isolated multi-run agent evaluation.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: AutoGen and Magentic-One represent a major generalist multi-agent orchestration paradigm. None of the Priority #1–#3 products benefits from LLM-driven multi-agent group-chat orchestration over explicit deterministic code. It routes to the CCC wiki as Context. AutoGenBench's isolated evaluation pattern is preserved as reference intel without framework bloat.

The AutoGenBench idea is the keeper: reset the initial conditions, run the task many times in isolation, and report the spread rather than one run.

### Implementation notes

- License and local-first gate: N/A.
- Business risk: potential framework churn from Microsoft's AutoGen and Semantic Kernel convergence. Stochastic cost and loop risks in generalist orchestrators.
- [NEEDS VERIFICATION 2026-12-03]: current GitHub repository SPDX license, stars, last commit date, open issue count, and the current AutoGen and Semantic Kernel unification status.

### Routing

Cross-wiki routing: CCC wiki primary. Secondary note to the Cybersec wiki (local-abliterated-lab) for the AutoGenBench isolated evaluation harness pattern. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "AutoGenBench (isolated, repeatable agent evaluation harness)" [Source: eval v10.14 URL 20, retrieved 2026-12-03]
