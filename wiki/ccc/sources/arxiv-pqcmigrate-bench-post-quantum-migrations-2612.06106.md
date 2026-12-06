---
title: "PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations?"
type: source
related:
  - concepts/backward-compatible-migration-benchmark.md
  - concepts/harness-as-eval-artifact.md
  - concepts/terminal-state-eval-discovery-reliability-gap.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations? |
| Authors | Krishna Upadhyay, Daniel Liu, A.B. Siddique, Umar Farooq (Louisiana State University; University of Kentucky) |
| arXiv | 2612.06106 |
| Type | arXiv preprint, AAAI 2027 copyright notice |
| File | `arxiv-2612.06106-pqcmigrate-bench-can-llm-agents-perform-real-wor.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.06106-pqcmigrate-bench-can-llm-agents-perform-real-wor.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 11 |
| URL | https://arxiv.org/abs/2612.06106 |
| Read status | skimmed (abstract, introduction, task and grading design) |

## Narrative

Public-key cryptography must move to post-quantum algorithms. The hard part is the migration, not the algorithm. A migrated client must still talk to a peer that has not upgraded. The paper tests whether coding agents can make these changes in real repositories.

Benchmark design:

- 22 tasks from real PQC changes in 17 open-source repositories across nine programming languages.
- Task types: bindings to existing PQC libraries (1), protocol or key-format extensions (17), protocol redesigns (2), and full algorithm implementations (2).
- The agent gets a checkout with no network, a task description, and where needed a contract test that names the expected interface.
- Grading uses hidden tests. A test counts for the change when it fails at the base revision and passes at the gold revision. A test counts for regression when it passes at both.
- A patch resolves a task only when every required test passes.

Results: GLM 5.3 Flash resolved 50% of tasks and GPT-6.2 Sol resolved 55%, under a ReAct-style agentic setup.

Component analysis is the more useful part. GPT-6.2 Sol passed all tests for 67% of components and GLM 5.3 Flash for 57%. Most of the gap sits in key encapsulation and decapsulation.

**Why it matters.** A build pass and an existing test suite can both miss a PQC break. The cryptographic context is tracked at @cybersecurity-wiki/concepts/lattice-pqc-hardness-watch.md. Two patched copies of a library can agree on a key that a third implementation derives differently. The benchmark shows the evaluation design, not only the agent, decides what a score can detect. This is the same failure mode as BenchGate: a public or weak test set measures less than it claims. [TENTATIVE: single benchmark, two models]

## Snippets

> "A build and the existing test suite can leave these requirements untested. Two copies of a patched library can agree on a key that another implementation derives differently." [Source: arxiv-2612.06106-pqcmigrate-bench-can-llm-agents-perform-real-wor.pdf p.1]

> "GLM 5.3 Flash resolved 50% of the tasks and GPT-6.2 Sol resolved 55%." [Source: arxiv-2612.06106-pqcmigrate-bench-can-llm-agents-perform-real-wor.pdf p.1]
