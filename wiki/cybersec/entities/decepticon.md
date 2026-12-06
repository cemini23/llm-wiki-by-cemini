---
title: Decepticon — Autonomous Red-Team Multi-Agent Framework
type: entity
tags: [tool, red-team, multi-agent, langgraph, autonomous-pentest, apache-2, offensive-security]
keywords: [decepticon, langgraph agents, kill-chain agents, litellm fallback, postgresql neo4j, steal-from]
related:
  - concepts/red-team-operations.md
  - concepts/llm-pentest-automation.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - sources/eval-gh-v1015-url-08-bittersecurity-decepticon.md
  - "@osint-wiki/entities/tools/decepticon.md"
maturity: draft
created: 2026-05-14
updated: 2026-12-06
cross-wiki-source: "@osint-wiki/entities/tools/decepticon.md"
---

# Decepticon — Autonomous Red-Team Multi-Agent Framework

## Relations

- @concepts/red-team-operations.md — primary use case; 16 specialist agents organized by kill-chain phase
- @concepts/llm-pentest-automation.md — methodology umbrella; LangGraph subagent topology + LiteLLM fallback patterns
- @osint-wiki/entities/tools/decepticon.md  (cross-wiki source)

## Raw Concept

Cross-wiki stub routed from `@osint-wiki/entities/tools/decepticon.md` during ingest.
What prompted this page + which sources synthesize into it — fill in on next
ingest pass.

## Narrative

Autonomous red-team framework with 16 specialist LangGraph agents organized by kill chain phase, PostgreSQL + Neo4j dual persistence, and LiteLLM model fallback chains. Apache-2.0 license, 3.7k stars. Steal-from tier per K45 v3 multi-wiki tool eval — extract LangGraph subagent topology and LiteLLM fallback patterns; do NOT deploy agents (offensive ops conflate with financial state tools).

**Re-evaluation (eval v10.15, 2026-12-06).** See @sources/eval-gh-v1015-url-08-bittersecurity-decepticon.md. The project now reports 7.5k–7.7k stars and releases through v2.2.2. The eval grades it **Extract** for five patterns: persistent tmux interactive-shell prompt detection, dual-network Kali sandbox isolation, a read-only Rules-of-Engagement and scope-invalidation contract, fresh per-objective context scoping, and ChatML special-token neutralization in target output. Phase-0 has not run. The Apache-2.0 claim, the sandbox-isolation design and the CVE-2026-61732 reference are unverified.
