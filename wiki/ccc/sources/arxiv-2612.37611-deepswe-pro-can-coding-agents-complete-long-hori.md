---
title: "DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent Requirements? (arXiv 2612.37611)"
type: source
related:
  - concepts/interdependent-requirement-coding-eval.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.37611-deepswe-pro-can-coding-agents-complete-long-hori.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent Requirements? |
| Authors | Yuanyi Wang, Xuhuan Li, Pengkai Wang, Yifan Yang, Botao Yang, et al., Hongxia Yang |
| Affiliation | InfiX.ai |
| Type | Preprint, arXiv:2612.37611v1 [cs.SE] |
| arXiv | 2612.37611, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.37611-deepswe-pro-can-coding-agents-complete-long-hori.pdf` |
| URL | https://arxiv.org/abs/2612.37611 |
| Pages | 34 |
| Read status | read |

## Narrative

### What the paper is

DeepSWE-Pro is a long-horizon software-engineering benchmark of 227 original tasks across 94 repositories and 22 programming languages [p.1]. It targets tasks whose requirements depend on one another, and it reports fine-grained behavioral verification beside strict task success [p.1].

### Method

- **Construction.** Automated generation, human review, and execution-based validation build each task with a specification, a pinned repository, an execution environment, and behavioral verifiers [p.1].
- **Difficulty (D).** Five rubric dimensions: algorithmic reasoning, behavioral/state semantics, codebase understanding, integration coupling, and backward compatibility [p.1].
- **Task structure (S).** Six structural measures: functional scope, dependency depth, shared constraint breadth, dependency chain coverage, within-chain constraint scope, and dependency chaining [p.1].
- **Verification.** Fail-to-pass and pass-to-pass checks include joint checks of shared constraints across interacting behaviors. Uncommitted edits are excluded [p.4].

### Key results

- Relative to DeepSWE: functional scope 8.95 vs 6.98 units; dependency depth 5.17 vs 2.98; shared constraint breadth 4.57 vs 3.60 [p.2].
- At matched scope (7–10 units), mean coverage by dependency chains of at least four units rises from 17.01% to 73.07% [p.1].
- The share of tasks rated Level 3 for integration coupling rises from 51.33% to 98.24% [p.2].
- Under one unified scaffold, the best of nine models reaches 49.78% pass@1. GPT-6.2 Astra resolves 113/227 tasks, GPT-6.2 Sol 110 (48.46%), Gemini 4 Argon 103 (45.37%), Claude Opus 5.5 81 (35.68%) [p.7].
- All nine models do worse on high algorithmic-reasoning tasks; resolution does not consistently decline with dependency depth [p.2].
- Patches can pass checks for individual behaviors and still violate shared constraints when the behaviors interact [p.1].

### Why it matters and where it belongs

This is the ccc source for @concepts/interdependent-requirement-coding-eval.md. It separates engineering demand from task structure and shows that partial completion can hide interaction failures.

### Limits

One agent scaffold, one attempt per model-task pair, no run-to-run variability, and non-functional properties such as runtime and memory are not checked [p.13]. Difficulty ratings and structural annotations involve subjective judgment. Author-only numbers are [TENTATIVE].

## Snippets

> "Under a unified agent scaffold, the highest pass@1 among nine evaluated models is 49.78%." [Source: arxiv-2612.37611-deepswe-pro-can-coding-agents-complete-long-hori.pdf p.1]

> "At comparable scope, all nine frontier models achieve lower resolution rates on tasks with high algorithmic reasoning demands, whereas only two show this pattern for deeper dependency chains." [Source: arxiv-2612.37611-deepswe-pro-can-coding-agents-complete-long-hori.pdf p.2]

> "Patches can pass separate checks for individual behaviors yet violate shared constraints when these behaviors interact." [Source: arxiv-2612.37611-deepswe-pro-can-coding-agents-complete-long-hori.pdf p.13]
