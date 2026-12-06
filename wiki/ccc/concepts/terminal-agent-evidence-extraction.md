---
title: "Terminal agents on evidence dossiers — exploration does not equal accuracy"
type: concept
related:
  - sources/arxiv-generalist-terminal-use-agents-aviation-event-extraction-2612.04222.md
  - concepts/environment-evolution-terminal-agents.md
  - concepts/harness-as-eval-artifact.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/terminal-state-eval-discovery-reliability-gap.md
  - concepts/ai-services-firm-model-is-platform.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: can a general terminal-use agent replace a fixed preprocessing pipeline when it must turn a messy evidence dossier into standard codes?

Synthesised from `@sources/arxiv-generalist-terminal-use-agents-aviation-event-extraction-2612.04222.md`.

## Narrative

The task: 134 NTSB aviation cases. Each agent works in a sandbox with the case files and a taxonomy, and must produce occurrence-code and phase-of-flight-code pairs. There is no network and no fixed pipeline.

Headline result: 40.54% tuple micro-F1 for the strongest of two backbones across three harnesses. Fine-grained event coding stays hard.

Two findings transfer beyond aviation:

1. **Extraction is not the whole gap.** In the gold-narrative ablation, the agent gets a clean narrative instead of raw files. Substantial classification difficulty remains. So a better retriever does not close the task on its own.
2. **Process does not predict score.** Agents explore very differently: number of files opened, order, tools run. These differences do not consistently correspond to a higher score. Watching an agent work is not a valid proxy for judging its output.

**Why it matters for this workspace.** The same shape appears in OSINT work: a folder of filings, PDFs, and notes must become a structured record. The result argues for two habits:

- Grade the output against a gold record, not against the trajectory.
- Do not assume that a more agentic harness will help; measure it.

**Counterpoint.** An AI services firm reports the opposite in one case: an agent that chose its own tools beat every hand-built pipeline it had. That is a single anecdote without measurements. See `@concepts/ai-services-firm-model-is-platform.md`. [TENTATIVE]

**Related.** The environment-evolution work changes the difficulty of the task itself; the evidence-extraction result holds the task fixed and changes the agent. See `@concepts/environment-evolution-terminal-agents.md`.
