---
title: "eval 2026-12-10 URL 11 — GD4AI/obsidian-llm-wiki (Context, HARNESS_WATCH)"
type: source
related:
  - sources/eval-2026-12-10-url-01-magnitude.md
  - sources/eval-2026-12-10-url-18-jaz.md
  - sources/eval-2026-12-12-r-url-11-obsidian-llm-wiki.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | GD4AI/obsidian-llm-wiki |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Batch Resource Evaluation (batch 2026-12-10) |
| URL | https://github.com/GD4AI/obsidian-llm-wiki |
| License | **Apache-2.0** — confirmed via the GitHub licence API on 2026-12-10 |
| Stars / commits / issues | 872 stars (GitHub API). 18 MB. TypeScript. Pushed 2026-12-10. 21 Node dependencies |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** — no brief |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed (evaluation document, GitHub API, README) |

## Narrative

An Obsidian community plugin that ingests Markdown notes and PDFs into a local linked knowledge base with `wiki/sources/`, `wiki/entities/` and `wiki/concepts/`, plus a graph Q&A panel that supports OpenAI, Anthropic, Ollama and Codex OAuth. A companion Node CLI runs headless.

### Why it is a watch item

It mirrors this workspace's own layout almost exactly. Its open issues discuss schema separation (#328), a consolidation kernel (#358) and reserved budgets for cross-source relations (#729). Those are the same problems the federation wiki already handles with lint, `related:` edges and the catalog slicer.

### Why HARNESS_WATCH and not a pilot

- **Bloat accounting fails.** An Obsidian plugin plus a Node CLI plus a multi-provider SDK is net-additive. It must replace manual curation to earn a slot, and that is unproven.
- **Maturity is unproven at the harness level.** The plugin is active, but the headless CLI stability and the consolidation kernel are not verified.

No brief is staged. Re-check only if the headless CLI replaces an existing curation script with measured time savings.

### Open questions

- `[OPEN QUESTION 2026-12-10]` Does the consolidation kernel beat `wiki_lint.py` plus the catalog slicer on a 20-note sample? Not tested.
