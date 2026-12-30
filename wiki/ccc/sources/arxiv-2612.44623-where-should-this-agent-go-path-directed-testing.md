---
title: "Where Should This Agent Go? Path-Directed Testing for LLM Agent Execution (arXiv 2612.44623)"
type: source
related:
  - concepts/path-directed-agent-testing.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.44623-where-should-this-agent-go-path-directed-testing.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Where Should This Agent Go? Path-Directed Testing for LLM Agent Execution |
| Authors | Jincheng Wang, Min Zheng |
| Affiliation | Ant Group |
| Type | Preprint, arXiv:2612.44623v1 [cs.AI] |
| arXiv | 2612.44623, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.44623-where-should-this-agent-go-path-directed-testing.pdf` |
| URL | https://arxiv.org/abs/2612.44623 |
| Pages | 16 |
| Read status | read |

## Narrative

### What the paper is

AGENTGO is a path-directed testing framework for directive-following LLM agents [p.1]. It compiles an agent control-flow graph (ACFG), models a target path as an ordered sequence of branch decisions, and solves the joint branch guards with Z3 to synthesize a concrete user prompt [p.1].

### Method

- After execution, the trace is aligned over the full ACFG. A three-judge oracle classifies each run into five outcomes: PASS, PATH_DEVIATION, EXEC_VIOLATION, TOOL_GEN_ERROR, and ENV_LIMIT [p.1–2].
- Evaluation: 269 directives, 601 synthesized prompts, 4,808 runs over two harnesses (claude-code, codex) and four LLMs [p.1].
- Primary metric: target yield, the fraction of target paths exercised by at least one independent run [p.2].

### Key results

- Across 101 target-evaluable directives, macro target yield is 88.2% vs 58.0% for undirected generation (+30.2%), micro 84.6%, own-target hit rate 75.3% [p.2].
- Z3 ablation: removing Z3 drops alignment from 51.0% to 30.6% and joint compatibility-alignment from 49.0% to 26.5% (p = 0.0010). Removing both ACFG and Z3 drops alignment to 20.4% [p.2].
- Oracle agreement 98.7% majority (Fleiss κ = 0.78); 86.0% exact agreement with a 100-run blind human audit (Cohen κ = 0.80) [p.2].
- Across 4,808 runs: 3,260 pass (67.8%), 727 agent-fault runs across 162 directives (481 path deviations, 246 execution violations), 583 generation issues (12.1%), 238 environment-limited (5.0%) [p.2].
- **139 of 246 EXEC_VIOLATION runs (56.5%) occur in structurally aligned executions** [p.2].
- Fault finding: 2.07× more agent-fault runs (95 vs 46) over 1.78× more directives (57 vs 32, p = 1.3 × 10⁻³) [p.15].

### Why it matters and where it belongs

This is the ccc source for @concepts/path-directed-agent-testing.md. It shows that path alignment and rule compliance are separate checks and that hidden violations survive aligned traces.

### Limits

Directives come from four benchmarks, not production systems; the comparison is associational; opencode was excluded for run-completion instability [p.14–15]. Author-only numbers are [TENTATIVE].

## Snippets

> "AGENTGO raises macro target yield by +30.2% (88.2% versus 58.0%), uncovers 2.07× more agent faults, and exposes 727 fault runs—with 56.5% of execution violations occurring along aligned paths." [Source: arxiv-2612.44623-where-should-this-agent-go-path-directed-testing.pdf p.1]

> "Among the 246 EXEC_VIOLATION runs, 139 (56.5%) occur in structurally aligned runs, directly validating ... that path alignment does not guarantee rule compliance." [Source: arxiv-2612.44623-where-should-this-agent-go-path-directed-testing.pdf p.10]

> "The problem is that an execution can ... follow every structural step yet still violate a directive rule." [Source: arxiv-2612.44623-where-should-this-agent-go-path-directed-testing.pdf p.1]
