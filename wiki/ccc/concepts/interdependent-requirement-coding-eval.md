---
title: Interdependent-requirement coding eval — separate engineering demand from task structure
type: concept
related:
  - sources/arxiv-2612.37611-deepswe-pro-can-coding-agents-complete-long-hori.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: when a coding agent fails a long-horizon task, did the requirement structure cause the failure, or the engineering demand?

From DeepSWE-Pro (arXiv 2612.37611), a 227-task benchmark across 94 repositories and 22 languages.

## Narrative

Most coding benchmarks report one scalar. DeepSWE-Pro splits each task on two axes so that comparable-scope tasks can be compared.

**Engineering difficulty (D)** is a rubric score 0–3 on five dimensions: algorithmic reasoning, behavioral and state semantics, codebase understanding, integration coupling, and backward compatibility.

**Task structure (S)** is six counts over functional units, prerequisite edges, and shared constraints: functional scope, dependency depth, shared constraint breadth, dependency chain coverage, within-chain constraint scope, and dependency chaining.

The decomposition produces a non-obvious result. At matched functional scope, all nine frontier models do worse on high algorithmic-reasoning tasks, but resolution does not consistently decline with dependency depth. So "longer dependency chain" is not a sufficient theory of difficulty.

The second useful idea is fine-grained verification. Verifiers link checks to requirements and add joint checks over shared constraints. A patch can pass every individual behavioral check and still violate a shared constraint when two behaviors interact. DeepSWE-Pro reports requirement-level completion beside strict task success, which exposes partial completion that a single pass@1 hides.

For benchmark design, copy the pattern: hold functional scope fixed, vary one dimension, and report which requirement stayed unmet.
