---
title: Agent harness verification bottleneck
type: concept
tags: [concept, harness, verification, route, k234]
keywords: [harness, verification, evals, code-review, cattle, charity-majors, route]
related:
  - sources/arxiv-autoagent0-agentic-runtime-closed-loop-2610.18866-2026-10-14.md
  - sources/newsletter-pragmatic-engineer-charity-majors-ai-2026-08-12.md
  - concepts/agent-toolkit-routing-research-backlog.md
  - concepts/agentic-legacy-code-modernization.md
  - concepts/socratic-answer-withholding-contract.md
  - sources/arxiv-2608.12249-hpc-modernization-agentic-2026-08-13.md
  - sources/arxiv-2608.12292-tutor-withhold-answer-2026-08-13.md
  - sources/arxiv-2608.13560-autodesign-2026-08-14.md
  - sources/eval-project-revenue-url-2026-08-19.md
  - sources/eval-local-agent-infra-2026-08-19.md
  - sources/arxiv-2608.18565-semaplc-2026-08-20.md
  - sources/arxiv-2608.19013-harness-continual-learning-2026-08-20.md
  - sources/arxiv-2608.19047-eureka-2026-08-20.md
  - sources/eval-multi-repo-revenue-2026-08-20.md
  - sources/newsletter-rss-latent-space-2026-08-20-glm53-harness.md
  - sources/newsletter-rss-latent-space-2026-10-13-ainews-meta-muse-wonder.md
  - sources/arxiv-2610.12813-vepa-verified-evolving-guardrails-2026-10-13.md
  - concepts/k290-feeds-wave.md
  - sources/arxiv-2610.12758-distressbench-2026-10-13.md
  - concepts/typed-judgement-desk-pattern.md
  - sources/arxiv-2608.24650-simthesizer-2026-08-26.md
  - sources/arxiv-2610.10498-embodiedrsi-2026-10-08.md
  - sources/arxiv-2610.13485-proactive-agentic-orchestration-2026-10-12.md
  - sources/arxiv-theophyseval-2610.16733-2026-10-16.md
  - sources/substack-rss-addy-osmani-2026-12-20-testing-for-coding-agents.md
  - sources/substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md
maturity: draft
created: 2026-08-12
updated: 2026-12-30
---

## Relations

- @sources/newsletter-pragmatic-engineer-charity-majors-ai-2026-08-12.md
- @concepts/agentic-legacy-code-modernization.md — oracle-bound delegation (K235)
- @concepts/socratic-answer-withholding-contract.md — enforced contract recipe (K235)
- @sources/arxiv-2608.12249-hpc-modernization-agentic-2026-08-13.md
- @sources/arxiv-2608.12292-tutor-withhold-answer-2026-08-13.md
- @concepts/agent-toolkit-routing-research-backlog.md
- @sources/eval-project-revenue-url-2026-08-19.md — Dual-ID: **OSINT K242** inbox evals are not this page
- @sources/eval-local-agent-infra-2026-08-19.md — Dual-ID: **OSINT K242** ≠ Trajectory Sentinel K242
- @sources/newsletter-rss-latent-space-2026-10-13-ainews-meta-muse-wonder.md
- @sources/arxiv-2610.12813-vepa-verified-evolving-guardrails-2026-10-13.md
- @concepts/k290-feeds-wave.md
- @sources/arxiv-2610.12758-distressbench-2026-10-13.md

## Raw Concept

What this page answers: why agent/coding harnesses increasingly matter more than raw model jumps, and why verification (not code review of AI output) is the scarce resource — for Cemini `/route` + SIP/verify gates.

## Narrative

From Charity Majors via Pragmatic Engineer (2026-08-12): the Nov 2025 inflection was as much **Claude Code as harness infrastructure** as Opus 4.5. Cheap generation pushes the bottleneck to **tests, evals, conformance** — the systems that let you ship with confidence when you did not personally author every line.

Cemini mapping:

| Claim | Harness implication |
|-------|---------------------|
| Harness > model for generational shift | Keep investing in `/route`, SIP, always-approve executors, WorkDir hygiene — not only model swaps |
| Verification bottleneck | Post-implement `## Verify` gate + claim-safe `_route_runs/` evidence is the product; status-only "done" is a bug |
| Pets → cattle for code | Prefer regenerate+verify over endless hand-patch of agent output when verify fails |
| Code review overrated for correctness | Prefer deterministic verify commands over LLM-as-judge of diffs (pairs K162 / K242) |
| More discipline under non-determinism | Never weaken NEVER/LIVE OK / secret deny when speeding lanes |

HITL only for harness evolution (pairs SHE / K268). CCC brief: `../Cemini claude code CCC/briefs/2026-08-12_k234-charity-majors-harness-verify.md`.

[Source: Pragmatic Engineer / Charity Majors 2026-08-12]
