---
title: "eval v10.15 URL 8 — weavon/weavon (Rust Pandoc replacement, zero-TeX PDF)"
type: source
related:
  - sources/eval-2026-12-08-url-19-weavon.md
  - sources/eval-v1015-url-02-ratchet.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | weavon/weavon |
| URL | https://github.com/weavon/weavon |
| License | Dual MIT OR Apache-2.0. The project states clean-room replacements for Pandoc's GPL data, CSL, and reference files. |
| Stars / commits / issues | 714 stars, 16 forks; the count surged after a Dec 4 Show HN post with 334 points and 147 comments. Commits Dec 5–6, 2026 (v0.1.0 on Dec 2, v0.2.0 on Dec 4). Active daily commits by one maintainer, `dvgyl`. Open issues NOT FOUND at the 714-star count; 0 open issues in the pre-HN snapshot; known Pandoc divergences tracked in `docs/ISSUES.md`. |
| Tier | Watch |
| Harness verdict | HARNESS_WATCH |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A drop-in replacement for Pandoc 3.13, written in safe Rust. The stripped ARM64 binary is about 9.26 MB; the dist CLI is about 9.38 MB. It bundles Lua 5.4.8 and LPeg 1.1.0.

It supports all 129 Pandoc formats (52 input, 77 output). It ships an embedded PDF 1.7 engine under `--pdf-engine=embedded` that needs no TeX installation: text, math, SVG, tagged PDFs, and font subsetting. Extras include heading-aware RAG chunking with token estimates, Word semantic diff and redlining, `weavon-lint` and `weavon-fmt`, WASM / Python / Node bindings, an LSP server, a Docker image, and an MCP server.

### Why the verdict is Watch and HARNESS_WATCH

The fit is real. A single permissive binary with no TeX requirement removes GPL Pandoc and a multi-GB TeX Live install from offline PDF work. That matches the `Projects/atto/` dossier pipeline and the `Projects/Atlas101/` zero-copyleft constraint.

The maturity is the blocker. At evaluation the project was 4 days old, with one maintainer and heavy AI-coding-tool authorship. The speed and parity numbers are self-reported: 15.3x–49.7x over Pandoc 3.13 on 1 MB documents, and 99.93% parity at 65,891 of 65,937 test units. No independent oracle benchmark exists for the embedded PDF engine; a dev.to review says so directly.

### Watch conditions

1. Wait 60 days for v0.5 or later, with more than one contributor.
2. Visually benchmark `--pdf-engine=embedded` on a synthetic Rossi genealogy dossier (`Projects/atto/`) and a FlavorOrigins Spirits study sheet, against headless Chromium / Playwright output.

### Track fit

Product track: Watch. Harness track: HARNESS_WATCH on `qa-lint`, because a zero-runtime `weavon-lint` / `weavon-fmt` pre-commit hook could standardise Markdown hygiene. Nothing is wired.

### Open questions

- [NEEDS VERIFICATION 2026-12-06] Independent visual typography audit of `--pdf-engine=embedded` on complex tables and Italian diacritics.
- [NEEDS VERIFICATION 2026-12-06] Current GitHub open issue count, and stability after 60 days of issue triage.

### Pair

With @sources/eval-v1015-url-02-ratchet.md, this is the second HARNESS_WATCH item in the batch: both are single-developer Rust binaries, days old, with unverified performance claims.
