---
title: "eval 2026-12-12 second batch URL 15 — siyuan-note/siyuan (Context)"
type: source
related:
  - sources/eval-2026-12-08-url-10-siyuan.md
  - sources/eval-2026-12-12-r-url-16-logseq.md
  - sources/eval-2026-12-12-r-url-11-obsidian-llm-wiki.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | siyuan-note/siyuan |
| Source type | URL — GitHub repository. Section "URL 15" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/siyuan-note/siyuan |
| License | **AGPL-3.0** |
| Stars / commits / issues | 47.6k stars, 3.2k forks. v3.8.6 released 2026-09-29. About 6,966 commits in 12 months. 27–28 open items |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A privacy-first, self-hosted knowledge workspace in TypeScript and Go. It runs as an Electron desktop app, a Docker web server and mobile apps. It offers block editing, SQLite indexing, database views, spaced-repetition cards, Tesseract OCR and an OpenAI-compatible assistant.

Two blockers for this workspace:

- **Storage format.** Notes live in a proprietary block format, not as plain Markdown files on disk. That breaks direct file editing by Claude Code and clean git diffs.
- **Licence.** AGPL-3.0 blocks commercial embedding.

The feature list is real, and the release cadence is real. The cost is portability, and portability is the reason the wiki is plain Markdown.

This page records why the workspace stays plain-Markdown-first.

## Dead Ends

- Block-database PKM as a git-backed agent-readable vault. The lock model and the non-text store defeat both properties.
