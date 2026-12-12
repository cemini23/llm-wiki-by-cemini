---
title: "eval 2026-12-12 second batch URL 16 — logseq/logseq (Pass)"
type: source
related:
  - sources/eval-2026-12-08-url-11-logseq.md
  - sources/eval-2026-12-12-r-url-15-siyuan.md
  - sources/eval-2026-12-12-r-url-11-obsidian-llm-wiki.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | logseq/logseq |
| Source type | URL — GitHub repository. Section "URL 16" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/logseq/logseq |
| License | **AGPL-3.0** |
| Stars / commits / issues | 43.6k–45.4k stars across 2026 trackers. Latest tag 2.0.1 on 2026-07-13. 966 open items |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A Clojure/ClojureScript outliner and knowledge graph. The relevant change is in v2.0: the application moved off plain Markdown files on disk and onto a graph database, and legacy file-based support split into a separate repo.

That move removes the only property this workspace needs. Three facts settle it:

- Graph-database storage breaks plain-text portability and diff review.
- Two releases in twelve months is a low cadence for a primary tool.
- 966 open issues and pull requests is a large backlog.

The licence (AGPL-3.0) blocks commercial use as well. The entry is a Pass on all axes.

## Dead Ends

- Outliner as the wiki substrate. The 2.0 storage change removed the plain-Markdown property that made the tool a candidate.
