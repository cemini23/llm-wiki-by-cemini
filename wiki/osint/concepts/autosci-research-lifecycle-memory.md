---
title: AutoSci research lifecycle memory (SciMem steal-from)
type: concept
tags: [concept, research-workflow, agent-memory, steal-from, k94]
keywords: [autosci, scimem, monokern, librarian, briefs, experiments]
related:
  - concepts/hierarchical-bounded-agent-memory.md
  - "@ccc-wiki/concepts/autosci-memory-centric-research-agents.md"
  - "@ccc-wiki/sources/arxiv-autosci-2605.31468.md"
  - concepts/monokern-compounding-research-pipeline.md
  - concepts/federated-daily-research-digest.md
  - concepts/cemini-wiki-ingest-workflow.md
  - concepts/finacumen-financial-experience-memory.md
  - sources/arxiv-2612.24627-scilineage-a-structural-framework-for-survey-tim.md
  - concepts/sci-lineage-survey-timing-audit.md
maturity: draft
created: 2026-06-02
updated: 2026-12-22
cross-wiki-source: "@ccc-wiki/concepts/autosci-memory-centric-research-agents.md"
---

## Relations

- @concepts/monokern-compounding-research-pipeline.md — weekly synthesis lane
- @concepts/federated-daily-research-digest.md — literature discovery
- @concepts/cemini-wiki-ingest-workflow.md — wiki canon + git
- @concepts/finacumen-financial-experience-memory.md — finance-domain experience-memory stub (K117 cross-wiki)

## Narrative

**Steal-from** AutoSci (2605.31468) — memory-centric modules across literature → ideas → experiments → manuscripts. **SciMem** = structured cross-project memory.

| Module | Cemini owner |
|--------|----------------|
| SciMem | wiki git + librarian bulk + claude-mem |
| Literature | daily digest, Exa, conductor |
| Experiments | **CeminiSuite prod** (not laptop wiki) |
| Manuscripts | `briefs/` → claude.ai / prod handoff |

Complements Monokern: weekly NotebookLM outputs must land as **durable wiki pages** with `updated:` bumps, not chat-only insight.

## Snippets

> AutoSci spans literature, ideas, experiments, and manuscripts with shared SciMem. [Source: @ccc-wiki/sources/arxiv-autosci-2605.31468.md]
