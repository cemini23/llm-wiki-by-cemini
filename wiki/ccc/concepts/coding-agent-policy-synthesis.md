---
title: "Coding agents as policy synthesizers — code plus a rollout loop"
type: concept
related:
  - sources/arxiv-2611.37528-coding-agents-are-zero-shot-coordinators.md
  - concepts/code-as-agent-harness.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-03
maturity: draft
---

## Raw Concept

Question this page answers: when a task is a control problem rather than a code-editing problem, does a coding harness still help?

Synthesised from one source: @sources/arxiv-2611.37528-coding-agents-are-zero-shot-coordinators.md (2611.37528).

## Narrative

The claim is narrow and testable: on two coordination benchmarks, a coding agent beat purpose-built coordination algorithms.

### What changed between the failures and the success

Earlier work had an LLM write a policy in **one forward pass** and scored it low. The difference here is not a better model. It is the **loop**: write the policy as code, run it in an environment, read the result, edit the code.

That is the standard coding-agent loop, applied to a task that has nothing to do with software. The policy is a program; the environment supplies the feedback; the harness supplies the iteration.

### Why code is the right output format

Code is executable, so a rollout scores it without a judge. Code is editable, so a failure gives a local repair target. Code is reviewable, so a human can read what the agent decided.

A natural-language policy has none of these three properties.

### The generalisation

If a coding harness can synthesise a game policy from self-play feedback, the same loop can synthesise a workflow, a scoring rule, or a prompt, provided three conditions hold:

1. The artefact can be expressed as executable or checkable text.
2. A rollout produces a signal without human labels.
3. A failure can be repaired locally.

Where any condition fails, the loop degrades to a single-shot generation, which is the case that failed.

### Fit here

- Supports the default that new automation work starts as code, not as a config or a prompt chain.
- The self-play-only signal is the interesting part for cost: no labels, no reward model, no judge.

### Limits

- Game benchmarks. The comparison is against MARL baselines, not other LLM harnesses.
- The gains are relative, and the paper does not separate model capability from harness capability.

## Snippets

> "This led to an expectation that further progress requires algorithmic innovation. Surprisingly, we find that these challenges are addressed with an increase in the general capability of large language models." [Source: arxiv-2611.37528 p.1]
