---
title: "Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations"
type: source
related:
  - concepts/terminal-agent-evidence-extraction.md
  - concepts/environment-evolution-terminal-agents.md
  - concepts/harness-as-eval-artifact.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/terminal-state-eval-discovery-reliability-gap.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations |
| Authors | Jaya Adithya Pavuluri, Ming Shen, Ben Zhou (Arizona State University) |
| arXiv | 2612.04222 |
| Type | arXiv preprint, NeurIPS 2026 workshop (Interpreting Agent Behavior) |
| File | `arxiv-2612.04222-generalist-terminal-use-agents-for-event-extract.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.04222-generalist-terminal-use-agents-for-event-extract.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 20 |
| URL | https://arxiv.org/abs/2612.04222 |
| Read status | skimmed (abstract, introduction, related work) |

## Narrative

The task is to turn raw aviation accident evidence into standard safety codes. The output is a sequence of event pairs: an occurrence code and a phase-of-flight code. The evidence is heterogeneous: reports, files, and noise that varies by case.

The authors test a specific hypothesis. A fixed preprocessing and retrieval pipeline is expensive to design for each new evidence shape. A general terminal-use agent can instead inspect the files, run its own extraction code, and decide what to examine next.

Setup:

- 134 NTSB cases from the last decade, stratified across major CICTT category groups.
- Each agent works in a sandbox with the case evidence and the taxonomy instructions. There is no network access and no fixed pipeline.
- Two model backbones are evaluated across three harnesses.
- Grading uses investigator-annotated gold sequences and several F1 metrics.

Result: the strongest system reaches 40.54% tuple micro-F1. Fine-grained event extraction stays hard for current generalist agents.

Two findings are more useful than the headline score:

1. **The evidence step is not the only bottleneck.** In the gold-narrative ablation, the agents get a clean narrative instead of raw files. Substantial classification difficulty remains. So the gap is partly in the taxonomy mapping, not only in retrieval.
2. **Behaviour does not predict score.** Agents differ a lot in how they explore and process the same evidence, but these differences "do not consistently correspond to higher scores". Process metrics are hard to read as performance signals.

**Why it matters.** This is a clean negative result for one harness claim: more agentic exploration does not automatically produce a better structured answer. It also shows a realistic evaluation for document-heavy OSINT work, where the input is a dossier rather than a prompt.

## Snippets

> "The strongest system reaches 40.54% tuple micro-F1." [Source: arxiv-2612.04222-generalist-terminal-use-agents-for-event-extract.pdf p.1]

> "Behavioral profiling reveals substantial variation in how agents explore and process the same investigation evidence, but these differences are difficult to interpret in terms of coding performance and do not consistently correspond to higher scores." [Source: arxiv-2612.04222-generalist-terminal-use-agents-for-event-extract.pdf p.1]
