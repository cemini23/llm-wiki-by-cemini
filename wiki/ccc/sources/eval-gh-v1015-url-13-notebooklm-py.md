---
title: "eval v10.15 URL 13 — teng-lin/notebooklm-py (unofficial NotebookLM API and agent skill)"
type: source
related:
  - concepts/externalized-research-synthesis-validation.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | teng-lin/notebooklm-py |
| URL | https://github.com/teng-lin/notebooklm-py |
| License | MIT |
| Stars / commits / issues | 20,474 stars (observed 2026-12-04). Last commit 2026-12-03; PyPI v0.8.7. Open issue count NOT FOUND. |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

An unofficial typed async Python API, a CLI (`notebooklm --json`), and a `SKILL.md` agent skill for Google NotebookLM, rebranded Gemini Notebook in July 2026.

It works through **undocumented internal Google RPC endpoints** and Playwright or browser-cookie OAuth capture. It automates bulk source import (URLs, PDFs, YouTube, Drive), citation-grounded question answering, deep research, and batch export of quizzes, flashcards, study guides, audio and video overviews, and mind-map JSON.

### The hard privacy ban

**Ban line: public-corpus synthesis only. Never private vault data. Never card data. Never family records.**

The tool uploads every source document to Google's cloud and holds browser cookies against undocumented RPCs. The evaluation bars it from three data classes in clear terms:

- `Projects/atto` private records
- `Desktop/family/` genealogy data
- `Projects/collectibles` card records

Any use is limited to public-domain corpora, such as public agricultural, spirits, or spice reference PDFs for research notes.

### Why it is Context

The gate is local-first compliance. Mandatory cloud upload and undocumented RPCs fail Gate #3 and Gate #4. The harness verdict is NONE because the bloat delta is net-additive: Playwright/Chromium auth capture, fragile cookies, and mandatory exfiltration.

The product track records **NONE — already covered**. Public research synthesis already runs through existing CLI and API workflows without browser-cookie scraping.

### The idea that survives

The evaluation does name one durable pattern: use a hosted reader as a **zero-token synthesis layer**, and drive it from the agent CLI with `--json`. That idea is real. The implementation is not safe for private data, and it is not stable against Google endpoint changes.

### Reliability risk

Google can change an internal endpoint without notice. The tool then breaks or rate-limits. The account risk is also open.

Routing: wiki-only; no brief. The evaluation routes a public-source synthesis note to the OSINT wiki. This ingest writes only in `wiki/ccc/`.
