---
title: "eval 2026-12-08 URL 10 — siyuan-note/siyuan (AGPL-3.0 block PKM, Context)"
type: source
related:
  - concepts/agent-memory-stack-comparison.md
  - sources/eval-2026-12-08-url-11-logseq.md
  - sources/eval-2026-12-08-url-12-khoj.md
  - sources/eval-2026-12-12-r-url-15-siyuan.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | siyuan-note/siyuan |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/siyuan-note/siyuan |
| License | **AGPL-3.0**. Copyleft |
| Stars / commits / issues | 47,448 stars (Eliosoft, third-party). Active at v3.9.1, December 2026. 27 open items, per a dev.to repository audit |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

A local-first, self-hostable, block-level personal knowledge management workspace. The tagline is "where humans and AI agents work together". Two engines: a Go kernel (`siyuan/kernel`) and the Lute Markdown editor. Desktop and mobile apps. Data lives in a block database, not in plain files.

### The copyleft finding

**AGPL-3.0.** This is a network-copyleft licence. It blocks embedding in a proprietary product and it blocks any hosted modification without source release. For a workspace that ships a paid concierge product, that is a hard stop. The tier is Context, and no code enters any project.

### Why it loses to the shipped stack

`~/AttoVault` plus `atto-mcp` plus plain-text Markdown plus git already cover local-first knowledge management. The comparison is not close on the axes this workspace cares about:

| Need | SiYuan | Shipped stack |
|---|---|---|
| Transparent diffs | block database; opaque | git diff on plain files |
| Agent access | kernel API | direct file I/O from Claude Code |
| Portability | export step | files are the export |
| Licence | AGPL-3.0 | none needed |
| Maintenance | Go kernel plus app, version churn | no daemon |

A block-database mediator makes every read and write indirect. Claude Code reads files. Git diffs files. A block store breaks both.

### The one pattern worth noting

Block-level transclusion: one block can appear in two places, and an edit propagates. Plain Markdown does it with links and a build step. Record the pattern, not the product. `@concepts/agent-memory-stack-comparison.md` is the right home for the comparison.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` The 47,448 star count is from a third-party listing. Read the GitHub count directly before quoting it.
- `[OPEN QUESTION 2026-12-08]` Does block transclusion solve a real problem in the Atto vault, or does a link plus a build step already cover it?

### Re-evaluated — 2026-12-10

Batch 2026-12-10, item 15. GitHub reports 47.6k stars and 3.2k forks. The document records v3.8.6 on 2026-09-29; this page records v3.9.1 from a third-party tracker. Licence unchanged at AGPL-3.0. Verdict unchanged: **Context, Harness NONE**.

The star count is now confirmed at source. The version still has two conflicting third-party figures, so it is not a maturity anchor.
