---
title: "AgentEOS-Bench — benchmarking LLM agents for multi-satellite Earth observation scheduling (arXiv 2612.07180)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| **Title** | AgentEOS-Bench: Benchmarking LLM Agents for Multi-Satellite Earth Observation Scheduling |
| **Authors** | Yu Yan, Ran Sun, Chengxi Zhang, Jihe Wang (Sun Yat-sen University, USST, Jiangnan University) |
| **arXiv** | 2612.07180 |
| **Filename** | `arxiv-2612.07180-agenteos-bench-benchmarking-llm-agents-for-multi.pdf` |
| **Location** | `research to be indexed/seo/arxiv-2612.07180-agenteos-bench-benchmarking-llm-agents-for-multi.pdf` |
| **Retrieved** | 2026-12-08 |
| **Pages** | 22 |
| **Read status** | skimmed (abstract, introduction, results summary) |

## Narrative

The paper builds a benchmark for **multi-satellite Earth observation scheduling**. A scheduler must pick observation tasks across a constellation and assign exact start times under time-window, slew, energy and storage constraints. The benchmark scores LLM agents that write complete solvers inside an executable workspace.

**Result.** A best agent holds the highest mean reward across six problem scales, on seen and unseen instances. It uses one to four formal evaluations per scale and about 0.54 hours per scale. That is more than ten times fewer evaluations than an evolutionary baseline. Code is at `https://github.com/YYan99/AgentEOS-Bench`. [TENTATIVE — single source]

**The result that matters for this wiki: none.** This paper is an operations-research and automated-algorithm-design study. It contains no web search, no crawler, no ranking, no citation surface and no content production. No SEO, GEO or AEO mechanism appears anywhere in it.

The one general pattern is the **feedback-driven code loop**: the agent writes a solver, the evaluator returns objective scores and named constraint violations, and the agent revises. That pattern belongs to agent-harness work, not to this wiki.

## Snippets

> "Without external optimization libraries, LLM agents build complete solvers from scratch using one to four formal evaluations." [Source: arxiv-2612.07180-agenteos-bench-benchmarking-llm-agents-for-multi.pdf p.1]

> "Its evaluator returns detailed feedback, including objective scores, specific constraint violations, runtimes, and error messages." [Source: arxiv-2612.07180-agenteos-bench-benchmarking-llm-agents-for-multi.pdf p.1]

## Dead Ends

- **Filed here by filename, not by topic.** The inbox batch was labelled SEO and the filename contains "benchmarking-llm-agents". The subject is satellite scheduling.
- **No honest SEO transfer.** A benchmark of solver-writing agents says nothing about how a page is crawled, retrieved, cited or ranked. Treat this page as a record only.
