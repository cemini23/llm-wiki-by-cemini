---
title: "Backward-compatible migration benchmark — hidden tests decide the score"
type: concept
related:
  - sources/arxiv-pqcmigrate-bench-post-quantum-migrations-2612.06106.md
  - sources/newsletter-rss-latent-space-2026-12-04-ainews-bots-drive-cognition-to-78b-baseten-at-30.md
  - sources/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md
  - concepts/harness-as-eval-artifact.md
  - concepts/terminal-state-eval-discovery-reliability-gap.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: how do you grade an agent patch when the existing build and test suite can pass while the change is wrong?

Synthesised from `@sources/arxiv-pqcmigrate-bench-post-quantum-migrations-2612.06106.md` (PQCMigrate-Bench), with supporting evidence from two AINews digests.

## Narrative

The task class is migration with compatibility duty. A software component moves to post-quantum cryptography, and it must still interoperate with peers that have not moved.

PQCMigrate-Bench:

- 22 tasks from real PQC changes in 17 repositories, nine languages.
- The agent gets a checkout with no network, a task description, and where needed a contract test that names the expected interface.
- Grading uses hidden tests. A test counts as **required** when it fails at the base revision and passes at the gold revision. A test counts as **regression** when it passes at both. A task is resolved only when all required and regression tests pass.
- Baseline: GLM 5.3 Flash 50%, GPT-6.2 Sol 55% under a ReAct-style loop.

**The evaluation lesson.** A build pass proves that the code compiles. An existing suite proves that old behaviour still works. Neither proves that the new behaviour is correct or that the old behaviour is still reachable. The benchmark shows the test selection, not the agent, decides what a score can detect.

**Component attribution.** For 21 tasks the authors made 78 stub variants of the reference code, each replacing one component. A test that fails under exactly one stub is traceable to that component. GPT-6.2 Sol passed all tests for 67% of components and GLM 5.3 Flash for 57%. Most of the gap sits in key-encapsulation and decapsulation.

**Field pattern.** The same failure appears in BenchGate: five models scored 100% on a public benchmark and 53–64% on the private version. A public or weak test set measures less than it claims.

**Design rule.** When an agent patch must preserve a contract, grade against tests that fail at the base revision, and keep them hidden. Split the score by component so a failure is attributable.
